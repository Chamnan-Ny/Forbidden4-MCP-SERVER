"""Flag provenance and decoy detection.

A flag-shaped string is not automatically a real flag.  This module inspects
where a candidate occurs in a local binary and whether that occurrence is
reachable from the normal validation/success path, or only from a debug,
environment-variable, anti-debug, or startup path.

The checks are intentionally conservative: they add evidence and can reject a
clear decoy, but a binary candidate can still be a legitimate offline flag.
"""

from __future__ import annotations

import functools
import hashlib
import json
import logging
import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .db import Database

LOG = logging.getLogger(__name__)

_DEBUG_TOKENS = (
    "getenv", "ptrace", "isdebuggerpresent", "checkremoteDebuggerPresent",
    "debug", "blessing", "decoy", "anti", "trace", "verbose",
)
_INPUT_TOKENS = ("fgets", "scanf", "read", "recv", "getchar", "fread")
_SUCCESS_TOKENS = (
    "memcmp", "strcmp", "strncmp", "success", "correct", "accepted",
    "congrat", "well done", "you win", "吉", "平安",
)


@dataclass
class Section:
    name: str
    type: str
    addr: int
    offset: int
    size: int


@dataclass
class Xref:
    from_addr: int
    function_offset: int | None
    function_name: str
    disassembly: str


def _run(cmd: list[str], timeout: int = 30) -> tuple[int, str, str]:
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            timeout=timeout,
            check=False,
            text=True,
            errors="replace",
        )
        return proc.returncode, proc.stdout or "", proc.stderr or ""
    except (OSError, subprocess.SubprocessError) as exc:
        return -1, "", str(exc)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _readelf_sections(path: Path) -> list[Section]:
    rc, out, _ = _run(["readelf", "-S", "-W", str(path)])
    if rc != 0:
        return []
    sections: list[Section] = []
    pattern = re.compile(
        r"^\s*\[\s*\d+\]\s+(\S+)\s+(\S+)\s+([0-9A-Fa-f]+)\s+([0-9A-Fa-f]+)\s+([0-9A-Fa-f]+)"
    )
    for line in out.splitlines():
        match = pattern.match(line)
        if not match:
            continue
        name, kind, addr, offset, size = match.groups()
        try:
            sections.append(
                Section(
                    name=name,
                    type=kind,
                    addr=int(addr, 16),
                    offset=int(offset, 16),
                    size=int(size, 16),
                )
            )
        except ValueError:
            continue
    return sections


def _map_offset(sections: list[Section], offset: int) -> int | None:
    for section in sections:
        if section.type.upper() == "NOBITS":
            continue
        if section.offset <= offset < section.offset + section.size:
            return section.addr + (offset - section.offset)
    return None


def _rizin_xrefs(path: Path, vaddr: int) -> list[int]:
    rizin = shutil.which("rizin") or shutil.which("radare2")
    if not rizin:
        return []
    rc, out, _ = _run(
        [rizin, "-e", "scr.color=0", "-A", "-q", "-c", f"axtj @ {vaddr}", str(path)],
        timeout=60,
    )
    if rc != 0 or not out.strip():
        return []
    try:
        data = json.loads(out.strip().splitlines()[-1])
    except (json.JSONDecodeError, IndexError):
        return []
    refs: list[int] = []
    for item in data if isinstance(data, list) else []:
        try:
            refs.append(int(item.get("from")))
        except (TypeError, ValueError):
            continue
    return refs


def _rizin_function(path: Path, addr: int) -> tuple[int | None, str, str]:
    rizin = shutil.which("rizin") or shutil.which("radare2")
    if not rizin:
        return None, "", ""
    rc, out, _ = _run(
        [
            rizin,
            "-e",
            "scr.color=0",
            "-A",
            "-q",
            "-c",
            f"afij @ {addr}; pdf @ {addr}",
            str(path),
        ],
        timeout=60,
    )
    if rc != 0 or not out.strip():
        return None, "", ""
    lines = out.splitlines()
    info: dict[str, Any] = {}
    disasm_lines: list[str] = []
    for index, line in enumerate(lines):
        stripped = line.strip()
        if (stripped.startswith("{") or stripped.startswith("[")) and not info:
            try:
                loaded = json.loads(stripped)
                if isinstance(loaded, list):
                    info = loaded[0] if loaded and isinstance(loaded[0], dict) else {}
                else:
                    info = loaded if isinstance(loaded, dict) else {}
            except json.JSONDecodeError:
                info = {}
            disasm_lines = lines[index + 1 :]
            break
        disasm_lines.append(line)
    if not info:
        disasm_lines = lines
    try:
        offset = int(info.get("offset")) if info.get("offset") is not None else None
    except (TypeError, ValueError):
        offset = None
    name = str(info.get("name") or "")
    return offset, name, "\n".join(disasm_lines)


