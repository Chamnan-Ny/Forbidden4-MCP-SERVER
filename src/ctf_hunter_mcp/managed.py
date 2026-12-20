"""Managed-code and WASM decompilation helpers.

Native binaries go through ``decompile_headless`` (Ghidra). This module covers
the other common reverse-engineering formats: Android APK/DEX, Java class/JAR,
.NET assemblies, Python bytecode, and WebAssembly.
"""

from __future__ import annotations

import logging
import re
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any

LOG = logging.getLogger(__name__)

FLAG_RE = re.compile(r"[A-Za-z0-9_]{2,}\{[^}\r\n]{1,300}\}")


def _run(command: list[str], timeout: float = 180.0) -> dict[str, Any]:
    started = time.time()
    try:
        proc = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=max(1.0, min(float(timeout), 900.0)),
            check=False,
        )
        return {
            "returncode": proc.returncode,
            "stdout": proc.stdout or "",
            "stderr": proc.stderr or "",
            "elapsed": round(time.time() - started, 2),
            "timed_out": False,
        }
    except subprocess.TimeoutExpired as exc:
        return {
            "returncode": -1,
            "stdout": (exc.stdout or "") if isinstance(exc.stdout, str) else "",
            "stderr": (exc.stderr or "") if isinstance(exc.stderr, str) else "",
            "elapsed": round(time.time() - started, 2),
            "timed_out": True,
        }


def kind_of(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix in {".apk", ".xapk", ".apkm", ".aab"}:
        return "android"
    if suffix in {".jar", ".class", ".dex", ".smali"}:
        return "java"
    if suffix in {".dll", ".exe"}:
        text = _run(["strings", "-a", str(path)], 30)["stdout"]
        if any(marker in text for marker in ("BSJB", "mscoree.dll", "System.Runtime", "Mono.Runtime")):
            return "dotnet"
        return "native"
    if suffix in {".pyc", ".pyo"}:
        return "python"
    if suffix == ".wasm":
        return "wasm"
    return "unknown"


def decompile_java(path: Path, output_dir: Path, timeout: float) -> dict[str, Any]:
    jadx = shutil.which("jadx")
    if path.suffix.lower() == ".class" and shutil.which("javap"):
        run = _run(["javap", "-p", "-c", str(path)], timeout)
        target = output_dir / f"{path.stem}.javap.txt"
        target.write_text(run["stdout"] + "\n" + run["stderr"], encoding="utf-8")
        return {"tool": "javap", "output_files": [str(target)], "run": run}
    if not jadx:
        raise ValueError("jadx is not installed")
    run = _run([jadx, "-d", str(output_dir), "--no-res", "--no-imports", str(path)], timeout)
    return {"tool": "jadx", "output_dir": str(output_dir), "run": run}


def decompile_dotnet(path: Path, output_dir: Path, timeout: float) -> dict[str, Any]:
    ilspy = shutil.which("ilspycmd")
    if not ilspy:
        raise ValueError("ilspycmd is not installed")
    run = _run([ilspy, "-o", str(output_dir), str(path)], timeout)
    return {"tool": "ilspycmd", "output_dir": str(output_dir), "run": run}


def decompile_python(path: Path, output_dir: Path, timeout: float) -> dict[str, Any]:
    pycdc = shutil.which("pycdc")
    outputs: list[str] = []
    run = None
    if pycdc:
        run = _run([pycdc, str(path)], timeout)
        if run["stdout"].strip() and "Unsupported Python version" not in run["stdout"]:
            target = output_dir / f"{path.stem}.py"
            target.write_text(run["stdout"], encoding="utf-8")
            outputs.append(str(target))
    note = ""
    if not outputs:
        uncompyle = shutil.which("uncompyle6")
        if uncompyle:
            run = _run([uncompyle, "-o", str(output_dir), str(path)], timeout)
            outputs.extend(str(item) for item in output_dir.glob("*.py"))
            if not outputs:
                note = "uncompyle6 supports Python <= 3.8; compile/provide a matching .pyc if possible."
        else:
            note = "No working .pyc decompiler for this Python version."
    if not outputs and run and "Unsupported" in (run.get("stderr", "") + run.get("stdout", "")):
        note = "pycdc reports an unsupported Python bytecode version; try a compatible interpreter or disassemble with `python -m dis`."
    return {
        "tool": "pycdc" if pycdc else "uncompyle6",
        "output_files": outputs,
        "run": run or {},
        "note": note,
    }


def decompile_wasm(path: Path, output_dir: Path, timeout: float) -> dict[str, Any]:
    wasm2wat = shutil.which("wasm2wat")
    objdump = shutil.which("wasm-objdump")
    wat_path = output_dir / f"{path.stem}.wat"
    if wasm2wat:
        run = _run([wasm2wat, str(path), "-o", str(wat_path)], timeout)
    else:
        run = {"returncode": -1, "stdout": "", "stderr": "wasm2wat not installed"}
    metadata = _run([objdump, "-x", str(path)], timeout) if objdump else {"stdout": "", "stderr": ""}
    text = ""
    if wat_path.is_file():
        text = wat_path.read_text(encoding="utf-8", errors="replace")
    return {
        "tool": "wasm2wat",
        "wat_path": str(wat_path) if wat_path.is_file() else "",
        "objdump": metadata["stdout"][:20000],
        "run": run,
        "text": text,
    }


def summarize_text_files(files: list[Path], limit_files: int = 3, limit_chars: int = 4000) -> list[dict[str, str]]:
    snippets = []
    for item in files[:limit_files]:
        try:
            text = item.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        snippets.append({"file": str(item), "snippet": text[:limit_chars]})
    return snippets


def find_candidates(text: str) -> list[str]:
    return list(dict.fromkeys(FLAG_RE.findall(text or "")))[:20]
