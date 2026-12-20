"""MCP tools for artifact-level network, malware, PRNG, and stego forensics."""

from __future__ import annotations

import re
import shutil
import tempfile
import zipfile
from pathlib import Path
from typing import Any

from . import forensics
from .app import mcp
from .runtime import Runtime, get_runtime
from .verification import candidate_list
from .workspace import relative_attachment_path, sha256_file
from .tools import _allowed_read_path, _challenge, _error


def _settings(runtime: Runtime):
    return runtime.settings


def _artifact_path(
    runtime: Runtime,
    challenge: dict | None,
    raw: str,
    *,
    suffixes: tuple[str, ...],
    kinds: tuple[str, ...] = (),
) -> Path:
    """Resolve an explicit path, an attachment, or a workspace file."""
    settings = _settings(runtime)
    if raw:
        candidate = Path(raw).expanduser()
        if not candidate.is_absolute() and challenge:
            candidate = Path(challenge["workspace"]) / candidate
        if candidate.is_file():
            return _allowed_read_path(settings, candidate)
        resolved = _allowed_read_path(settings, raw)
        if resolved.is_file():
            return resolved
        raise forensics.ForensicsError(f"file not found: {raw}")
    if challenge:
        for attachment in runtime.db.list_attachments(challenge["id"]):
            path = relative_attachment_path(Path(challenge["workspace"]), attachment)
            suffix = path.suffix.lower()
            if suffix in suffixes or attachment.get("kind") in kinds:
                return path.resolve()
        workspace = Path(challenge["workspace"])
        for path in workspace.rglob("*"):
            if path.is_file() and path.suffix.lower() in suffixes:
                return path.resolve()
    raise forensics.ForensicsError(
        "no matching artifact found; pass a path or submit_challenge with the file"
    )


def _analysis_dir(challenge: dict | None, kind: str) -> Path:
    if challenge:
        root = Path(challenge["workspace"]) / "analysis" / kind
    else:
        root = Path(tempfile.mkdtemp(prefix=f"ctf-{kind}-"))
    root.mkdir(parents=True, exist_ok=True)
    return root


def _record(
    runtime: Runtime,
    challenge: dict | None,
    *,
    kind: str,
    value: str,
    source: str,
    metadata: dict[str, Any] | None = None,
    confidence: float = 0.8,
) -> None:
    if not challenge:
        return
    try:
        runtime.db.add_finding(
            challenge["id"],
            kind=kind,
            value=value[:4000],
            source=source[:1000],
            confidence=confidence,
            metadata=metadata or {},
        )
    except Exception:
        pass


def _slug(value: str, limit: int = 40) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", (value or "").lower()).strip("-")
    return (slug or "artifact")[:limit]


def _resolve_xor_key(raw: str) -> bytes | None:
    text = (raw or "").strip()
    if not text:
        return None
    if text.startswith("hex:"):
        return bytes.fromhex(text[4:])
    if re.fullmatch(r"[0-9a-fA-F]{16,}", text) and len(text) % 2 == 0:
        try:
            return bytes.fromhex(text)
        except ValueError:
            pass
    return text.encode()


# ================================================================ pcap triage
@mcp.tool()
def pcap_triage(
    challenge_id: str = "",
    pcap_path: str = "",
    max_objects: int = 100,
) -> dict[str, Any]:
    """Inventory a pcap: HTTP objects, DNS label clusters, hostnames, timeline.

    This is the first tool for any network-forensics challenge. It exports HTTP
    objects to the challenge workspace, hashes them, groups DNS queries by
    common suffix, extracts DHCP hostnames and TLS SNI, and returns a compact
    host/activity timeline. Follow up with ``decode_dns_exfil`` when a cluster
    has many equal-length labels, or ``unpack_python_loader`` for a downloaded
    pyc.
    """
    runtime = get_runtime()
    challenge = None
    try:
        if challenge_id:
            challenge = _challenge(runtime.db, challenge_id)
        pcap = _artifact_path(runtime, challenge, pcap_path, suffixes=(".pcap", ".pcapng", ".cap"), kinds=("pcap",))
        out_dir = _analysis_dir(challenge, "pcap_objects") / sha256_file(pcap)[:12]
        result = forensics.pcap_triage(pcap, out_dir=out_dir, max_objects=max(1, min(max_objects, 500)))
        _record(
            runtime,
            challenge,
            kind="pcap_triage",
            value=pcap.name,
            source=str(pcap),
            metadata={
                "sha256": result["sha256"],
                "counts": result["counts"],
                "hostnames": result["hostnames"][:10],
                "dns_clusters": result["dns"]["clusters"][:10],
                "objects": [
                    {"name": item["name"], "kind": item["kind"], "size": item["size"], "sha256": item["sha256"]}
                    for item in result["objects"][:20]
                ],
            },
        )
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:  # noqa: BLE001
        return _error("pcap_triage_failed", str(exc), "Pass pcap_path=... or submit the pcap as an attachment.")


