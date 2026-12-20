"""Artifact-level forensic helpers for pcap, Python loaders, PRNG keys, and stego.

This module deliberately contains no MCP registration.  The tools layer wraps
these functions so the same logic can be unit-tested and reused by the
autonomous skills.
"""

from __future__ import annotations

import base64
import binascii
import bz2
import dis
import gzip
import hashlib
import io
import itertools
import json
import lzma
import marshal
import math
import os
import random
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
import zipfile
import zlib
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Iterable

from .analyzer_sandbox import run_analyzer_command

try:  # Pillow is a hard dependency, but keep imports testable.
    from PIL import Image
except Exception:  # pragma: no cover - only used when Pillow is absent
    Image = None  # type: ignore[assignment]


class ForensicsError(ValueError):
    """A recoverable forensic-analysis error."""


_IN_WORKER = os.environ.get("CTF_FORENSICS_WORKER") == "1"


# ---------------------------------------------------------------------------
# small utilities
# ---------------------------------------------------------------------------


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _head_hex(data: bytes, limit: int = 32) -> str:
    return data[:limit].hex()


def _printable_ratio(data: bytes) -> float:
    if not data:
        return 0.0
    return sum(1 for byte in data if byte in b"\t\n\r" or 32 <= byte < 127) / len(data)


def _text_preview(data: bytes, limit: int = 400) -> str:
    text = data[:limit].decode("utf-8", "replace")
    return "".join(ch if ch.isprintable() or ch in "\n\r\t" else "." for ch in text)


def _file_kind(data: bytes) -> tuple[str, str]:
    """Return (mime, kind) using the same signatures as workspace.py."""
    try:
        from .workspace import detect_kind

        return detect_kind(Path("blob"), data[:8192])
    except Exception:
        return "application/octet-stream", "binary"


def _safe_int(value: Any, default: int = 0) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _bounded_text(value: str, limit: int) -> str:
    return value if len(value) <= limit else value[:limit] + f"\n... [{len(value) - limit} chars truncated]"


# ---------------------------------------------------------------------------
# tshark helpers
# ---------------------------------------------------------------------------


def tshark_path() -> str:
    path = shutil.which("tshark")
    if not path:
        raise ForensicsError("tshark is not installed or not on PATH")
    return path


def tshark_fields(
    pcap: Path,
    fields: list[str],
    *,
    display_filter: str = "",
    occurrence: str = "f",
    timeout: int = 180,
) -> list[list[str]]:
    """Run tshark with ``-T fields`` and return rows of tab-separated values."""
    if not pcap.is_file():
        raise ForensicsError(f"pcap not found: {pcap}")
    # Verify the host exposes tshark for capability messaging, but execute the
    # analyzer inside the isolated solver container when available.
    tshark_path()
    cmd = ["tshark", "-r", str(pcap), "-T", "fields", "-E", "separator=\t", "-E", f"occurrence={occurrence}"]
    if display_filter:
        cmd.extend(["-Y", display_filter])
    for field in fields:
        cmd.extend(["-e", field])
    proc = run_analyzer_command(cmd, timeout=timeout, text=True)
    if proc["returncode"] != 0:
        raise ForensicsError((str(proc.get("stderr") or "tshark failed")).strip()[:1000])
    rows: list[list[str]] = []
    for line in str(proc.get("stdout") or "").splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) < len(fields):
            parts.extend([""] * (len(fields) - len(parts)))
        rows.append(parts[: len(fields)])
    return rows


def tshark_stats(pcap: Path, stat: str, *, timeout: int = 180) -> str:
    tshark_path()
    cmd = ["tshark", "-r", str(pcap), "-q", "-z", stat]
    proc = run_analyzer_command(cmd, timeout=timeout, text=True)
    if proc["returncode"] != 0:
        return str(proc.get("stderr") or "").strip()[:2000]
    return str(proc.get("stdout") or "").strip()


def tshark_export_http(pcap: Path, out_dir: Path, *, timeout: int = 180) -> list[dict[str, Any]]:
    """Export HTTP objects and return a compact inventory."""
    out_dir.mkdir(parents=True, exist_ok=True)
    # tshark appends "(1)", "(2)" on repeated exports; clear the dedicated
    # directory first so results are idempotent.
    for stale in out_dir.iterdir():
        if stale.is_file():
            try:
                stale.unlink()
            except OSError:
                pass
    tshark_path()
    cmd = ["tshark", "-r", str(pcap), "--export-objects", f"http,{out_dir}", "-q"]
    proc = run_analyzer_command(
        cmd,
        timeout=timeout,
        text=True,
        writable_paths=[out_dir],
    )
    if proc["returncode"] != 0:
        raise ForensicsError((str(proc.get("stderr") or "HTTP object export failed")).strip()[:1000])
    objects: list[dict[str, Any]] = []
    for path in sorted(out_dir.iterdir()):
        if not path.is_file():
            continue
        data = path.read_bytes()
        mime, kind = _file_kind(data)
        entry: dict[str, Any] = {
            "name": path.name,
            "display_name": _url_unquote(path.name),
            "path": str(path),
            "size": len(data),
            "sha256": _sha256_bytes(data),
            "mime": mime,
            "kind": kind,
        }
        if kind == "archive" and zipfile.is_zipfile(path):
            try:
                with zipfile.ZipFile(path) as archive:
                    entry["members"] = archive.namelist()[:100]
            except Exception:
                pass
        objects.append(entry)
    return objects


def _url_unquote(value: str) -> str:
    from urllib.parse import unquote

    return unquote(value)


# ---------------------------------------------------------------------------
# DNS clustering / decoding
# ---------------------------------------------------------------------------


def _split_name(name: str) -> list[str]:
    return [part for part in name.rstrip(".").split(".") if part]


def _common_suffix(names: Iterable[str]) -> str:
    parts = [_split_name(name) for name in names]
    parts = [item for item in parts if item]
    if not parts:
        return ""
    suffix: list[str] = []
    for index in range(1, min(len(item) for item in parts) + 1):
        label = parts[0][-index]
        if all(item[-index] == label for item in parts):
            suffix.insert(0, label)
        else:
            break
    return ".".join(suffix)


def _payload_for(name: str, suffix: str) -> str:
    if suffix and name.endswith(suffix):
        return name[: -len(suffix)].rstrip(".")
    return name


def _guess_alphabets(samples: Iterable[str]) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for sample in samples:
        text = sample.strip()
        if not text:
            continue
        if re.fullmatch(r"[A-Za-z2-7]+", text) and len(text) % 8 in {0, 2, 4, 5, 7}:
            counts["base32"] += 1
        elif re.fullmatch(r"[0-9A-Va-v]+", text):
            counts["base32hex"] += 1
        elif re.fullmatch(r"[0-9a-fA-F]+", text) and len(text) % 2 == 0:
            counts["hex"] += 1
        elif re.fullmatch(r"[A-Za-z0-9_-]+={0,2}", text):
            counts["base64url"] += 1
        elif re.fullmatch(r"[0-9a-z]+", text):
            counts["base36"] += 1
        else:
            counts["unknown"] += 1
    return dict(counts.most_common())


