"""Targeted key-material forging for sealed forensic blobs.

Given an attributed identity and the exact UTC time of an event, generate
identity+time candidates with every common separator, hash/encoding transform,
and stream-cipher layout.  Every run is recorded in a ledger so untested
separators/ciphers are visible instead of silently skipped.
"""

from __future__ import annotations

import base64
import binascii
import hashlib
import json
import logging
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

from .timeline import parse_timestamp

LOG = logging.getLogger(__name__)

SEPARATORS = ["|", ":", "-", "_", "/", "@", ".", " ", "::", "||", "#", "+", "\\", ",", "~", "=", ""]
HASH_MODES = ["raw", "md5", "sha1", "sha256", "sha512", "md5hex", "sha1hex", "sha256hex", "sha512hex", "base64"]
CIPHERS = ["xor", "rc4", "aes-ctr", "aes-cfb", "aes-ofb", "chacha20"]
KNOWN_PREFIXES = ["AICA{", "flag{", "FLAG{", "CTF{", "HTB{", "THM{", "picoCTF{"]

MAX_MATERIALS = 50_000
MAX_LEDGER_RUNS = 25


def _time_tokens(value: Any) -> list[tuple[str, str]]:
    parsed = parse_timestamp(value) if not isinstance(value, datetime) else value
    tokens: list[tuple[str, str]] = []
    raw = str(value or "").strip()
    if raw:
        tokens.append(("event_raw", raw))
    if parsed is None:
        return tokens
    utc = parsed.astimezone(timezone.utc)
    formats = [
        ("iso_z", "%Y-%m-%dT%H:%M:%SZ"),
        ("iso_offset", "%Y-%m-%dT%H:%M:%S+00:00"),
        ("space", "%Y-%m-%d %H:%M:%S"),
        ("exif", "%Y:%m:%d %H:%M:%S"),
        ("compact", "%Y%m%d%H%M%S"),
        ("date", "%Y-%m-%d"),
        ("date_compact", "%Y%m%d"),
        ("time", "%H:%M:%S"),
        ("time_compact", "%H%M%S"),
    ]
    for label, fmt in formats:
        tokens.append((label, utc.strftime(fmt)))
    tokens.append(("epoch", str(int(utc.timestamp()))))
    tokens.append(("epoch_ms", str(int(utc.timestamp() * 1000))))
    # Preserve the original local offset when the source value carries one.
    if parsed.tzinfo and parsed.utcoffset() is not None:
        tokens.append(("local_iso", parsed.strftime("%Y-%m-%dT%H:%M:%S%z")))
    seen: set[str] = set()
    unique = []
    for label, token in tokens:
        if token and token not in seen:
            seen.add(token)
            unique.append((label, token))
    return unique


def identity_time_materials(
    identity: str,
    event_time: Any,
    *,
    extra_tokens: Iterable[str] | None = None,
    max_materials: int = MAX_MATERIALS,
) -> list[dict]:
    """Generate ordered identity+event-time strings with exhaustive separators."""
    identity = (identity or "").strip()
    identities: list[tuple[str, str]] = []
    if identity:
        base = identity.lstrip("@").strip()
        variants = {
            base,
            base.lower(),
            base.upper(),
            base.replace("_", "-"),
            base.replace("-", "_"),
            base.replace("_", ""),
            base.replace("-", ""),
            base.lstrip("@"),
        }
        for index, value in enumerate(sorted(variants)):
            if value:
                identities.append((f"identity_{index}", value))
    for index, value in enumerate(extra_tokens or []):
        value = str(value or "").strip()
        if value:
            identities.append((f"extra_{index}", value))
    if not identities:
        identities = [("identity", identity)]

    times = _time_tokens(event_time)
    if not times:
        times = [("event_raw", str(event_time or "").strip())]
    times = [(label, value) for label, value in times if value]

    materials: list[dict] = []
    seen: set[str] = set()

    def add(
        material: str,
        source: str,
        identity_label: str = "",
        time_label: str = "",
        separator: str = "",
    ) -> None:
        material = material.strip()
        if not material or len(material) > 300 or material in seen:
            return
        seen.add(material)
        materials.append({
            "material": material,
            "source": source,
            "identity": identity_label,
            "event_time": time_label,
            "separator": separator,
        })

    for identity_label, identity_value in identities:
        add(identity_value, "identity", identity_label)
    for time_label, time_value in times:
        add(time_value, "event_time", "", time_label)
    for identity_label, identity_value in identities:
        for time_label, time_value in times:
            for separator in SEPARATORS:
                add(f"{identity_value}{separator}{time_value}", "identity+time", identity_label, time_label, separator)
                add(f"{time_value}{separator}{identity_value}", "time+identity", identity_label, time_label, separator)
    return materials[: max(1, int(max_materials))]


