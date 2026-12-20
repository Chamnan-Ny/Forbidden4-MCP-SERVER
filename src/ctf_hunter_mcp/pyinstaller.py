"""PyInstaller CArchive extraction.

PyInstaller appends a CArchive to the bootloader. The archive ends with a
24-byte cookie (magic, package length, TOC offset, TOC length, Python version).
PyInstaller 6 adds a 64-byte header before the archive data, so the tool tries
both base offsets and validates the TOC.

Extracted script/module entries are marshalled code. For a matching Python
version we add a pyc header and ask pycdc to decompile; otherwise the raw
marshalled data and strings are still returned.
"""

from __future__ import annotations

import importlib.util
import logging
import marshal
import re
import shutil
import struct
import subprocess
import zlib
from pathlib import Path
from typing import Any

LOG = logging.getLogger(__name__)
MAGIC = b"MEI\014\013\012\013\016"
FLAG_RE = re.compile(r"[A-Za-z0-9_]{2,}\{[\x20-\x7e]{1,300}\}")
INTERESTING_NAMES = re.compile(r"(app|main|flag|chall|secret|config|run|init|bot|server|client)", re.I)


def _parse_toc(data: bytes, base: int, toc: int, toc_len: int) -> list[dict[str, Any]]:
    chunk = data[base + toc:base + toc + toc_len]
    entries = []
    offset = 0
    while offset + 18 <= len(chunk):
        entry_len, file_offset, compressed, uncompressed, flag = struct.unpack(
            "!iiiiB", chunk[offset:offset + 17]
        )
        type_code = chr(chunk[offset + 17])
        if entry_len < 18 or offset + entry_len > len(chunk):
            break
        name = chunk[offset + 18:offset + entry_len].rstrip(b"\x00").decode("utf-8", errors="replace")
        if not name:
            break
        entries.append({
            "name": name,
            "type": type_code,
            "offset": file_offset,
            "compressed": compressed,
            "uncompressed": uncompressed,
            "flag": flag,
        })
        offset += entry_len
    return entries


def parse(path: Path) -> dict[str, Any]:
    data = path.read_bytes()
    magic_pos = data.rfind(MAGIC)
    if magic_pos < 0:
        raise ValueError("PyInstaller magic not found")
    length, toc, toc_len, pyver = struct.unpack("!4i", data[magic_pos + 8:magic_pos + 24])
    candidates = [magic_pos + 24 - length, magic_pos + 24 - length + 64]
    best = None
    for base in candidates:
        if base < 0 or base + toc + toc_len > len(data):
            continue
        entries = _parse_toc(data, base, toc, toc_len)
        if entries and all(0 <= item["offset"] <= len(data) for item in entries[:5]):
            if best is None or len(entries) > len(best[1]):
                best = (base, entries)
    if best is None:
        raise ValueError("could not locate a valid CArchive TOC")
    base, entries = best
    return {
        "data": data,
        "base": base,
        "pyver": pyver,
        "entries": entries,
        "package_length": length,
        "magic_pos": magic_pos,
    }


def _safe_name(name: str) -> str:
    parts = []
    for part in name.replace("\\", "/").split("/"):
        if part in {"", ".", ".."} or part.startswith("pyi-contents-directory"):
            continue
        parts.append(part)
    return "/".join(parts)


def _pyc_header() -> bytes:
    return importlib.util.MAGIC_NUMBER + b"\x00" * 12