def summarize_dns_clusters(
    queries: list[dict[str, Any]],
    *,
    min_labels: int = 5,
    max_clusters: int = 20,
) -> list[dict[str, Any]]:
    """Group DNS query names by their common domain suffix and profile them."""
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for query in queries:
        name = str(query.get("name") or "").strip()
        if not name:
            continue
        labels = _split_name(name)
        if len(labels) < 3:
            continue
        groups[".".join(labels[-2:])].append(query)

    clusters: list[dict[str, Any]] = []
    for group in groups.values():
        if len(group) < min_labels:
            continue
        names = [str(item["name"]) for item in group]
        suffix = _common_suffix(names)
        if not suffix or suffix == names[0]:
            continue
        payloads = [_payload_for(name, suffix) for name in names]
        # Strip common marker/index prefixes before guessing the data alphabet.
        stripped = []
        for payload in payloads:
            match = re.match(r"^(?:[0-9a-fA-F]{2,6}|\d{1,8})[-._](.+)$", payload)
            stripped.append(match.group(1) if match else payload)
        clusters.append(
            {
                "suffix": suffix,
                "count": len(group),
                "first_seen": min(float(item.get("ts") or 0) for item in group),
                "last_seen": max(float(item.get("ts") or 0) for item in group),
                "sources": sorted({str(item.get("src") or "") for item in group if item.get("src")}),
                "alphabets": _guess_alphabets(stripped),
                "payload_lengths": dict(Counter(len(item) for item in stripped).most_common(8)),
                "sample_names": names[:5],
                "indexed": sum(1 for payload in payloads if re.match(r"^[0-9a-fA-F]{2,6}[-._]", payload)),
                "headers": sum(1 for payload in payloads if payload.startswith("h-")),
                "footers": sum(1 for payload in payloads if payload.startswith("e-")),
            }
        )
    clusters.sort(key=lambda item: item["count"], reverse=True)
    return clusters[:max_clusters]


def extract_dns_queries(pcap: Path, *, timeout: int = 180) -> list[dict[str, Any]]:
    rows = tshark_fields(
        pcap,
        ["frame.time_epoch", "ip.src", "ip.dst", "dns.qry.name", "dns.qry.type"],
        display_filter="dns.flags.response==0",
        timeout=timeout,
    )
    queries = []
    for epoch, src, dst, name, qtype in rows:
        if not name:
            continue
        queries.append(
            {
                "ts": float(epoch or 0),
                "src": src,
                "dst": dst,
                "name": name.rstrip("."),
                "type": _safe_int(qtype),
            }
        )
    return queries


def _decode_base32(text: str) -> bytes:
    value = text.upper()
    padding = (-len(value)) % 8
    return base64.b32decode(value + "=" * padding, casefold=True)


def _decode_base32hex(text: str) -> bytes:
    value = text.upper()
    padding = (-len(value)) % 8
    return base64.b32hexdecode(value + "=" * padding, casefold=True)


def _decode_base64(text: str) -> bytes:
    value = text.replace("-", "+").replace("_", "/")
    padding = (-len(value)) % 4
    return base64.b64decode(value + "=" * padding, validate=False)