def key_variants(material: str) -> list[tuple[str, bytes]]:
    data = material.encode("utf-8", errors="ignore")
    if not data:
        return []
    variants: list[tuple[str, bytes]] = [("raw", data)]
    for name, digest in (
        ("md5", hashlib.md5(data).digest()),
        ("sha1", hashlib.sha1(data).digest()),
        ("sha256", hashlib.sha256(data).digest()),
        ("sha512", hashlib.sha512(data).digest()),
    ):
        variants.append((name, digest))
        variants.append((f"{name}hex", digest.hex().encode()))
    variants.append(("base64", base64.b64encode(data)))
    variants.append(("md5hex", hashlib.md5(data).hexdigest().encode()))
    variants.append(("sha1hex", hashlib.sha1(data).hexdigest().encode()))
    variants.append(("sha256hex", hashlib.sha256(data).hexdigest().encode()))
    variants.append(("sha512hex", hashlib.sha512(data).hexdigest().encode()))
    # Deduplicate identical byte keys while keeping the first label.
    seen: set[bytes] = set()
    output: list[tuple[str, bytes]] = []
    for label, value in variants:
        if value and value not in seen:
            seen.add(value)
            output.append((label, value))
    return output


def rc4(data: bytes, key: bytes) -> bytes:
    if not key:
        return data
    state = list(range(256))
    j = 0
    for i in range(256):
        j = (j + state[i] + key[i % len(key)]) & 0xFF
        state[i], state[j] = state[j], state[i]
    out = bytearray()
    i = j = 0
    for byte in data:
        i = (i + 1) & 0xFF
        j = (j + state[i]) & 0xFF
        state[i], state[j] = state[j], state[i]
        out.append(byte ^ state[(state[i] + state[j]) & 0xFF])
    return bytes(out)


def _aes_decrypt(key: bytes, mode_name: str, iv: bytes, data: bytes) -> bytes:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    if mode_name == "aes-ctr":
        mode = modes.CTR(iv)
    elif mode_name == "aes-cfb":
        mode = modes.CFB(iv)
    elif mode_name == "aes-ofb":
        mode = modes.OFB(iv)
    else:
        raise ValueError(f"unsupported AES mode: {mode_name}")
    decryptor = Cipher(algorithms.AES(key), mode).decryptor()
    return decryptor.update(data) + decryptor.finalize()


def _chacha_decrypt(key: bytes, nonce: bytes, data: bytes) -> bytes:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

    decryptor = Cipher(algorithms.ChaCha20(key, nonce), mode=None).decryptor()
    return decryptor.update(data) + decryptor.finalize()


def printable_ratio(data: bytes) -> float:
    if not data:
        return 0.0
    sample = data[:4096]
    return sum(32 <= byte < 127 or byte in (9, 10, 13) for byte in sample) / len(sample)


def _score_plaintext(plaintext: bytes, prefixes: list[str]) -> tuple[float, str]:
    text = plaintext.decode("utf-8", errors="ignore")
    for prefix in prefixes:
        if prefix in text:
            return 0.99, f"known_prefix:{prefix}"
    ratio = printable_ratio(plaintext)
    if ratio >= 0.97 and len(plaintext) >= 8:
        return min(0.9, 0.5 + ratio / 2), "printable"
    return 0.0, ""