def extract(path: Path, output_dir: Path, *, decompile: bool = True, max_decompile: int = 40) -> dict[str, Any]:
    parsed = parse(path)
    data = parsed["data"]
    base = parsed["base"]
    pyver = parsed["pyver"]
    output_dir.mkdir(parents=True, exist_ok=True)
    extracted: list[dict[str, Any]] = []
    decompiled: list[dict[str, str]] = []
    pyz_modules: list[str] = []
    flags: list[str] = []
    pycdc = shutil.which("pycdc")

    for entry in parsed["entries"]:
        name = entry["name"]
        type_code = entry["type"]
        if type_code == "o":
            continue
        start = base + entry["offset"]
        raw = data[start:start + entry["compressed"]]
        if entry["flag"]:
            try:
                raw = zlib.decompress(raw)
            except zlib.error as exc:
                extracted.append({"name": name, "error": f"zlib: {exc}"})
                continue
        safe = _safe_name(name) or f"entry_{len(extracted)}"
        target = output_dir / "entries" / safe
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
        item = {
            "name": name,
            "type": type_code,
            "bytes": len(raw),
            "path": str(target),
        }
        extracted.append(item)

        if type_code in {"s", "m"}:
            try:
                code = marshal.loads(raw)
                pyc = target.with_suffix(target.suffix + ".pyc")
                pyc.write_bytes(_pyc_header() + marshal.dumps(code))
                item["pyc"] = str(pyc)
                if decompile and pycdc and len(decompiled) < max_decompile:
                    proc = subprocess.run(
                        [pycdc, str(pyc)], capture_output=True, text=True, timeout=60, check=False
                    )
                    if proc.stdout.strip() and "Unsupported" not in proc.stdout:
                        source = target.with_suffix(".py")
                        source.write_text(proc.stdout, encoding="utf-8")
                        decompiled.append({"entry": name, "source": str(source), "snippet": proc.stdout[:3000]})
                        flags.extend(FLAG_RE.findall(proc.stdout))
            except (ValueError, EOFError, TypeError):
                pass

        if type_code in {"z", "x"} and raw[:2] == b"PK":
            try:
                import io
                import zipfile

                with zipfile.ZipFile(io.BytesIO(raw)) as archive:
                    for member in archive.namelist()[:500]:
                        if not member.endswith(".pyc"):
                            continue
                        payload = archive.read(member)
                        pyz_modules.append(member)
                        module_path = output_dir / "pyz" / _safe_name(member)
                        module_path.parent.mkdir(parents=True, exist_ok=True)
                        module_path.write_bytes(_pyc_header() + payload[16:] if payload[:2] == b"\xe3\x00" else payload)
                        if decompile and pycdc and len(decompiled) < max_decompile and INTERESTING_NAMES.search(member):
                            proc = subprocess.run(
                                [pycdc, str(module_path)], capture_output=True, text=True, timeout=60, check=False
                            )
                            if proc.stdout.strip() and "Unsupported" not in proc.stdout:
                                source = module_path.with_suffix(".py")
                                source.write_text(proc.stdout, encoding="utf-8")
                                decompiled.append({"entry": member, "source": str(source), "snippet": proc.stdout[:3000]})
                                flags.extend(FLAG_RE.findall(proc.stdout))
            except zipfile.BadZipFile:
                pass

    source_blob = "\n".join(item.get("snippet", "") for item in decompiled)
    binary_blob = ""
    for item in extracted:
        try:
            raw = Path(item["path"]).read_bytes()
        except OSError:
            continue
        # Only printable runs; decoding a compressed/binary entry as UTF-8
        # produces false flag-shaped garbage.
        printable = b" ".join(re.findall(rb"[\x20-\x7e]{4,}", raw))
        binary_blob += "\n" + printable.decode("ascii", errors="replace")
    source_flags = list(dict.fromkeys(FLAG_RE.findall(source_blob)))
    binary_flags = list(dict.fromkeys(FLAG_RE.findall(binary_blob)))
    return {
        "ok": True,
        "file": str(path),
        "pyver": pyver,
        "archive_base": base,
        "entries": extracted,
        "entry_count": len(extracted),
        "decompiled": decompiled,
        "pyz_modules": pyz_modules[:200],
        "flags": (source_flags or binary_flags)[:30],
        "source_flags": source_flags[:30],
        "binary_flags": binary_flags[:20],
        "output_dir": str(output_dir),
        "hint": "" if decompiled else "pycdc may not support this Python version; read the extracted .pyc constants or use a matching interpreter.",
    }