@mcp.tool()
def decode_dns_exfil(
    challenge_id: str = "",
    pcap_path: str = "",
    domain: str = "",
    min_labels: int = 8,
    xor_key: str = "",
    xor_nonce: str = "",
    xor_mode: str = "sha256_counter",
    out_path: str = "",
) -> dict[str, Any]:
    """Reassemble DNS-label exfiltration into bytes.

    Handles common ``NNN-<payload>`` indices, ``h-<header>`` and
    ``e-<count>-<crc32>`` markers, retransmits, and base32/base32hex/hex/
    base64url/base36 payloads. It verifies the footer CRC, tries zlib/gzip/
    bzip2/xz/zip containers, and can XOR-decrypt with a known key.
    """
    runtime = get_runtime()
    challenge = None
    try:
        if challenge_id:
            challenge = _challenge(runtime.db, challenge_id)
        pcap = _artifact_path(runtime, challenge, pcap_path, suffixes=(".pcap", ".pcapng", ".cap"), kinds=("pcap",))
        queries = forensics.extract_dns_queries(pcap)
        if domain:
            needle = domain.rstrip(".").lower()
            selected = [item for item in queries if item["name"].lower().endswith(needle) or needle in item["name"].lower()]
        else:
            clusters = forensics.summarize_dns_clusters(queries, min_labels=min_labels)
            if not clusters:
                return _error(
                    "no_dns_cluster",
                    f"No DNS cluster with at least {min_labels} labels was found.",
                    "Pass domain=... or lower min_labels.",
                )
            suffix = clusters[0]["suffix"]
            selected = [item for item in queries if item["name"].endswith(suffix)]
        if len(selected) < 2:
            return _error("no_dns_labels", "Fewer than two matching DNS labels were found.")
        suffix = forensics._common_suffix([item["name"] for item in selected])
        key = _resolve_xor_key(xor_key)
        nonce = _resolve_xor_key(xor_nonce) or b""
        if out_path:
            destination = Path(out_path).expanduser()
            if not destination.is_absolute() and challenge:
                destination = Path(challenge["workspace"]) / destination
        else:
            destination = _analysis_dir(challenge, "dns") / f"exfil_{_slug(suffix)}.bin"
        result = forensics.decode_dns_labels(
            selected,
            suffix=suffix,
            xor_key=key,
            xor_nonce=nonce,
            xor_mode=xor_mode,
            out_path=destination,
        )
        _record(
            runtime,
            challenge,
            kind="dns_exfil",
            value=suffix,
            source=str(pcap),
            metadata={
                "encoding": result["encoding"],
                "chunks": result["chunks"],
                "ciphertext_len": result["ciphertext_len"],
                "ciphertext_sha256": result["ciphertext_sha256"],
                "crc32_ok": result["crc32_ok"],
                "header": result["header"],
                "footer": result["footer"],
                "best_transform": result["best_transform"],
                "best_kind": result["best_kind"],
                "out_path": result["out_path"],
            },
        )
        # Full ciphertext is needed for a follow-up kdf_search; cap only huge blobs.
        if len(result.get("ciphertext_hex", "")) > 16_000:
            result["ciphertext_hex"] = result["ciphertext_hex"][:16_000]
            result["ciphertext_hex_truncated"] = True
        result["clusters"] = forensics.summarize_dns_clusters(queries, min_labels=min_labels)[:10]
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:  # noqa: BLE001
        return _error("dns_decode_failed", str(exc), "Run pcap_triage first to inspect DNS clusters.")