def _decrypt_variants(
    ciphertext: bytes,
    key: bytes,
    cipher: str,
) -> list[tuple[str, bytes]]:
    output: list[tuple[str, bytes]] = []
    if cipher == "xor":
        output.append(("xor", bytes(byte ^ key[index % len(key)] for index, byte in enumerate(ciphertext))))
    elif cipher == "rc4":
        output.append(("rc4", rc4(ciphertext, key)))
    elif cipher in {"aes-ctr", "aes-cfb", "aes-ofb"}:
        for aes_key in _aes_keys(key):
            ivs = [("iv-zero", b"\x00" * 16)]
            if len(key) >= 16:
                ivs.append(("iv-key", key[:16]))
            ivs.append(("iv-sha256", hashlib.sha256(key).digest()[:16]))
            if len(ciphertext) > 16:
                ivs.append(("iv-prefix", ciphertext[:16]))
            for iv_label, iv in ivs:
                body = ciphertext[16:] if iv_label == "iv-prefix" else ciphertext
                try:
                    output.append((f"{cipher}:{iv_label}", _aes_decrypt(aes_key, cipher, iv, body)))
                except Exception:  # noqa: BLE001
                    continue
    elif cipher == "chacha20":
        for chacha_key in _aes_keys(key):
            if len(chacha_key) != 32:
                continue
            nonces = [("nonce-zero", b"\x00" * 16)]
            if len(ciphertext) > 16:
                nonces.append(("nonce-prefix", ciphertext[:16]))
            for nonce_label, nonce in nonces:
                body = ciphertext[16:] if nonce_label == "nonce-prefix" else ciphertext
                try:
                    output.append((f"chacha20:{nonce_label}", _chacha_decrypt(chacha_key, nonce, body)))
                except Exception:  # noqa: BLE001
                    continue
    return output


def _aes_keys(key: bytes) -> list[bytes]:
    if len(key) in (16, 24, 32):
        return [key]
    return [hashlib.sha256(key).digest()]


def decode_blob(data: bytes, encoding: str = "auto") -> tuple[bytes, str]:
    """Decode base64/hex text blobs; return the bytes and the chosen encoding."""
    if encoding and encoding != "auto":
        if encoding == "base64":
            return base64.b64decode(data, validate=False), "base64"
        if encoding == "hex":
            return bytes.fromhex(re.sub(rb"\s+", b"", data).decode("ascii")), "hex"
        return data, "raw"
    stripped = b"".join(data.split())
    if len(stripped) >= 8 and re.fullmatch(rb"[A-Za-z0-9+/=_-]+", stripped):
        try:
            padded = stripped + b"=" * ((4 - len(stripped) % 4) % 4)
            decoded = base64.b64decode(padded, validate=False)
            if len(decoded) >= 8:
                return decoded, "base64"
        except (binascii.Error, ValueError):
            pass
    if len(stripped) >= 16 and len(stripped) % 2 == 0 and re.fullmatch(rb"[0-9A-Fa-f]+", stripped):
        try:
            decoded = bytes.fromhex(stripped.decode("ascii"))
            if len(decoded) >= 8:
                return decoded, "hex"
        except ValueError:
            pass
    return data, "raw"


def run_search(
    ciphertext: bytes,
    materials: list[dict],
    *,
    known_prefixes: list[str] | None = None,
    ciphers: list[str] | None = None,
    max_candidates: int = MAX_MATERIALS,
) -> dict:
    prefixes = known_prefixes or KNOWN_PREFIXES
    selected_ciphers = [cipher for cipher in (ciphers or CIPHERS) if cipher in CIPHERS]
    tested = 0
    hits: list[dict] = []
    printable: list[dict] = []
    seen_hits: set[tuple] = set()
    tested_hash_modes: set[str] = set()
    tested_ciphers: set[str] = set()
    tested_separators: set[str] = set()
    truncated = len(materials) > max_candidates
    for item in materials[:max_candidates]:
        material = item.get("material", "")
        separator = str(item.get("separator", ""))
        if item.get("source") in {"identity+time", "time+identity"}:
            tested_separators.add(separator)
        for key_label, key in key_variants(material):
            tested_hash_modes.add(key_label)
            for cipher in selected_ciphers:
                tested_ciphers.add(cipher)
                for layout, plaintext in _decrypt_variants(ciphertext, key, cipher):
                    tested += 1
                    confidence, reason = _score_plaintext(plaintext, prefixes)
                    if not confidence:
                        continue
                    record = {
                        "plaintext": plaintext.decode("utf-8", errors="replace")[:4096],
                        "plaintext_hex": plaintext.hex()[:8192],
                        "material": material,
                        "material_source": item.get("source", ""),
                        "identity": item.get("identity", ""),
                        "event_time": item.get("event_time", ""),
                        "key_label": key_label,
                        "key_sha256": hashlib.sha256(key).hexdigest(),
                        "cipher": cipher,
                        "layout": layout,
                        "confidence": round(confidence, 3),
                        "reason": reason,
                    }
                    dedup = (record["plaintext"], record["cipher"], record["layout"])
                    if confidence >= 0.9:
                        if dedup not in seen_hits:
                            seen_hits.add(dedup)
                            hits.append(record)
                    elif len(printable) < 10:
                        printable.append(record)
    hits.sort(key=lambda item: (-item["confidence"], item["material"]))
    printable.sort(key=lambda item: (-item["confidence"], item["material"]))
    return {
        "hits": hits[:50],
        "printable": printable[:10],
        "tested_count": tested,
        "materials_tested": min(len(materials), max_candidates),
        "truncated": truncated,
        "tested_hash_modes": sorted(tested_hash_modes),
        "tested_ciphers": sorted(tested_ciphers),
        "tested_separators": sorted(tested_separators),
    }