def _objdump_disassembly(path: Path) -> str:
    rc, out, _ = _run(["objdump", "-d", "-Mintel", str(path)], timeout=60)
    return out if rc == 0 else ""


def _objdump_xrefs(path: Path, vaddr: int, disassembly: str) -> list[int]:
    """Best-effort fallback when rizin is unavailable."""
    refs: list[int] = []
    needle = f"{vaddr:x}"
    current = 0
    for line in disassembly.splitlines():
        match = re.match(r"^\s*([0-9a-fA-F]+):", line)
        if match:
            try:
                current = int(match.group(1), 16)
            except ValueError:
                pass
            continue
        if needle in line.lower() and "#" in line:
            refs.append(current)
    return refs


def _call_address(disassembly: str, names: tuple[str, ...]) -> int | None:
    best: int | None = None
    for line in disassembly.splitlines():
        lowered = line.lower()
        if not any(name in lowered for name in names):
            continue
        match = re.search(r"0x([0-9a-fA-F]+)", line)
        if match:
            try:
                addr = int(match.group(1), 16)
            except ValueError:
                continue
            if best is None or addr < best:
                best = addr
    return best


def _near(disassembly: str, xref: int, token: str, window: int = 0x400) -> bool:
    current = None
    for line in disassembly.splitlines():
        match = re.search(r"0x([0-9a-fA-F]+)", line)
        if match:
            try:
                current = int(match.group(1), 16)
            except ValueError:
                current = None
        if current is not None and abs(current - xref) <= window and token in line.lower():
            return True
    return token in disassembly.lower()


@functools.lru_cache(maxsize=256)
def _evaluate_path_cached(
    path_str: str, digest: str, value: str, target: str
) -> dict[str, Any]:
    path = Path(path_str)
    try:
        data = path.read_bytes()
    except OSError as exc:
        return {"level": "unknown", "score": 0.0, "reasons": [f"read failed: {exc}"], "offsets": []}

    needle = value.encode()
    raw_offsets: list[int] = []
    start = 0
    while len(raw_offsets) < 20:
        index = data.find(needle, start)
        if index < 0:
            break
        raw_offsets.append(index)
        start = index + 1
    if not raw_offsets:
        return {
            "level": "not_in_binary",
            "score": 0.0,
            "reasons": ["candidate is not present in this binary"],
            "offsets": [],
            "digest": digest,
        }

    sections = _readelf_sections(path)
    disassembly = ""
    rizin = shutil.which("rizin") or shutil.which("radare2")
    if not rizin:
        disassembly = _objdump_disassembly(path)

    occurrences: list[dict[str, Any]] = []
    for offset in raw_offsets:
        vaddr = _map_offset(sections, offset)
        occurrences.append({"file_offset": offset, "vaddr": vaddr})

    xrefs: list[Xref] = []
    seen: set[int] = set()
    for occurrence in occurrences:
        vaddr = occurrence.get("vaddr")
        if vaddr is None:
            continue
        refs = _rizin_xrefs(path, vaddr) if rizin else _objdump_xrefs(path, vaddr, disassembly)
        for ref in refs:
            if ref in seen:
                continue
            seen.add(ref)
            if rizin:
                func_offset, func_name, func_disasm = _rizin_function(path, ref)
            else:
                func_offset, func_name, func_disasm = None, "", disassembly
            xrefs.append(Xref(ref, func_offset, func_name, func_disasm))

    signals: dict[str, Any] = {
        "env_gated": False,
        "debugger_gated": False,
        "startup_print": False,
        "success_path": False,
        "remote_target": bool(target),
        "xref_count": len(xrefs),
    }
    reasons: list[str] = []

    for xref in xrefs:
        text = xref.disassembly.lower()
        close_debug = any(_near(xref.disassembly, xref.from_addr, token) for token in ("getenv", "ptrace"))
        if close_debug:
            if "getenv" in text:
                signals["env_gated"] = True
                reasons.append("flag is referenced near a getenv()/environment-variable branch")
            if "ptrace" in text or "isdebuggerpresent" in text:
                signals["debugger_gated"] = True
                reasons.append("flag is referenced near an anti-debug/ptrace branch")
            if any(token in text for token in ("debug", "blessing", "decoy")):
                reasons.append("flag is in a debug/blessing/decoy code path")
        if any(token in text for token in _SUCCESS_TOKENS):
            signals["success_path"] = True
            reasons.append("same function contains a success/comparison marker")
        input_addr = _call_address(xref.disassembly, _INPUT_TOKENS)
        if input_addr is not None and xref.from_addr < input_addr:
            signals["startup_print"] = True
            reasons.append("flag is printed before the function reads user input")

    if not xrefs:
        reasons.append("no code cross-reference was found for the string")

    score = 0.55
    if signals["success_path"]:
        score += 0.25
    if signals["env_gated"]:
        score -= 0.45
    if signals["debugger_gated"]:
        score -= 0.35
    if signals["startup_print"]:
        score -= 0.25
    if signals["remote_target"] and not signals["success_path"]:
        score -= 0.15
    if xrefs and not signals["env_gated"] and not signals["debugger_gated"]:
        score += 0.10
    score = max(0.0, min(1.0, score))

    if score <= 0.25 or signals["env_gated"] or signals["debugger_gated"]:
        level = "decoy"
    elif score <= 0.5:
        level = "weak"
    elif score <= 0.75:
        level = "binary_candidate"
    else:
        level = "strong_binary_candidate"

    return {
        "level": level,
        "score": round(score, 3),
        "reasons": list(dict.fromkeys(reasons)) or ["candidate exists in the binary but provenance is inconclusive"],
        "signals": signals,
        "occurrences": occurrences,
        "xrefs": [
            {
                "from": hex(item.from_addr),
                "function": item.function_name or (hex(item.function_offset) if item.function_offset is not None else ""),
            }
            for item in xrefs[:20]
        ],
        "digest": digest,
    }