# ================================================================ pyc loader
@mcp.tool()
def unpack_python_loader(
    challenge_id: str = "",
    path: str = "",
    max_stages: int = 6,
    key_materials: list[str] | None = None,
    use_docker: bool = True,
) -> dict[str, Any]:
    """Unpack a Python ``.pyc`` loader and any reachable marshalled stages.

    Detects Python 3.7-3.13 magic, reads constants safely, tries direct
    zlib/marshal and hashed-XOR keystreams built from sibling files, then
    disassembles each stage with the matching interpreter (Docker fallback).
    Never executes the code. If the path is a ZIP, the first ``.pyc`` member is
    extracted and analyzed.
    """
    runtime = get_runtime()
    challenge = None
    try:
        if challenge_id:
            challenge = _challenge(runtime.db, challenge_id)
        target = _artifact_path(runtime, challenge, path, suffixes=(".pyc", ".zip"))
        work = _analysis_dir(challenge, "pyc")
        if target.suffix.lower() == ".zip" and zipfile.is_zipfile(target):
            extract_dir = work / sha256_file(target)[:12]
            extract_dir.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(target) as archive:
                members = [name for name in archive.namelist() if name.lower().endswith(".pyc")]
                if not members:
                    return _error("no_pyc", "The ZIP has no .pyc members.")
                for member in archive.namelist():
                    destination = (extract_dir / member).resolve()
                    try:
                        destination.relative_to(extract_dir.resolve())
                    except ValueError:
                        continue
                    if member.endswith("/"):
                        destination.mkdir(parents=True, exist_ok=True)
                        continue
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    with archive.open(member) as source, destination.open("wb") as sink:
                        shutil.copyfileobj(source, sink)
                target = (extract_dir / members[0]).resolve()
        out_dir = work / sha256_file(target)[:12]
        result = forensics.unpack_python_loader(
            target,
            max_stages=max(1, min(max_stages, 12)),
            key_materials=key_materials or [],
            out_dir=out_dir,
            use_docker=use_docker,
        )
        # Persist full disassembly next to the stage bytes and keep the tool
        # response bounded.
        for stage in result["stages"]:
            disassembly = stage.get("disassembly") or ""
            if disassembly:
                path_obj = Path(stage["marshal_path"]).with_suffix(".dis.txt")
                path_obj.write_text(disassembly, encoding="utf-8", errors="replace")
                stage["disassembly_path"] = str(path_obj)
                stage["disassembly"] = disassembly[:6000]
                stage["disassembly_truncated"] = len(disassembly) > 6000
        _record(
            runtime,
            challenge,
            kind="pyc_loader",
            value=target.name,
            source=str(target),
            metadata={
                "sha256": result["sha256"],
                "python_version": result["python_version"],
                "stages": [
                    {
                        "stage": stage["stage"],
                        "name": stage["name"],
                        "recipe": stage["recipe"],
                        "suspicious": stage["suspicious"],
                        "domains": stage["domains"][:10],
                        "paths": stage["paths"][:10],
                        "marshal_path": stage["marshal_path"],
                    }
                    for stage in result["stages"]
                ],
            },
        )
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:  # noqa: BLE001
        return _error("pyc_unpack_failed", str(exc), "Pass the .pyc or the ZIP that contains it.")