def expected_gaps(
    *,
    tested_separators: Iterable[str],
    tested_hash_modes: Iterable[str],
    tested_ciphers: Iterable[str],
) -> dict:
    separators = set(tested_separators)
    hashes = set(tested_hash_modes)
    ciphers = set(tested_ciphers)
    return {
        "missing_separators": [item for item in SEPARATORS if item not in separators],
        "missing_hash_modes": [item for item in HASH_MODES if item not in hashes],
        "missing_ciphers": [item for item in CIPHERS if item not in ciphers],
    }


class SearchLedger:
    """Persist key-search coverage under <workspace>/evidence/key_search_ledger.json."""

    def __init__(self, workspace: str | Path) -> None:
        self.path = Path(workspace) / "evidence" / "key_search_ledger.json"

    def load(self) -> dict:
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
        except (OSError, json.JSONDecodeError):
            pass
        return {"runs": [], "tested": {}, "coverage": {}, "gaps": {}}

    def record(
        self,
        *,
        ciphertext_sha256: str,
        identity: str,
        event_time: str,
        known_prefixes: list[str],
        tested_separators: Iterable[str],
        tested_hash_modes: Iterable[str],
        tested_ciphers: Iterable[str],
        tested_count: int,
        hits: list[dict],
        truncated: bool,
        encoding: str,
        materials_preview: list[str],
    ) -> dict:
        data = self.load()
        tested = data.setdefault("tested", {})
        tested["separators"] = sorted(set(tested.get("separators", [])) | set(tested_separators))
        tested["hash_modes"] = sorted(set(tested.get("hash_modes", [])) | set(tested_hash_modes))
        tested["ciphers"] = sorted(set(tested.get("ciphers", [])) | set(tested_ciphers))
        tested["encodings"] = sorted(set(tested.get("encodings", [])) | {encoding})
        runs = data.setdefault("runs", [])
        runs.append({
            "at": datetime.now(timezone.utc).isoformat(),
            "ciphertext_sha256": ciphertext_sha256,
            "identity": identity,
            "event_time": event_time,
            "known_prefixes": known_prefixes,
            "tested_count": tested_count,
            "hit_count": len(hits),
            "truncated": truncated,
            "encoding": encoding,
            "materials_preview": materials_preview[:20],
        })
        data["runs"] = runs[-MAX_LEDGER_RUNS:]
        data["coverage"] = {
            "separators": len(tested["separators"]),
            "hash_modes": len(tested["hash_modes"]),
            "ciphers": len(tested["ciphers"]),
            "encodings": len(tested["encodings"]),
            "runs": len(data["runs"]),
        }
        data["gaps"] = expected_gaps(
            tested_separators=tested["separators"],
            tested_hash_modes=tested["hash_modes"],
            tested_ciphers=tested["ciphers"],
        )
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        return data


def ledger_report(workspace: str | Path) -> dict:
    ledger = SearchLedger(workspace)
    data = ledger.load()
    data["path"] = str(ledger.path)
    data["exists"] = ledger.path.is_file()
    return data