def _decode_base36(text: str) -> bytes:
    number = int(text, 36)
    size = max(1, (number.bit_length() + 7) // 8)
    return number.to_bytes(size, "big")


def decode_chunk_candidates(text: str) -> list[tuple[str, bytes]]:
    """Try the common DNS-label encodings and return every successful decode."""
    value = (text or "").strip()
    if not value:
        return []
    candidates: list[tuple[str, bytes]] = []
    attempts = (
        ("base32", lambda item: bool(re.fullmatch(r"[A-Za-z2-7]+", item)), _decode_base32),
        ("base32hex", lambda item: bool(re.fullmatch(r"[0-9A-Va-v]+", item)), _decode_base32hex),
        ("hex", lambda item: bool(re.fullmatch(r"[0-9a-fA-F]+", item)) and len(item) % 2 == 0, bytes.fromhex),
        ("base64url", lambda item: bool(re.fullmatch(r"[A-Za-z0-9_-]+={0,2}", item)), _decode_base64),
        ("base36", lambda item: bool(re.fullmatch(r"[0-9a-z]+", item)), _decode_base36),
    )
    for name, predicate, decoder in attempts:
        if not predicate(value):
            continue
        try:
            decoded = decoder(value)
        except (ValueError, binascii.Error):
            continue
        if decoded:
            candidates.append((name, decoded))
    # De-duplicate identical byte results while preserving preference order.
    unique: list[tuple[str, bytes]] = []
    seen: set[bytes] = set()
    for name, decoded in candidates:
        if decoded in seen:
            continue
        seen.add(decoded)
        unique.append((name, decoded))
    return unique


def _parse_indexed(payload: str) -> tuple[int, str] | None:
    match = re.match(r"^([0-9a-fA-F]{2,6})[-._](.+)$", payload)
    if match:
        return int(match.group(1), 16), match.group(2)
    match = re.match(r"^(\d{1,8})[-._](.+)$", payload)
    if match:
        return int(match.group(1), 10), match.group(2)
    return None


def _parse_footer(payload: str) -> dict[str, Any] | None:
    if not payload.startswith("e-"):
        return None
    body = payload[2:]
    match = re.match(r"^([0-9a-fA-F]+)-([0-9a-fA-F]{8})$", body)
    if match:
        return {"count": int(match.group(1), 16), "crc32": int(match.group(2), 16)}
    match = re.match(r"^([0-9a-fA-F]{8})$", body)
    if match:
        return {"count": None, "crc32": int(match.group(1), 16)}
    return None


def _xor_keystream(
    data: bytes,
    key: bytes,
    *,
    mode: str = "sha256_counter",
    counter_bytes: int = 4,
    nonce: bytes = b"",
) -> bytes:
    if mode == "repeating":
        if not key:
            raise ForensicsError("empty repeating XOR key")
        stream = (key * ((len(data) // len(key)) + 1))[: len(data)]
    elif mode == "sha256_counter":
        chunks: list[bytes] = []
        counter = 0
        total = 0
        while total < len(data):
            chunk = hashlib.sha256(key + nonce + counter.to_bytes(counter_bytes, "big")).digest()
            chunks.append(chunk)
            total += len(chunk)
            counter += 1
        stream = b"".join(chunks)[: len(data)]
    else:
        raise ForensicsError(f"unknown xor mode: {mode}")
    return bytes(a ^ b for a, b in zip(data, stream))


def _try_transforms(data: bytes) -> list[dict[str, Any]]:
    """Try common container transforms and return the first useful result."""
    results: list[dict[str, Any]] = []
    mime, kind = _file_kind(data)
    results.append({"transform": "raw", "data": data, "mime": mime, "kind": kind})
    for name, decoder in (
        ("zlib", lambda item: zlib.decompress(item)),
        ("gzip", lambda item: gzip.decompress(item)),
        ("bz2", lambda item: bz2.decompress(item)),
        ("lzma", lambda item: lzma.decompress(item)),
    ):
        try:
            decoded = decoder(data)
        except Exception:
            continue
        mime2, kind2 = _file_kind(decoded)
        results.append({"transform": name, "data": decoded, "mime": mime2, "kind": kind2})
    return results


def decode_dns_labels(
    names: Iterable[str | dict[str, Any]],
    *,
    suffix: str = "",
    xor_key: bytes | None = None,
    xor_nonce: bytes = b"",
    xor_mode: str = "sha256_counter",
    out_path: Path | None = None,
) -> dict[str, Any]:
    """Reassemble base32/hex/base64 DNS labels into bytes and try containers.

    Supports the common ``NNN-<payload>`` index, ``h-<header>`` and
    ``e-<count>-<crc32>`` footer markers.  Names without an index keep capture
    order.  Retransmitted labels are de-duplicated by index.
    """
    records: list[dict[str, Any]] = []
    for item in names:
        if isinstance(item, dict):
            name = str(item.get("name") or "").strip()
            ts = float(item.get("ts") or 0)
        else:
            name = str(item).strip()
            ts = 0.0
        if name:
            records.append({"name": name.rstrip("."), "ts": ts})
    if not records:
        raise ForensicsError("no DNS names supplied")

    inferred_suffix = suffix or _common_suffix([item["name"] for item in records])
    if not inferred_suffix:
        raise ForensicsError("could not infer a common DNS suffix")

    header: dict[str, Any] | None = None
    footer: dict[str, Any] | None = None
    indexed: dict[int, str] = {}
    unindexed: list[str] = []
    for item in sorted(records, key=lambda value: value["ts"]):
        payload = _payload_for(item["name"], inferred_suffix)
        if not payload:
            continue
        if payload.startswith("h-"):
            decoded = decode_chunk_candidates(payload[2:])
            header = {
                "label": payload,
                "hex": decoded[0][1].hex() if decoded else "",
                "encoding": decoded[0][0] if decoded else "",
            }
            continue
        parsed_footer = _parse_footer(payload)
        if parsed_footer is not None:
            footer = {**parsed_footer, "label": payload}
            continue
        parsed_index = _parse_indexed(payload)
        if parsed_index is not None:
            index, chunk = parsed_index
            indexed.setdefault(index, chunk)
        else:
            unindexed.append(payload)

    ordered: list[tuple[int | None, str]] = []
    if indexed:
        ordered = [(index, indexed[index]) for index in sorted(indexed)]
    else:
        ordered = [(None, payload) for payload in unindexed]
    if not ordered:
        raise ForensicsError("no data labels found under the suffix")

    # Pick an encoding that decodes the largest number of chunks.
    score: Counter[str] = Counter()
    decoded_by_encoding: dict[str, dict[int, bytes]] = defaultdict(dict)
    for position, (index, payload) in enumerate(ordered):
        for encoding, decoded in decode_chunk_candidates(payload):
            score[encoding] += 1
            decoded_by_encoding[encoding][position] = decoded
    if not score:
        raise ForensicsError("labels did not match a supported encoding")
    preference = {"base32": 0, "base32hex": 1, "hex": 2, "base64url": 3, "base36": 4}
    encoding = sorted(score, key=lambda item: (-score[item], preference.get(item, 9)))[0]
    pieces = decoded_by_encoding[encoding]
    if len(pieces) != len(ordered):
        # Some chunks may decode under a different alphabet; try the next best.
        for candidate in sorted(score, key=lambda item: (-score[item], preference.get(item, 9)))[1:]:
            if len(decoded_by_encoding[candidate]) == len(ordered):
                encoding = candidate
                pieces = decoded_by_encoding[candidate]
                break
    ordered_bytes = [pieces[position] for position in range(len(ordered)) if position in pieces]
    ciphertext = b"".join(ordered_bytes)
    missing_chunks = len(ordered) - len(ordered_bytes)

    crc32_ok = None
    count_ok = None
    if footer:
        if footer.get("crc32") is not None:
            crc32_ok = (zlib.crc32(ciphertext) & 0xFFFFFFFF) == int(footer["crc32"])
        if footer.get("count") is not None:
            count_ok = len(ordered_bytes) == int(footer["count"])

    transforms = _try_transforms(ciphertext)
    if xor_key:
        try:
            decrypted = _xor_keystream(ciphertext, xor_key, mode=xor_mode, nonce=xor_nonce)
            transforms = [{"transform": f"xor_{xor_mode}", "data": decrypted, **_file_kind_dict(decrypted)}] + _try_transforms(decrypted)
        except Exception:
            pass

    best = transforms[0]
    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(ciphertext)
    result = {
        "suffix": inferred_suffix,
        "labels": len(records),
        "chunks": len(ordered_bytes),
        "chunks_total": len(ordered),
        "missing_chunks": missing_chunks,
        "complete": missing_chunks == 0,
        "encoding": encoding,
        "encoding_scores": dict(score),
        "ordered": all(index is not None for index, _ in ordered),
        "header": header,
        "footer": footer,
        "count_ok": count_ok,
        "crc32_ok": crc32_ok,
        "ciphertext_len": len(ciphertext),
        "ciphertext_sha256": _sha256_bytes(ciphertext),
        "ciphertext_hex": ciphertext.hex(),
        "transforms": [
            {
                "transform": item["transform"],
                "len": len(item["data"]),
                "sha256": _sha256_bytes(item["data"]),
                "mime": item["mime"],
                "kind": item["kind"],
                "preview": _text_preview(item["data"], 300),
            }
            for item in transforms[:6]
        ],
        "best_transform": best["transform"],
        "best_kind": best["kind"],
        "best_preview": _text_preview(best["data"], 500),
        "out_path": str(out_path) if out_path else "",
    }
    if out_path is not None and best["transform"] != "raw":
        companion = out_path.with_suffix(out_path.suffix + f".{best['transform']}")
        companion.write_bytes(best["data"])
        result["transform_path"] = str(companion)
    return result


def _file_kind_dict(data: bytes) -> dict[str, str]:
    mime, kind = _file_kind(data)
    return {"mime": mime, "kind": kind}


# ---------------------------------------------------------------------------
# pcap triage
# ---------------------------------------------------------------------------


def pcap_triage(
    pcap: Path,
    *,
    out_dir: Path | None = None,
    max_objects: int = 100,
    timeout: int = 180,
) -> dict[str, Any]:
    """Inventory a pcap: HTTP objects, DNS clusters, hostnames, timeline."""
    if not pcap.is_file():
        raise ForensicsError(f"pcap not found: {pcap}")
    if out_dir is None:
        out_dir = Path(tempfile.mkdtemp(prefix="ctf-pcap-"))
    objects: list[dict[str, Any]] = []
    object_error = ""
    try:
        objects = tshark_export_http(pcap, out_dir, timeout=timeout)
    except Exception as exc:  # noqa: BLE001 - triage should still return partial data
        object_error = str(exc)

    http_rows = tshark_fields(
        pcap,
        ["frame.time_epoch", "ip.src", "ip.dst", "tcp.dstport", "http.request.method", "http.host", "http.request.uri", "http.user_agent"],
        display_filter="http.request",
        timeout=timeout,
    )
    requests: list[dict[str, Any]] = []
    seen_requests: set[tuple] = set()
    for epoch, src, dst, port, method, host, uri, agent in http_rows:
        key = (round(float(epoch or 0), 3), src, dst, method, host, uri)
        if key in seen_requests:
            continue
        seen_requests.add(key)
        requests.append(
            {
                "ts": float(epoch or 0),
                "src": src,
                "dst": dst,
                "port": _safe_int(port),
                "method": method,
                "host": host,
                "uri": uri,
                "user_agent": agent,
            }
        )

    dns_queries = extract_dns_queries(pcap, timeout=timeout)
    dns_clusters = summarize_dns_clusters(dns_queries)

    dhcp_rows = tshark_fields(
        pcap,
        ["frame.time_epoch", "ip.src", "dhcp.option.hostname", "dhcp.hw.mac_addr"],
        display_filter="dhcp.option.hostname",
        timeout=timeout,
    )
    hostnames = [
        {"ts": float(epoch or 0), "src": src, "hostname": hostname, "mac": mac}
        for epoch, src, hostname, mac in dhcp_rows
        if hostname
    ]

    tls_rows = tshark_fields(
        pcap,
        ["frame.time_epoch", "ip.src", "tls.handshake.extensions_server_name"],
        display_filter="tls.handshake.extensions_server_name",
        timeout=timeout,
    )
    tls_sni = [
        {"ts": float(epoch or 0), "src": src, "sni": sni}
        for epoch, src, sni in tls_rows
        if sni
    ]

    protocol_hierarchy = tshark_stats(pcap, "io,phs", timeout=timeout)
    conversations = tshark_stats(pcap, "conv,tcp", timeout=timeout)
    endpoints = tshark_stats(pcap, "endpoints,ip", timeout=timeout)

    timeline: list[dict[str, Any]] = []
    for item in requests:
        timeline.append(
            {
                "ts": item["ts"],
                "src": item["src"],
                "kind": "http",
                "detail": f"{item['method']} {item['host']}{item['uri']}",
                "extra": {"user_agent": item["user_agent"], "port": item["port"]},
            }
        )
    for item in hostnames:
        timeline.append({"ts": item["ts"], "src": item["src"], "kind": "hostname", "detail": item["hostname"]})
    for cluster in dns_clusters:
        timeline.append(
            {
                "ts": cluster["first_seen"],
                "src": (cluster["sources"] or [""])[0],
                "kind": "dns_cluster",
                "detail": f"{cluster['suffix']} ({cluster['count']} labels, {cluster['alphabets']})",
                "extra": {"last_seen": cluster["last_seen"]},
            }
        )
    timeline.sort(key=lambda item: item["ts"])

    return {
        "pcap": str(pcap),
        "size": pcap.stat().st_size,
        "sha256": hashlib.sha256(pcap.read_bytes()).hexdigest(),
        "protocol_hierarchy": _bounded_text(protocol_hierarchy, 5000),
        "conversations": _bounded_text(conversations, 6000),
        "endpoints": _bounded_text(endpoints, 4000),
        "http_requests": requests[:200],
        "objects": objects[:max_objects],
        "object_error": object_error,
        "dns": {
            "queries": len(dns_queries),
            "clusters": dns_clusters,
        },
        "hostnames": hostnames[:50],
        "tls_sni": tls_sni[:100],
        "timeline": timeline[:300],
        "counts": {
            "http_requests": len(requests),
            "objects": len(objects),
            "dns_queries": len(dns_queries),
            "dns_clusters": len(dns_clusters),
            "hostnames": len(hostnames),
            "tls_sni": len(tls_sni),
        },
        "next": (
            "If DNS clusters look like payload labels, run decode_dns_exfil. "
            "If objects include a pyc/zip/png, run unpack_python_loader or stego_palette_sampler."
        ),
    }


# ---------------------------------------------------------------------------
# Python bytecode / staged loader unpacking
# ---------------------------------------------------------------------------

_MAGIC_VERSIONS = {
    "cb0d0d0a": "3.12",
    "f30d0d0a": "3.13",
    "a70d0d0a": "3.11",
    "6f0d0d0a": "3.10",
    "610d0d0a": "3.9",
    "550d0d0a": "3.8",
    "420d0d0a": "3.7",
}

_SUSPICIOUS_TOKENS = (
    "socket", "gethostname", "gethostbyname", "urllib", "request", "http",
    "zipfile", "zlib", "marshal", "hashlib", "sha256", "md5", "base64",
    "random", "seed", "randbytes", "getrandbits", "subprocess", "popen",
    "os", "getenv", "expanduser", "walk", "listdir", "open", "read",
    "exec", "eval", "compile", "import", "crc32", "time",
)


def _code_bytes(code: Any) -> bytes:
    try:
        return code.co_code
    except Exception:
        return b""


def _marshal_code_ok(data: bytes) -> bool:
    """Validate untrusted marshal bytes in a child process.

    ``marshal.loads`` is not hardened against malformed input and can crash the
    interpreter.  A wrong XOR key can occasionally produce a valid zlib stream
    followed by garbage, so every candidate is validated in a fork before the
    parent loads it.
    """
    if not data:
        return False
    if data[0] not in (0x63, 0xE3):  # TYPE_CODE / TYPE_CODE|FLAG_REF
        return False
    if _IN_WORKER:
        # The worker is disposable; a malformed object can only kill it.
        try:
            code = marshal.loads(data)
            return hasattr(code, "co_code")
        except Exception:
            return False
    if not hasattr(os, "fork"):
        try:
            code = marshal.loads(data)
            return hasattr(code, "co_code")
        except Exception:
            return False
    pid = os.fork()
    if pid == 0:  # pragma: no cover - child process
        try:
            code = marshal.loads(data)
            os._exit(0 if hasattr(code, "co_code") else 1)
        except BaseException:
            os._exit(1)
    try:
        _, status = os.waitpid(pid, 0)
    except OSError:
        return False
    return os.WIFEXITED(status) and os.WEXITSTATUS(status) == 0


def _load_marshalled(data: bytes) -> tuple[Any, bytes, int]:
    """Try plausible pyc header offsets and return (code, marshal_bytes, offset)."""
    attempts = [16, 12, 8, 0]
    last_error: Exception | None = None
    for offset in attempts:
        if offset > len(data):
            continue
        payload = data[offset:]
        if not _marshal_code_ok(payload):
            last_error = ForensicsError("candidate is not a code object")
            continue
        try:
            code = marshal.loads(payload)
        except Exception as exc:  # noqa: BLE001
            last_error = exc
            continue
        if hasattr(code, "co_code"):
            return code, payload, offset
    raise ForensicsError(f"could not load marshal code object: {last_error}")


def _summary_for_code(code: Any, *, max_consts: int = 80) -> dict[str, Any]:
    names = [str(item) for item in getattr(code, "co_names", ())]
    varnames = [str(item) for item in getattr(code, "co_varnames", ())]
    consts_summary: list[dict[str, Any]] = []
    byte_consts: list[dict[str, Any]] = []
    strings: list[str] = []
    for const in getattr(code, "co_consts", ()):
        if isinstance(const, bytes):
            item = {
                "type": "bytes",
                "len": len(const),
                "sha256": _sha256_bytes(const),
                "preview_hex": const[:48].hex(),
                "printable": _printable_ratio(const[:4096]) > 0.85,
            }
            if len(const) > 48:
                item["preview_text"] = _text_preview(const, 160)
            consts_summary.append(item)
            if len(const) >= 64:
                byte_consts.append(item)
        elif isinstance(const, str):
            if 2 <= len(const) <= 400:
                strings.append(const)
            consts_summary.append({"type": "str", "len": len(const), "value": const[:200]})
        elif hasattr(const, "co_code"):
            consts_summary.append({"type": "code", "name": getattr(const, "co_name", ""), "firstlineno": getattr(const, "firstlineno", 0)})
        elif isinstance(const, (int, float, bool, type(None))):
            consts_summary.append({"type": type(const).__name__, "value": const if not isinstance(const, bytes) else ""})
        else:
            consts_summary.append({"type": type(const).__name__})
    joined = " ".join(names + varnames + strings)
    nested: list[Any] = []
    try:
        nested = _walk_codes(code)[1:]
    except Exception:
        nested = []
    nested_names: list[str] = []
    for child in nested:
        nested_names.extend(str(item) for item in getattr(child, "co_names", ()))
        nested_names.extend(str(item) for item in getattr(child, "co_varnames", ()))
        nested_names.extend(str(item) for item in getattr(child, "co_consts", ()) if isinstance(item, str))
    joined = " ".join([joined, *nested_names])
    suspicious = sorted({token for token in _SUSPICIOUS_TOKENS if re.search(rf"\b{re.escape(token)}\b", joined)})
    urls = sorted(set(re.findall(r"https?://[^\s\"']+", joined)))[:20]
    domains = sorted(set(re.findall(r"\b(?:[a-z0-9-]+\.)+[a-z]{2,}\b", joined, re.I)))[:20]
    paths = sorted(set(re.findall(r"[~/][\w./-]{2,}", joined)))[:20]
    return {
        "name": getattr(code, "co_name", ""),
        "filename": getattr(code, "co_filename", ""),
        "firstlineno": getattr(code, "firstlineno", 0),
        "argcount": getattr(code, "co_argcount", 0),
        "names": names[:120],
        "varnames": varnames[:120],
        "nested_code_objects": len(nested),
        "nested_names": nested_names[:120],
        "consts": consts_summary[:max_consts],
        "byte_consts": byte_consts,
        "strings": strings[:120],
        "suspicious": suspicious,
        "urls": urls,
        "domains": domains,
        "paths": paths,
    }


def _walk_codes(code: Any, *, depth: int = 0, limit: int = 40) -> list[Any]:
    found: list[Any] = []

    def visit(item: Any, level: int) -> None:
        if len(found) >= limit or level > 8:
            return
        found.append(item)
        for const in getattr(item, "co_consts", ()):
            if hasattr(const, "co_code"):
                visit(const, level + 1)

    visit(code, depth)
    return found


def _disassemble(code: Any, marshal_bytes: bytes, version: str, *, use_docker: bool) -> tuple[str, str]:
    """Disassemble with the matching interpreter when possible."""
    host = f"{os.sys.version_info.major}.{os.sys.version_info.minor}"
    if version == host or not version:
        try:
            stream = io.StringIO()
            dis.dis(code, depth=2, file=stream)
            return stream.getvalue(), ""
        except Exception as exc:  # noqa: BLE001
            return "", f"host dis failed: {exc}"
    if not use_docker or not shutil.which("docker"):
        return "", f"code is Python {version}, host is {host}; set use_docker=true with a matching image"
    interpreter = {"3.11": "python3.11", "3.12": "python3"}.get(version)
    if not interpreter:
        return "", f"no matching interpreter for Python {version} (host {host})"
    image = os.environ.get("CTF_HUNTER_SOLVER_IMAGE", "ctf-hunter-solver:latest")
    with tempfile.TemporaryDirectory(prefix="ctf-dis-") as tmp:
        root = Path(tmp)
        (root / "stage.marshal").write_bytes(marshal_bytes)
        (root / "run.py").write_text(
            "import marshal, dis, sys\n"
            "co = marshal.loads(open('stage.marshal','rb').read())\n"
            "dis.dis(co, depth=2)\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            ["docker", "run", "--rm", "-v", f"{root}:/w", "-w", "/w", image, interpreter, "run.py"],
            capture_output=True,
            text=True,
            timeout=120,
            errors="replace",
        )
        if proc.returncode != 0:
            return "", (proc.stderr or "docker dis failed").strip()[:1000]
        return proc.stdout, ""


def _candidate_key_materials(target: Path, extra: list[str] | None = None) -> list[dict[str, Any]]:
    """Build hash materials from sibling files and explicit extra material."""
    materials: list[dict[str, Any]] = []
    parent = target.parent
    siblings = [
        path
        for path in sorted(parent.iterdir(), key=lambda item: item.name.lower())
        if path.is_file() and path != target and path.stat().st_size <= 4 * 1024 * 1024
    ][:6]
    contents = [(path.name, path.read_bytes()) for path in siblings]
    orders: list[tuple[str, list[tuple[str, bytes]]]] = []
    if contents:
        orders.append(("name-order", contents))
        orders.append(("reverse-name-order", list(reversed(contents))))
        by_mtime = sorted(contents, key=lambda item: (parent / item[0]).stat().st_mtime)
        orders.append(("mtime-order", by_mtime))
        by_size = sorted(contents, key=lambda item: len(item[1]))
        orders.append(("size-order", by_size))
        # All permutations for small sibling sets; bounded to avoid explosion.
        if len(contents) <= 4:
            for permutation in itertools.permutations(contents):
                orders.append(("permutation:" + ",".join(item[0] for item in permutation), list(permutation)))
    seen_orders: set[tuple[str, ...]] = set()
    for label, items in orders:
        key = tuple(item[0] for item in items)
        if key in seen_orders:
            continue
        seen_orders.add(key)
        material = b"".join(item[1] for item in items)
        materials.append({"label": f"{label}:{','.join(key)}", "data": material})
    for path in siblings:
        try:
            materials.append({"label": f"file:{path.name}", "data": path.read_bytes()})
        except OSError:
            continue
    materials.extend(
        [
            {"label": "sha256(pyc)", "data": target.read_bytes()},
            {"label": "filename", "data": target.name.encode()},
            {"label": "empty", "data": b""},
            {"label": "hostname", "data": socket.gethostname().lower().encode()},
        ]
    )
    for raw in extra or []:
        material = _parse_material(raw)
        if material is not None:
            materials.append({"label": f"extra:{raw[:40]}", "data": material})
    # De-duplicate by bytes.
    unique: list[dict[str, Any]] = []
    seen_data: set[bytes] = set()
    for item in materials:
        if item["data"] in seen_data:
            continue
        seen_data.add(item["data"])
        unique.append(item)
    return unique


def _parse_material(raw: str) -> bytes | None:
    value = (raw or "").strip()
    if not value:
        return None
    if value.startswith("hex:"):
        try:
            return bytes.fromhex(value[4:])
        except ValueError:
            return None
    if value.startswith("b64:"):
        try:
            return base64.b64decode(value[4:])
        except Exception:
            return None
    if value.startswith("text:"):
        return value[5:].encode()
    if value.startswith("file:"):
        path = Path(value[5:]).expanduser()
        if path.is_file():
            return path.read_bytes()
        return None
    path = Path(value).expanduser()
    if path.is_file():
        return path.read_bytes()
    return value.encode()


def _attempt_unpack(blob: bytes, materials: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Try direct zlib/marshal and hashed XOR keystream variants."""
    results: list[dict[str, Any]] = []
    attempts: list[tuple[str, bytes]] = [("direct", blob)]
    for material in materials:
        data = material["data"]
        for hash_name in ("sha256", "sha1", "md5"):
            try:
                digest = hashlib.new(hash_name, data).digest()
            except Exception:
                continue
            attempts.append((f"{hash_name}({material['label']})", digest))
    seen: set[str] = set()
    for label, key in attempts:
        if label in seen:
            continue
        seen.add(label)
        for counter_bytes in (4, 8):
            try:
                decrypted = _xor_keystream(blob, key, mode="sha256_counter", counter_bytes=counter_bytes)
            except Exception:
                continue
            candidates = [("zlib", decrypted)]
            try:
                candidates.insert(0, ("raw", decrypted))
                decoded = zlib.decompress(decrypted)
                candidates.append(("zlib", decoded))
            except Exception:
                pass
            for transform, candidate in candidates:
                if not _marshal_code_ok(candidate):
                    continue
                try:
                    code = marshal.loads(candidate)
                except Exception:
                    continue
                if hasattr(code, "co_code"):
                    results.append(
                        {
                            "recipe": f"{label};sha256-counter-{counter_bytes};{transform}",
                            "code": code,
                            "marshal": candidate,
                        }
                    )
                    return results
    # Last resort: a plain zlib/marshal blob.
    for transform, decoder in (("zlib", zlib.decompress), ("gzip", gzip.decompress)):
        try:
            decoded = decoder(blob)
        except Exception:
            continue
        if not _marshal_code_ok(decoded):
            continue
        try:
            code = marshal.loads(decoded)
        except Exception:
            continue
        if hasattr(code, "co_code"):
            results.append({"recipe": f"direct;{transform}", "code": code, "marshal": decoded})
            break
    return results


def _unpack_python_loader_inprocess(
    path: Path,
    *,
    max_stages: int = 6,
    key_materials: list[str] | None = None,
    out_dir: Path | None = None,
    use_docker: bool = True,
) -> dict[str, Any]:
    """Unpack a .pyc and any loader stages reachable through hashed XOR + zlib."""
    if not path.is_file():
        raise ForensicsError(f"file not found: {path}")
    data = path.read_bytes()
    magic = data[:4].hex()
    version = _MAGIC_VERSIONS.get(magic, "")
    code, marshal_bytes, offset = _load_marshalled(data)
    if out_dir is None:
        out_dir = Path(tempfile.mkdtemp(prefix="ctf-pyc-"))
    out_dir.mkdir(parents=True, exist_ok=True)

    materials = _candidate_key_materials(path, key_materials)
    stages: list[dict[str, Any]] = []
    queue: list[tuple[int, Any, bytes, str, str]] = [(0, code, marshal_bytes, str(path), "source")]
    seen_marshal: set[str] = {_sha256_bytes(marshal_bytes)}
    while queue and len(stages) < max_stages:
        index, current, current_marshal, source, recipe = queue.pop(0)
        summary = _summary_for_code(current)
        disassembly, dis_note = _disassemble(current, current_marshal, version, use_docker=use_docker)
        summary["disassembly"] = _bounded_text(disassembly, 24000)
        summary["disassembly_note"] = dis_note
        summary["stage"] = index
        summary["source"] = source
        summary["recipe"] = recipe
        summary["marshal_sha256"] = _sha256_bytes(current_marshal)
        summary["marshal_size"] = len(current_marshal)
        stage_path = out_dir / f"stage{index}.marshal"
        stage_path.write_bytes(current_marshal)
        summary["marshal_path"] = str(stage_path)
        stages.append(summary)

        for nested in _walk_codes(current):
            for const in getattr(nested, "co_consts", ()):
                if not isinstance(const, bytes) or len(const) < 64:
                    continue
                if _sha256_bytes(const) in seen_marshal:
                    continue
                for attempt in _attempt_unpack(const, materials):
                    nested_marshal = attempt["marshal"]
                    digest = _sha256_bytes(nested_marshal)
                    if digest in seen_marshal:
                        continue
                    seen_marshal.add(digest)
                    queue.append(
                        (
                            len(stages) + len(queue),
                            attempt["code"],
                            nested_marshal,
                            str(path),
                            f"blob[{len(const)}] -> {attempt['recipe']}",
                        )
                    )
                    break
    return {
        "path": str(path),
        "size": len(data),
        "sha256": _sha256_bytes(data),
        "magic": magic,
        "python_version": version or "unknown",
        "header_offset": offset,
        "stages": stages,
        "stage_count": len(stages),
        "key_materials": [item["label"] for item in materials],
        "next": (
            "Read the last stage's suspicious APIs and KDF recipe. If it references an image/time key, "
            "run stego_palette_sampler and recover_prng_seed, then kdf_search over the candidate materials."
        ),
    }


_PYC_WORKER = r'''
import json, os, sys
from pathlib import Path
os.environ["CTF_FORENSICS_WORKER"] = "1"
from ctf_hunter_mcp.forensics import unpack_python_loader
path, out_dir, max_stages, keys_json, use_docker = sys.argv[1:6]
result = unpack_python_loader(
    Path(path),
    max_stages=int(max_stages),
    key_materials=json.loads(keys_json),
    out_dir=Path(out_dir) if out_dir else None,
    use_docker=use_docker == "1",
)
sys.stdout.write("\n__CTF_JSON__\n" + json.dumps(result))
sys.stdout.flush()
os._exit(0)
'''


def unpack_python_loader(
    path: Path,
    *,
    max_stages: int = 6,
    key_materials: list[str] | None = None,
    out_dir: Path | None = None,
    use_docker: bool = True,
) -> dict[str, Any]:
    """Unpack a pyc in a disposable worker to survive malformed marshal data.

    Cross-version code objects (for example Python 3.12 under a 3.13 host) can
    crash the interpreter during deallocation or garbage collection.  The
    worker exits with ``os._exit`` after emitting JSON, so only the parent MCP
    server survives.
    """
    if _IN_WORKER:
        return _unpack_python_loader_inprocess(
            path,
            max_stages=max_stages,
            key_materials=key_materials,
            out_dir=out_dir,
            use_docker=use_docker,
        )
    worker_out = str(out_dir) if out_dir else ""
    env = os.environ.copy()
    env["CTF_FORENSICS_WORKER"] = "1"
    try:
        proc = subprocess.run(
            [
                sys.executable,
                "-c",
                _PYC_WORKER,
                str(path),
                worker_out,
                str(max_stages),
                json.dumps(key_materials or []),
                "1" if use_docker else "0",
            ],
            capture_output=True,
            text=True,
            timeout=300,
            env=env,
            errors="replace",
        )
    except subprocess.TimeoutExpired as exc:
        raise ForensicsError("pyc worker timed out after 300s") from exc
    marker = "__CTF_JSON__"
    if marker in proc.stdout:
        payload = proc.stdout.split(marker, 1)[1].strip()
        try:
            return json.loads(payload)
        except json.JSONDecodeError as exc:
            raise ForensicsError(f"pyc worker returned invalid JSON: {exc}") from exc
    detail = (proc.stderr or proc.stdout or "").strip()[-1500:]
    raise ForensicsError(
        f"pyc worker failed (exit {proc.returncode}); the loader may be malformed. {detail}"
    )


# ---------------------------------------------------------------------------
# PRNG seed recovery
# ---------------------------------------------------------------------------


def _parse_draw(spec: str) -> dict[str, Any]:
    text = (spec or "").strip().lower()
    if text.startswith("randbytes:"):
        return {"method": "randbytes", "bytes": _safe_int(text.split(":", 1)[1], 8)}
    if text.startswith("getrandbits:"):
        return {"method": "getrandbits", "bits": _safe_int(text.split(":", 1)[1], 64)}
    if text.startswith("randint:"):
        parts = text.split(":")
        if len(parts) == 3:
            return {"method": "randint", "a": _safe_int(parts[1]), "b": _safe_int(parts[2])}
    if text == "random":
        return {"method": "random"}
    raise ForensicsError(f"unsupported draw spec: {spec}")


def _apply_draw(rng: random.Random, draw: dict[str, Any]) -> bytes:
    method = draw["method"]
    if method == "randbytes":
        return rng.randbytes(max(0, int(draw["bytes"])))
    if method == "getrandbits":
        bits = max(1, int(draw["bits"]))
        value = rng.getrandbits(bits)
        return value.to_bytes((bits + 7) // 8, "big")
    if method == "randint":
        return int(rng.randint(int(draw["a"]), int(draw["b"]))).to_bytes(8, "big")
    if method == "random":
        return struct.pack(">d", rng.random())
    raise ForensicsError(f"unsupported draw method: {method}")


def _encode_for_compare(data: bytes, encoding: str) -> str:
    enc = (encoding or "base32").lower()
    if enc in ("base32", "b32"):
        return base64.b32encode(data).decode().rstrip("=").lower()
    if enc in ("base32hex", "b32hex"):
        return base64.b32hexencode(data).decode().rstrip("=").lower()
    if enc in ("base64", "b64", "base64url"):
        return base64.urlsafe_b64encode(data).decode().rstrip("=")
    if enc == "hex":
        return data.hex()
    if enc == "raw":
        return data.decode("latin-1")
    raise ForensicsError(f"unsupported encoding: {encoding}")


def _normalize_observed(value: str, encoding: str) -> str:
    text = (value or "").strip()
    if text.startswith(("h-", "e-")):
        text = text[2:]
    if "-" in text and encoding.lower() in ("base32", "b32"):
        # A DNS marker may still carry an index prefix; prefer the last segment.
        text = text.rsplit("-", 1)[-1]
    if encoding.lower() in ("base32", "b32"):
        return text.rstrip("=").lower()
    if encoding.lower() == "hex":
        return text.lower()
    return text.rstrip("=")


def recover_prng_seed(
    observed: str,
    *,
    encoding: str = "base32",
    center_ms: int = 0,
    window_ms: int = 120_000,
    start_ms: int = 0,
    end_ms: int = 0,
    draws: list[str] | None = None,
    target_index: int = -1,
    max_seeds: int = 2_000_000,
    max_matches: int = 5,
) -> dict[str, Any]:
    """Brute-force ``random.seed(int)`` using an observed encoded draw.

    The default draw sequence matches a common pattern: 16 random bytes for a
    salt, then 8 random bytes for a nonce (``target_index=-1``).
    """
    target = _normalize_observed(observed, encoding)
    if not target:
        raise ForensicsError("observed value is empty")
    draw_specs = draws or ["randbytes:16", "randbytes:8"]
    parsed_draws = [_parse_draw(item) for item in draw_specs]
    if start_ms and end_ms:
        start, end = int(start_ms), int(end_ms)
    elif center_ms:
        half = max(0, int(window_ms)) // 2
        start, end = int(center_ms) - half, int(center_ms) + half
    else:
        raise ForensicsError("provide center_ms or start_ms/end_ms")
    if end < start:
        start, end = end, start
    count = end - start + 1
    if count > max_seeds:
        raise ForensicsError(f"window has {count} seeds; limit is {max_seeds}")
    started = time.time()
    matches: list[dict[str, Any]] = []
    checked = 0
    for seed in range(start, end + 1):
        checked += 1
        rng = random.Random(seed)
        values: list[bytes] = []
        try:
            for draw in parsed_draws:
                values.append(_apply_draw(rng, draw))
        except Exception:
            continue
        if not values:
            continue
        index = target_index if target_index >= 0 else len(values) + target_index
        if index < 0 or index >= len(values):
            raise ForensicsError(f"target_index {target_index} is out of range for {len(values)} draws")
        if _encode_for_compare(values[index], encoding) == target:
            matches.append(
                {
                    "seed": seed,
                    "seed_hex": f"{seed:x}",
                    "draws_hex": [value.hex() for value in values],
                    "target_hex": values[index].hex(),
                }
            )
            if len(matches) >= max_matches:
                break
    return {
        "observed": target,
        "encoding": encoding,
        "draws": draw_specs,
        "target_index": target_index,
        "window": {"start_ms": start, "end_ms": end, "count": count},
        "checked": checked,
        "elapsed_ms": int((time.time() - started) * 1000),
        "matches": matches,
        "match": matches[0] if matches else None,
    }


# ---------------------------------------------------------------------------
# KDF search
# ---------------------------------------------------------------------------


def _parse_input(name: str, raw: str) -> dict[str, Any]:
    value = (raw or "").strip()
    if value.startswith("hex:"):
        data, kind = bytes.fromhex(value[4:]), "hex"
    elif value.startswith("b64:"):
        data, kind = base64.b64decode(value[4:]), "b64"
    elif value.startswith("text:"):
        data, kind = value[5:].encode(), "text"
    elif value.startswith("file:"):
        path = Path(value[5:]).expanduser()
        if not path.is_file():
            raise ForensicsError(f"input file not found: {path}")
        data, kind = path.read_bytes(), "file"
    elif value == "hostname":
        data, kind = socket.gethostname().lower().encode(), "hostname"
    elif value.startswith("env:"):
        data, kind = os.environ.get(value[4:], "").encode(), "env"
    else:
        path = Path(value).expanduser()
        if path.is_file():
            data, kind = path.read_bytes(), "file"
        else:
            data, kind = value.encode(), "text"
    return {"name": name or kind, "data": data, "kind": kind}


def _check_verifier(data: bytes, verifier: dict[str, Any]) -> bool:
    kind = str(verifier.get("type") or verifier.get("kind") or "").lower()
    value = verifier.get("value", "")
    if kind in ("magic", "prefix"):
        try:
            return data.startswith(bytes.fromhex(str(value)))
        except ValueError:
            return data.startswith(str(value).encode())
    if kind == "suffix":
        try:
            return data.endswith(bytes.fromhex(str(value)))
        except ValueError:
            return data.endswith(str(value).encode())
    if kind == "regex":
        try:
            return re.search(str(value), data.decode("utf-8", "replace")) is not None
        except re.error:
            return False
    if kind == "crc32":
        return f"{zlib.crc32(data) & 0xFFFFFFFF:08x}" == str(value).lower()
    if kind == "length":
        return len(data) == _safe_int(value, -1)
    if kind == "sha256":
        return _sha256_bytes(data) == str(value).lower()
    if kind == "base32":
        return _encode_for_compare(data, "base32") == _normalize_observed(str(value), "base32")
    return False


def kdf_search(
    inputs: list[dict[str, str] | str],
    *,
    ciphertext: bytes = b"",
    nonce: bytes = b"",
    verifier: dict[str, Any] | None = None,
    hashes: list[str] | None = None,
    separators: list[str] | None = None,
    modes: list[str] | None = None,
    max_inputs: int = 4,
    max_combinations: int = 20_000,
    out_path: Path | None = None,
) -> dict[str, Any]:
    """Compose candidate keys from named inputs and test them against a verifier.

    Inputs are strings such as ``hex:...``, ``text:...``, ``file:...`` or
    ``hostname``.  A recipe is a permutation + separator + hash + mode; the
    default modes test the digest directly and as a SHA-256-counter XOR key.
    """
    if verifier is None:
        raise ForensicsError("verifier is required")
    parsed: list[dict[str, Any]] = []
    for index, item in enumerate(inputs or []):
        if isinstance(item, dict):
            parsed.append(_parse_input(str(item.get("name") or f"input{index}"), str(item.get("value") or "")))
        else:
            parsed.append(_parse_input(f"input{index}", str(item)))
    if not parsed:
        raise ForensicsError("at least one input is required")
    hash_names = hashes or ["sha256", "sha1", "md5", "blake2b"]
    separators = separators if separators is not None else ["", "|", ":", "\n"]
    modes = modes or ["direct", "xor_sha256_counter", "xor_repeating"]
    started = time.time()
    matches: list[dict[str, Any]] = []
    tested = 0
    combinations = 0
    for size in range(1, min(max_inputs, len(parsed)) + 1):
        for order in itertools.permutations(parsed, size):
            for separator in separators:
                material = separator.encode().join(item["data"] for item in order)
                for hash_name in hash_names:
                    try:
                        digest = hashlib.new(hash_name, material).digest()
                    except Exception:
                        continue
                    for mode in modes:
                        combinations += 1
                        if combinations > max_combinations or len(matches) >= 10:
                            break
                        candidate = digest
                        if mode == "xor_sha256_counter" and ciphertext:
                            try:
                                candidate = _xor_keystream(ciphertext, digest, mode="sha256_counter", nonce=nonce)
                            except Exception:
                                continue
                        elif mode == "xor_repeating" and ciphertext:
                            try:
                                candidate = _xor_keystream(ciphertext, digest, mode="repeating")
                            except Exception:
                                continue
                        tested += 1
                        hit = _check_verifier(candidate, verifier)
                        transform = "raw"
                        if not hit and mode.startswith("xor"):
                            try:
                                candidate = zlib.decompress(candidate)
                                hit = _check_verifier(candidate, verifier)
                                transform = "zlib"
                            except Exception:
                                pass
                        if not hit:
                            continue
                        match = {
                            "recipe": {
                                "inputs": [item["name"] for item in order],
                                "separator": separator,
                                "hash": hash_name,
                                "mode": mode,
                                "transform": transform,
                            },
                            "key_sha256": _sha256_bytes(digest),
                            "nonce_sha256": _sha256_bytes(nonce) if nonce else "",
                            "data_len": len(candidate),
                            "data_sha256": _sha256_bytes(candidate),
                            "data_hex": candidate.hex(),
                            "preview": _text_preview(candidate, 500),
                            "kind": _file_kind_dict(candidate),
                        }
                        matches.append(match)
                        if out_path is not None:
                            out_path.parent.mkdir(parents=True, exist_ok=True)
                            out_path.write_bytes(candidate)
                            match["out_path"] = str(out_path)
                        if len(matches) >= 5:
                            break
                    if len(matches) >= 5:
                        break
                if len(matches) >= 5:
                    break
            if len(matches) >= 5:
                break
        if len(matches) >= 5:
            break
    return {
        "inputs": [item["name"] for item in parsed],
        "tested": tested,
        "combinations": combinations,
        "elapsed_ms": int((time.time() - started) * 1000),
        "matches": matches,
        "match": matches[0] if matches else None,
        "out_path": str(out_path) if out_path and matches else "",
    }


# ---------------------------------------------------------------------------
# Image palette / sampling stego
# ---------------------------------------------------------------------------

KRORMA_PRESET = {
    "colors": [(178, 34, 52), (242, 238, 228), (36, 62, 130), (28, 110, 72)],
    "count": 128,
    "multiplier": 397,
    "offset": 11,
    "modulus": 1024,
    "cols": 32,
    "step": 15,
    "u0": -240,
    "v0": -240,
    "center": [322, 316],
    "rotate_deg": -5.7,
    "neighborhood": 3,
    "mode": "nearest",
    "bits_per_pick": 2,
}


def _parse_color(value: Any) -> tuple[int, int, int]:
    if isinstance(value, (list, tuple)) and len(value) >= 3:
        return (int(value[0]) & 255, int(value[1]) & 255, int(value[2]) & 255)
    text = str(value).strip().lstrip("#")
    if len(text) == 6:
        return tuple(int(text[index : index + 2], 16) for index in (0, 2, 4))  # type: ignore[return-value]
    raise ForensicsError(f"invalid color: {value}")


def _auto_colors(image: Any, count: int) -> list[tuple[int, int, int]]:
    colors = image.getcolors(maxcolors=image.width * image.height) or []
    colors.sort(key=lambda item: item[0], reverse=True)
    picked: list[tuple[int, int, int]] = []
    for _, color in colors:
        if len(picked) >= count:
            break
        if any(sum((a - b) ** 2 for a, b in zip(color, existing)) < 900 for existing in picked):
            continue
        picked.append(tuple(int(channel) for channel in color[:3]))  # type: ignore[arg-type]
    return picked


def _generate_points(grid: dict[str, Any]) -> list[tuple[int, int]]:
    count = int(grid.get("count", 128))
    multiplier = int(grid.get("multiplier", 397))
    offset = int(grid.get("offset", 11))
    modulus = int(grid.get("modulus", 1024))
    cols = int(grid.get("cols", 32))
    step = float(grid.get("step", 15))
    u0 = float(grid.get("u0", -240))
    v0 = float(grid.get("v0", -240))
    center = grid.get("center", [322, 316])
    cx, cy = float(center[0]), float(center[1])
    angle = math.radians(float(grid.get("rotate_deg", 0)))
    cs, sn = math.cos(angle), math.sin(angle)
    points: list[tuple[int, int]] = []
    for index in range(count):
        row, col = divmod((index * multiplier + offset) % modulus, cols)
        u = u0 + (col + 0.5) * step
        v = v0 + (row + 0.5) * step
        x = round(cx + u * cs - v * sn)
        y = round(cy + u * sn + v * cs)
        points.append((x, y))
    return points


def stego_palette_sampler(
    image_path: Path,
    *,
    colors: list[Any] | None = None,
    points: list[list[int]] | None = None,
    grid: dict[str, Any] | None = None,
    preset: str = "",
    neighborhood: int | None = None,
    mode: str | None = None,
    bits_per_pick: int | None = None,
    channel: int = 0,
    lsb_bit: int = 0,
    max_bytes: int = 4096,
) -> dict[str, Any]:
    """Extract a bit stream from sampled pixels and a small palette.

    ``mode='nearest'`` classifies each sampled neighborhood against the palette
    (2 bits per pick for four colors); ``mode='lsb'`` reads one channel bit at
    each point.  Geometry can be explicit points or a ``grid`` spec.  The
    ``preset='krorma'`` form is the 128-point rotated catalogue sampler.
    """
    if Image is None:
        raise ForensicsError("Pillow is required for image sampling")
    if not image_path.is_file():
        raise ForensicsError(f"image not found: {image_path}")
    if preset:
        preset_data = {"krorma": KRORMA_PRESET}.get(preset.lower())
        if not preset_data:
            raise ForensicsError(f"unknown preset: {preset}")
        merged = dict(preset_data)
        if grid:
            merged.update(grid)
        grid = merged
        colors = colors or list(preset_data["colors"])
    image = Image.open(image_path).convert("RGB")
    width, height = image.size
    pixels = image.load()

    if points:
        sample_points = [(int(item[0]), int(item[1])) for item in points]
    elif grid:
        sample_points = _generate_points(grid)
    else:
        raise ForensicsError("provide points, grid, or preset")

    mode = (mode or (grid or {}).get("mode") or "nearest").lower()
    neighborhood = max(1, int(neighborhood or (grid or {}).get("neighborhood", 3)))
    target_colors: list[tuple[int, int, int]] = []
    if mode == "nearest":
        target_colors = [_parse_color(item) for item in (colors or _auto_colors(image, 4))]
        if len(target_colors) < 2:
            raise ForensicsError("at least two palette colors are required")
        bits_per_pick = int(bits_per_pick or max(1, (len(target_colors) - 1).bit_length()))
    else:
        bits_per_pick = 1

    half = neighborhood // 2
    value = 0
    bit_count = 0
    classes: Counter[int] = Counter()
    samples: list[dict[str, Any]] = []
    for x, y in sample_points:
        total = [0, 0, 0]
        count = 0
        for dy in range(-half, half + 1):
            for dx in range(-half, half + 1):
                px, py = x + dx, y + dy
                if 0 <= px < width and 0 <= py < height:
                    pixel = pixels[px, py]
                    for index in range(3):
                        total[index] += pixel[index]
                    count += 1
        if not count:
            continue
        mean = [item / count for item in total]
        if mode == "nearest":
            color_index = min(
                range(len(target_colors)),
                key=lambda index: sum((mean[channel] - target_colors[index][channel]) ** 2 for channel in range(3)),
            )
        else:
            color_index = (int(mean[channel]) >> int(lsb_bit)) & 1
        classes[color_index] += 1
        value = (value << bits_per_pick) | color_index
        bit_count += bits_per_pick
        if len(samples) < 30:
            samples.append({"x": x, "y": y, "mean": [round(item, 1) for item in mean], "class": color_index})

    byte_count = (bit_count + 7) // 8
    raw = value.to_bytes(byte_count, "big") if byte_count else b""
    hist = {str(key): count for key, count in classes.most_common()}
    warnings: list[str] = []
    if classes and max(classes.values()) / max(1, sum(classes.values())) > 0.9:
        warnings.append("one palette class dominates >90%; geometry or colors may be wrong")
    if all(x < 0 or x >= width or y < 0 or y >= height for x, y in sample_points[:20]):
        warnings.append("all sampled points are outside the image")
    return {
        "image": str(image_path),
        "size": [width, height],
        "mode": mode,
        "colors": target_colors,
        "points": len(sample_points),
        "bits_per_pick": bits_per_pick,
        "bits": bit_count,
        "bytes_len": len(raw),
        "bytes_hex": raw[: max_bytes * 2].hex(),
        "bytes_sha256": _sha256_bytes(raw),
        "text_preview": _text_preview(raw, 400),
        "class_histogram": hist,
        "samples": samples,
        "warnings": warnings,
    }