# ================================================================ PRNG seed
@mcp.tool()
def recover_prng_seed(
    observed: str,
    challenge_id: str = "",
    encoding: str = "base32",
    center_ms: int = 0,
    window_ms: int = 120_000,
    start_ms: int = 0,
    end_ms: int = 0,
    draws: list[str] | None = None,
    target_index: int = -1,
) -> dict[str, Any]:
    """Brute-force ``random.seed(int)`` from an observed encoded value.

    Common malware pattern: ``random.seed(int(time.time()*1000))`` then
    ``randbytes(16)`` for a salt and ``randbytes(8)`` for a nonce. Pass the
    observed nonce label (``h-...`` is stripped automatically), a center
    timestamp in milliseconds from the pcap, and an optional draw sequence such
    as ``["randbytes:16", "randbytes:8"]``. Returns the seed plus every draw.
    """
    runtime = get_runtime()
    challenge = None
    try:
        if challenge_id:
            challenge = _challenge(runtime.db, challenge_id)
        result = forensics.recover_prng_seed(
            observed,
            encoding=encoding,
            center_ms=center_ms,
            window_ms=window_ms,
            start_ms=start_ms,
            end_ms=end_ms,
            draws=draws,
            target_index=target_index,
        )
        if result["match"]:
            _record(
                runtime,
                challenge,
                kind="prng_seed",
                value=str(result["match"]["seed"]),
                source="recover_prng_seed",
                metadata={
                    "observed": result["observed"],
                    "encoding": encoding,
                    "draws": result["draws"],
                    "draws_hex": result["match"]["draws_hex"],
                    "window": result["window"],
                },
                confidence=0.9,
            )
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:  # noqa: BLE001
        return _error("prng_recovery_failed", str(exc), "Provide center_ms from the pcap or start_ms/end_ms.")


# ================================================================ stego sampler
@mcp.tool()
def stego_palette_sampler(
    challenge_id: str = "",
    image_path: str = "",
    colors: list[Any] | None = None,
    points: list[list[int]] | None = None,
    grid: dict[str, Any] | None = None,
    preset: str = "",
    neighborhood: int = 0,
    mode: str = "",
    bits_per_pick: int = 0,
    channel: int = 0,
    lsb_bit: int = 0,
) -> dict[str, Any]:
    """Extract a bit stream from sampled pixels and a small palette.

    Use ``mode='nearest'`` with 2-4 palette colors for palette-index stego
    (2 bits per pick for four colors), or ``mode='lsb'`` for per-point channel
    bits. Geometry is explicit ``points=[[x,y],...]`` or a ``grid`` spec
    (count, multiplier, offset, modulus, cols, step, u0, v0, center,
    rotate_deg). The ``preset='krorma'`` form reproduces the 128-point rotated
    catalogue sampler and is useful for validating the same construction.
    """
    runtime = get_runtime()
    challenge = None
    try:
        if challenge_id:
            challenge = _challenge(runtime.db, challenge_id)
        image = _artifact_path(runtime, challenge, image_path, suffixes=(".png", ".jpg", ".jpeg", ".bmp", ".gif"))
        result = forensics.stego_palette_sampler(
            image,
            colors=colors,
            points=points,
            grid=grid,
            preset=preset,
            neighborhood=neighborhood or None,
            mode=mode or None,
            bits_per_pick=bits_per_pick or None,
            channel=channel,
            lsb_bit=lsb_bit,
        )
        out_dir = _analysis_dir(challenge, "stego")
        out_file = out_dir / f"{_slug(image.stem)}_{result['bytes_sha256'][:12]}.bin"
        out_file.write_bytes(bytes.fromhex(result["bytes_hex"]))
        result["out_path"] = str(out_file)
        _record(
            runtime,
            challenge,
            kind="stego_stream",
            value=image.name,
            source=str(image),
            metadata={
                "mode": result["mode"],
                "colors": result["colors"],
                "points": result["points"],
                "bytes_len": result["bytes_len"],
                "bytes_sha256": result["bytes_sha256"],
                "class_histogram": result["class_histogram"],
                "out_path": str(out_file),
            },
        )
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:  # noqa: BLE001
        return _error("stego_sampler_failed", str(exc), "Provide colors and a grid/points spec, or use preset='krorma'.")