def evaluate_attachment(
    path: Path, value: str, *, target: str = ""
) -> dict[str, Any]:
    try:
        digest = _sha256(path)
    except OSError as exc:
        return {"level": "unknown", "score": 0.0, "reasons": [f"hash failed: {exc}"], "offsets": []}
    return _evaluate_path_cached(str(path.resolve()), digest, value, target)


def evaluate_attachments(
    db: Database, challenge: dict, value: str
) -> dict[str, Any]:
    """Evaluate all binary attachments and return the most useful verdict."""
    workspace = Path(challenge.get("workspace", ""))
    results: list[dict[str, Any]] = []
    for attachment in db.list_attachments(challenge["id"])[:20]:
        kind = str(attachment.get("kind") or "").lower()
        name = str(attachment.get("name") or "")
        if kind not in ("elf", "pe", "binary", "mach-o") and not name.lower().endswith(
            (".elf", ".so", ".bin", ".exe", ".dll", ".dylib")
        ):
            continue
        path = Path(attachment["stored_path"])
        if not path.is_absolute():
            path = workspace / path
        if not path.is_file():
            continue
        result = evaluate_attachment(path, value, target=str(challenge.get("target") or ""))
        result["attachment"] = name
        results.append(result)
    if not results:
        return {"level": "not_analyzed", "score": 0.0, "reasons": ["no binary attachments"], "signals": {}}
    order = {
        "decoy": 0,
        "weak": 1,
        "binary_candidate": 2,
        "strong_binary_candidate": 3,
        "not_in_binary": 4,
        "unknown": 5,
        "not_analyzed": 6,
    }
    # A decoy in any binary is the most important warning; otherwise the best
    # positive verdict wins.
    decoys = [item for item in results if item.get("level") == "decoy"]
    if decoys:
        best = max(decoys, key=lambda item: item.get("score", 0))
    else:
        best = max(results, key=lambda item: (item.get("score", 0), -order.get(item.get("level"), 9)))
    best = dict(best)
    best["attachments"] = results
    return best


def format_provenance(result: dict[str, Any]) -> str:
    level = result.get("level", "unknown")
    score = result.get("score", 0)
    reasons = "; ".join(result.get("reasons") or [])
    return f"{level} (score={score}): {reasons}"