# ================================================================ KDF search
@mcp.tool()
def kdf_search(
    inputs: list[dict[str, str] | str],
    verifier: dict[str, Any],
    challenge_id: str = "",
    ciphertext: str = "",
    ciphertext_encoding: str = "hex",
    ciphertext_path: str = "",
    nonce: str = "",
    hashes: list[str] | None = None,
    separators: list[str] | None = None,
    modes: list[str] | None = None,
    out_path: str = "",
) -> dict[str, Any]:
    """Compose candidate keys from named inputs and test a verifier.

    Inputs use prefixes: ``hex:...``, ``b64:...``, ``text:...``, ``file:...``,
    ``hostname``, ``env:NAME``. The tool tries permutations (up to four
    inputs), separators, hashes, and direct/SHA-256-counter-XOR/repeating-XOR
    modes. Verifiers: ``{"type":"magic","value":"504b0304"}``,
    ``{"type":"regex","value":"AICA\\\\{"}``, ``{"type":"crc32",...}``,
    ``{"type":"sha256",...}``, ``{"type":"length","value":N}``.
    """
    runtime = get_runtime()
    challenge = None
    try:
        if challenge_id:
            challenge = _challenge(runtime.db, challenge_id)
        if ciphertext_path:
            target = _artifact_path(runtime, challenge, ciphertext_path, suffixes=(), kinds=())
            cipher_bytes = target.read_bytes()
        elif ciphertext:
            if ciphertext_encoding == "hex":
                cipher_bytes = bytes.fromhex(ciphertext)
            elif ciphertext_encoding in ("base64", "b64"):
                import base64

                cipher_bytes = base64.b64decode(ciphertext)
            else:
                cipher_bytes = ciphertext.encode()
        else:
            cipher_bytes = b""
        if out_path:
            destination = Path(out_path).expanduser()
            if not destination.is_absolute() and challenge:
                destination = Path(challenge["workspace"]) / destination
        else:
            destination = _analysis_dir(challenge, "kdf") / "kdf_match.bin"
        resolved_inputs: list[dict[str, str] | str] = []
        for item in inputs:
            if isinstance(item, str) and item.startswith("file:"):
                resolved = _artifact_path(runtime, challenge, item[5:], suffixes=(), kinds=())
                resolved_inputs.append(f"file:{resolved}")
            elif isinstance(item, dict) and str(item.get("value", "")).startswith("file:"):
                resolved = _artifact_path(
                    runtime, challenge, str(item["value"])[5:], suffixes=(), kinds=()
                )
                resolved_inputs.append({**item, "value": f"file:{resolved}"})
            else:
                resolved_inputs.append(item)
        result = forensics.kdf_search(
            resolved_inputs,
            ciphertext=cipher_bytes,
            nonce=_resolve_xor_key(nonce) or b"",
            verifier=verifier,
            hashes=hashes,
            separators=separators,
            modes=modes,
            out_path=destination,
        )
        if result["match"]:
            _record(
                runtime,
                challenge,
                kind="kdf_match",
                value=result["match"]["recipe"]["hash"],
                source="kdf_search",
                metadata={
                    "recipe": result["match"]["recipe"],
                    "key_sha256": result["match"]["key_sha256"],
                    "data_sha256": result["match"]["data_sha256"],
                    "data_len": result["match"]["data_len"],
                    "kind": result["match"]["kind"],
                    "out_path": result["match"].get("out_path", ""),
                },
                confidence=0.9,
            )
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:  # noqa: BLE001
        return _error("kdf_search_failed", str(exc), "Check input prefixes and the verifier type.")


# ================================================================ manual steps
@mcp.tool()
def record_step(
    challenge_id: str,
    title: str,
    phase: str = "analysis",
    action: str = "",
    command: str = "",
    output: str = "",
    status: str = "success",
    evidence: list[dict[str, Any]] | None = None,
    duration_ms: int = 0,
) -> dict[str, Any]:
    """Record a manual analysis step for the timeline and write-up.

    Unlike the autonomous engine's steps, this does not require a solve run.
    Use it after each successful tool call so ``generate_writeup`` can show the
    real technique timeline instead of "No steps recorded".
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        step_id = runtime.db.add_manual_step(
            challenge["id"],
            phase=phase,
            title=title,
            action=action,
            command=command,
            output=output,
            status=status,
            evidence=evidence or [],
            duration_ms=duration_ms,
        )
        return {"ok": True, "challenge_id": challenge_id, "step_id": step_id, "status": status}
    except Exception as exc:  # noqa: BLE001
        return _error("record_step_failed", str(exc))


@mcp.tool()
def attach_evidence(
    challenge_id: str,
    path: str = "",
    candidate: str = "",
    note: str = "",
    row: str = "",
    offset: int | None = None,
    member: str = "",
) -> dict[str, Any]:
    """Attach an artifact/row/offset to a flag candidate.

    Use this after decrypting a container so the verification evidence points
    at the exact file (and optionally ZIP member, row, or byte offset) instead
    of only a free-form note.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        value = candidate.strip()
        if not value:
            candidates = candidate_list(runtime.db, challenge_id)
            if not candidates:
                return _error("no_candidate", "No candidate exists; pass candidate=... explicitly.")
            value = candidates[0]["value"]
        stored = runtime.db.get_candidate(challenge_id, value)
        if not stored:
            return _error("unknown_candidate", f"Candidate not found: {value}")
        ref: dict[str, Any] = {"type": "artifact", "note": note[:1000], "row": row[:500], "member": member[:500]}
        if path:
            target = _artifact_path(runtime, challenge, path, suffixes=(), kinds=())
            ref["source"] = str(target)
            ref["sha256"] = sha256_file(target)
            if offset is not None:
                ref["offset"] = int(offset)
        runtime.db.add_candidate(
            challenge_id,
            value=value,
            source=stored.get("source", ""),
            method=stored.get("method", ""),
            confidence=float(stored.get("confidence", 0.8)),
            evidence=[ref],
        )
        runtime.db.add_finding(
            challenge_id,
            kind="evidence",
            value=(note or path or value)[:2000],
            source=(path or "attach_evidence")[:1000],
            confidence=0.9,
            metadata=ref,
        )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "candidate": value,
            "evidence": ref,
            "candidate_record": runtime.db.get_candidate(challenge_id, value),
        }
    except Exception as exc:  # noqa: BLE001
        return _error("attach_evidence_failed", str(exc), "Pass an existing candidate and an allowed artifact path.")


# ================================================================ autotriage
@mcp.tool()
def forensics_autotriage(
    challenge_id: str = "",
    pcap_path: str = "",
    max_objects: int = 50,
) -> dict[str, Any]:
    """Run the default network-forensics chain and return next actions.

    Steps: pcap triage -> top DNS cluster decode -> extract ZIP objects ->
    analyze any contained ``.pyc``. It records each result as a finding. This
    is the fast path for challenges shaped like "download + DNS exfil" and does
    not guess custom stego geometry; use ``stego_palette_sampler`` for that.
    """
    runtime = get_runtime()
    challenge = None
    try:
        if challenge_id:
            challenge = _challenge(runtime.db, challenge_id)
        pcap = _artifact_path(runtime, challenge, pcap_path, suffixes=(".pcap", ".pcapng", ".cap"), kinds=("pcap",))
        out_dir = _analysis_dir(challenge, "pcap_objects") / sha256_file(pcap)[:12]
        triage = forensics.pcap_triage(pcap, out_dir=out_dir, max_objects=max(1, min(max_objects, 200)))
        summary: dict[str, Any] = {
            "ok": True,
            "challenge_id": challenge_id,
            "pcap": triage["pcap"],
            "counts": triage["counts"],
            "hostnames": triage["hostnames"][:10],
            "dns_clusters": triage["dns"]["clusters"][:10],
            "objects": triage["objects"][: max_objects],
            "dns": None,
            "pyc_stages": [],
            "next_steps": [],
        }
        _record(
            runtime,
            challenge,
            kind="pcap_triage",
            value=pcap.name,
            source=str(pcap),
            metadata={"sha256": triage["sha256"], "counts": triage["counts"]},
        )
        clusters = triage["dns"]["clusters"]
        if clusters and clusters[0]["count"] >= 8 and clusters[0]["indexed"]:
            suffix = clusters[0]["suffix"]
            selected = forensics.extract_dns_queries(pcap)
            selected = [item for item in selected if item["name"].endswith(suffix)]
            destination = _analysis_dir(challenge, "dns") / f"exfil_{_slug(suffix)}.bin"
            dns_result = forensics.decode_dns_labels(selected, suffix=suffix, out_path=destination)
            summary["dns"] = {
                key: dns_result[key]
                for key in (
                    "suffix",
                    "labels",
                    "chunks",
                    "chunks_total",
                    "missing_chunks",
                    "complete",
                    "encoding",
                    "header",
                    "footer",
                    "crc32_ok",
                    "ciphertext_len",
                    "ciphertext_sha256",
                    "best_transform",
                    "best_kind",
                    "out_path",
                )
            }
            _record(
                runtime,
                challenge,
                kind="dns_exfil",
                value=suffix,
                source=str(pcap),
                metadata={
                    "encoding": dns_result["encoding"],
                    "chunks": dns_result["chunks"],
                    "ciphertext_sha256": dns_result["ciphertext_sha256"],
                    "best_kind": dns_result["best_kind"],
                    "out_path": dns_result["out_path"],
                },
            )
            if dns_result["best_transform"] == "raw" and dns_result["best_kind"] == "binary":
                summary["next_steps"].append(
                    "DNS payload is still encrypted/compressed: run kdf_search with the recovered key material "
                    "(image grain + PRNG salt + hostname) and verifier magic=504b0304 or 7b."
                )
        for obj in triage["objects"]:
            if obj["kind"] != "archive" or not zipfile.is_zipfile(obj["path"]):
                continue
            extract_dir = _analysis_dir(challenge, "http_objects") / obj["sha256"][:12]
            extract_dir.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(obj["path"]) as archive:
                archive.extractall(extract_dir)
            for member in sorted(extract_dir.rglob("*.pyc")):
                try:
                    result = forensics.unpack_python_loader(
                        member,
                        out_dir=_analysis_dir(challenge, "pyc") / sha256_file(member)[:12],
                    )
                    summary["pyc_stages"].append(
                        {
                            "file": str(member),
                            "python_version": result["python_version"],
                            "stages": [
                                {
                                    "stage": stage["stage"],
                                    "name": stage["name"],
                                    "recipe": stage["recipe"],
                                    "suspicious": stage["suspicious"],
                                    "domains": stage["domains"][:10],
                                    "paths": stage["paths"][:10],
                                }
                                for stage in result["stages"]
                            ],
                        }
                    )
                    _record(
                        runtime,
                        challenge,
                        kind="pyc_loader",
                        value=member.name,
                        source=str(member),
                        metadata={"python_version": result["python_version"], "stages": len(result["stages"])},
                    )
                except Exception as exc:  # noqa: BLE001
                    summary["pyc_stages"].append({"file": str(member), "error": str(exc)})
        if not summary["next_steps"]:
            if summary["pyc_stages"]:
                summary["next_steps"].append(
                    "Read the stage-2 suspicious APIs. If a PNG and a time value are used, run "
                    "stego_palette_sampler and recover_prng_seed, then kdf_search."
                )
            if any(item["kind"] == "image" for item in triage["objects"]):
                summary["next_steps"].append(
                    "A downloaded image is present: run stego_palette_sampler with colors/grid from the "
                    "stage-2 code, or preset='krorma' for the 128-point catalogue construction."
                )
        return summary
    except Exception as exc:  # noqa: BLE001
        return _error("autotriage_failed", str(exc), "Pass pcap_path=... or submit the pcap first.")


@mcp.tool()
def forensics_help() -> dict[str, Any]:
    """Return the new artifact-first forensic tools and the recommended order."""
    return {
        "ok": True,
        "order": [
            "pcap_triage -> decode_dns_exfil",
            "unpack_python_loader -> (read stage-2 KDF/API)",
            "stego_palette_sampler -> recover_prng_seed -> kdf_search",
            "attach_evidence -> verify_flag -> generate_writeup",
        ],
        "tools": {
            "pcap_triage": "HTTP objects, DNS clusters, DHCP hostnames, TLS SNI, timeline",
            "decode_dns_exfil": "base32/hex/base64 label reassembly, CRC footer, containers, XOR",
            "unpack_python_loader": "pyc magic/const/stage unpacking, hashed-XOR+zlib, disassembly",
            "recover_prng_seed": "brute-force random.seed(int) from an observed label",
            "stego_palette_sampler": "palette-index / LSB sampling with geometry",
            "kdf_search": "named-input permutations x hash x XOR mode against a verifier",
            "record_step": "manual technique timeline for write-ups",
            "attach_evidence": "candidate -> file/member/row/offset evidence",
            "forensics_autotriage": "pcap triage + DNS decode + ZIP/pyc unpack in one call",
        },
    }
