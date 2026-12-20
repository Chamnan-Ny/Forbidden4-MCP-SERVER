"""MCP tools for managed-code decompilation, WASM, and packed binaries."""

from __future__ import annotations

import logging
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

from . import managed
from .app import mcp
from .runtime import get_runtime
from .workspace import resolve_attachment, validate_import_path

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _challenge(challenge_id: str) -> dict[str, Any]:
    if not challenge_id:
        return {}
    record = get_runtime().db.get_challenge(challenge_id)
    if not record:
        raise ValueError(f"challenge not found: {challenge_id}")
    return record


def _resolve(challenge_id: str, relative_path: str, file_path: str) -> Path:
    if relative_path:
        challenge = _challenge(challenge_id)
        if not challenge:
            raise ValueError("relative_path requires a challenge_id")
        return resolve_attachment(challenge, relative_path)
    if not file_path:
        raise ValueError("provide relative_path or file_path")
    candidate = Path(file_path).expanduser()
    if not candidate.is_absolute():
        challenge = _challenge(challenge_id)
        if challenge:
            return resolve_attachment(challenge, file_path)
        candidate = Path.cwd() / candidate
    return validate_import_path(candidate, get_runtime().settings)


def _output_dir(challenge_id: str, path: Path, output_dir: str, label: str) -> Path:
    if output_dir:
        out = Path(output_dir).expanduser()
    else:
        challenge = _challenge(challenge_id)
        if challenge:
            out = Path(challenge["workspace"]) / "extracted" / f"{label}_{path.stem}"
        else:
            out = path.parent / f"{label}_{path.stem}"
    out.mkdir(parents=True, exist_ok=True)
    return out


def _record(challenge_id: str, kind: str, value: str, metadata: dict[str, Any]) -> None:
    if not challenge_id or not value:
        return
    try:
        get_runtime().db.add_finding(
            challenge_id,
            kind=kind,
            value=value[:1000],
            source="reverse_extra",
            confidence=0.7,
            metadata=metadata,
        )
    except Exception:
        LOG.debug("could not record reverse finding", exc_info=True)


@mcp.tool()
def decompile_managed(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    output_dir: str = "",
    timeout: float = 240.0,
) -> dict[str, Any]:
    """Decompile Android/Java, .NET, Python bytecode, or WebAssembly.

    Routes by format: jadx for APK/DEX/JAR, javap for .class, ilspycmd for
    .NET assemblies, pycdc/uncompyle6 for .pyc, and wasm2wat for .wasm. Native
    binaries are redirected to ``decompile_headless``.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        kind = managed.kind_of(path)
        if kind == "native":
            return {
                "ok": False,
                "kind": kind,
                "file": str(path),
                "hint": "Native PE/ELF: use decompile_headless (Ghidra) or pwn_decompile.",
            }
        if kind == "unknown":
            return {
                "ok": False,
                "kind": kind,
                "file": str(path),
                "hint": "Unknown format; run `file` and `strings` first.",
            }
        out = _output_dir(challenge_id, path, output_dir, "managed")
        if kind == "android" or kind == "java":
            result = managed.decompile_java(path, out, timeout)
        elif kind == "dotnet":
            result = managed.decompile_dotnet(path, out, timeout)
        elif kind == "python":
            result = managed.decompile_python(path, out, timeout)
        else:
            result = managed.decompile_wasm(path, out, timeout)
        files: list[Path] = []
        if result.get("output_files"):
            files = [Path(item) for item in result["output_files"]]
        elif result.get("output_dir"):
            root = Path(result["output_dir"])
            files = sorted(
                [item for item in root.rglob("*") if item.suffix.lower() in {".java", ".cs", ".py", ".wat", ".txt"}]
            )
        snippets = managed.summarize_text_files(files, limit_files=4, limit_chars=4000)
        joined = "\n".join(item["snippet"] for item in snippets) + "\n" + result.get("run", {}).get("stdout", "")
        candidates = managed.find_candidates(joined)
        run = result.get("run", {})
        if challenge_id and (candidates or files):
            _record(challenge_id, "decompile_managed", f"{kind}: {len(files)} files", {
                "file": str(path),
                "kind": kind,
                "output_dir": str(out),
                "candidates": candidates[:10],
            })
        ok = bool(files) if kind == "python" else (run.get("returncode", 0) == 0 if run else True)
        return {
            "ok": ok,
            "kind": kind,
            "file": str(path),
            "tool": result.get("tool"),
            "output_dir": str(out),
            "output_files": [str(item) for item in files[:200]],
            "snippets": snippets,
            "candidates": candidates,
            "returncode": run.get("returncode"),
            "stderr_tail": (run.get("stderr") or "")[-1500:],
            "notes": [result.get("note")] if result.get("note") else [],
            "elapsed": run.get("elapsed"),
        }
    except Exception as exc:
        LOG.exception("decompile_managed failed")
        return _error("decompile_managed_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def wasm_triage(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    output_dir: str = "",
    timeout: float = 120.0,
) -> dict[str, Any]:
    """Convert a WebAssembly module to WAT and summarize imports, exports, and strings."""
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        out = _output_dir(challenge_id, path, output_dir, "wasm")
        result = managed.decompile_wasm(path, out, timeout)
        strings = managed._run(["strings", "-a", "-n", "4", str(path)], 60)["stdout"]
        wat_text = result.get("text", "")
        imports = [line.strip() for line in result.get("objdump", "").splitlines() if "->" in line][:100]
        candidates = managed.find_candidates(wat_text + "\n" + strings)
        if challenge_id and candidates:
            _record(challenge_id, "wasm_candidates", candidates[0], {"file": str(path), "count": len(candidates)})
        return {
            "ok": bool(result.get("wat_path")),
            "file": str(path),
            "wat_path": result.get("wat_path"),
            "imports_exports": imports,
            "objdump_head": result.get("objdump", "")[:6000],
            "strings_sample": strings[:4000],
            "candidates": candidates,
            "stderr_tail": (result.get("run", {}).get("stderr") or "")[-1000:],
        }
    except Exception as exc:
        LOG.exception("wasm_triage failed")
        return _error("wasm_triage_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def unpack_binary(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    output_dir: str = "",
) -> dict[str, Any]:
    """Detect and unpack UPX-packed binaries without modifying the original.

    Also reports PyInstaller markers; PyInstaller extraction needs the
    ``pyinstxtractor`` script, which is not bundled here.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        out = _output_dir(challenge_id, path, output_dir, "unpacked")
        copy = out / path.name
        shutil.copy2(path, copy)
        result: dict[str, Any] = {
            "ok": True,
            "file": str(path),
            "copy": str(copy),
            "unpacked_path": "",
            "method": "",
            "notes": [],
        }
        upx = shutil.which("upx")
        if upx:
            test = managed._run([upx, "-t", str(copy)], 60)
            packed = "packed" in (test["stderr"] + test["stdout"]).lower() or test["returncode"] == 0
            if packed and "not packed" not in (test["stderr"] + test["stdout"]).lower():
                target = out / f"{path.stem}_unpacked{path.suffix}"
                unpack = managed._run([upx, "-d", "-o", str(target), str(copy)], 120)
                if unpack["returncode"] == 0 or target.is_file():
                    result.update({
                        "unpacked_path": str(target),
                        "method": "upx",
                        "ok": True,
                        "notes": ["UPX unpacked; run checksec/triage on the result."],
                    })
                else:
                    result["notes"].append(f"UPX unpack failed: {unpack['stderr'][-500:]}")
            else:
                result["notes"].append("not UPX-packed")
        strings = managed._run(["strings", "-a", str(path)], 60)["stdout"]
        if "pyinstaller" in strings.lower() or "MEI" in strings[:200]:
            result["notes"].append("PyInstaller marker found; extract the CArchive with pyinstxtractor before decompiling .pyc files.")
            result["method"] = result["method"] or "pyinstaller"
        if challenge_id:
            _record(challenge_id, "unpack_binary", result.get("unpacked_path") or "not packed", {"method": result.get("method")})
        return result
    except Exception as exc:
        LOG.exception("unpack_binary failed")
        return _error("unpack_binary_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def binary_buildinfo(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
) -> dict[str, Any]:
    """Identify compiler, Go module metadata, build ID, and packer markers.

    Helps choose Ghidra vs Go/Rust symbol recovery and explains a stripped
    binary. Reads only; does not execute the target.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        file_info = managed._run(["file", str(path)], 30)["stdout"].strip()
        strings = managed._run(["strings", "-a", str(path)], 60)["stdout"]
        result: dict[str, Any] = {
            "ok": True,
            "file": str(path),
            "file_type": file_info,
            "go_version": "",
            "go_modules": [],
            "build_id": "",
            "compiler_markers": [],
            "packer_markers": [],
        }
        go = shutil.which("go")
        if go:
            go_info = managed._run([go, "version", "-m", str(path)], 30)
            text = (go_info["stdout"] or "") + (go_info["stderr"] or "")
            if "go1" in text or "\tpath\t" in text or "build\t" in text:
                result["go_version"] = next((line.strip() for line in text.splitlines() if line.startswith("go")), "")
                result["go_modules"] = [
                    line.strip() for line in text.splitlines()
                    if line.startswith("\t") and ("\t" in line)
                ][:200]
        readelf = shutil.which("readelf")
        if readelf:
            notes = managed._run([readelf, "-n", str(path)], 30)["stdout"]
            match = re.search(r"Build ID:\s*([0-9a-fA-F]+)", notes)
            if match:
                result["build_id"] = match.group(1)
        markers = []
        for marker in ("Go build ID", "rustc", "GCC:", "clang version", "Microsoft Visual C++", "Swift version"):
            if marker in strings:
                markers.append(marker)
        result["compiler_markers"] = markers
        result["packer_markers"] = [
            marker for marker in ("UPX!", "PyInstaller", "MEI", "MPRESS", "Themida", "VMProtect")
            if marker in strings
        ]
        if challenge_id:
            _record(challenge_id, "binary_buildinfo", result["file_type"], {
                "go": result["go_version"],
                "compiler": markers,
                "packer": result["packer_markers"],
            })
        return result
    except Exception as exc:
        LOG.exception("binary_buildinfo failed")
        return _error("binary_buildinfo_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pyinstaller_extract(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    output_dir: str = "",
    decompile: bool = True,
    max_decompile: int = 40,
) -> dict[str, Any]:
    """Extract a PyInstaller one-file executable's CArchive and decompile scripts.

    Parses the TOC, decompresses entries, reconstructs .pyc headers, and runs
    pycdc on the main scripts and PYZ modules. Returns extracted paths, source
    snippets, and flag candidates.
    """
    try:
        from . import pyinstaller

        path = _resolve(challenge_id, relative_path, file_path)
        out = _output_dir(challenge_id, path, output_dir, "pyinstaller")
        result = pyinstaller.extract(
            path,
            out,
            decompile=decompile,
            max_decompile=max_decompile,
        )
        if challenge_id and result.get("flags"):
            _record(challenge_id, "pyinstaller_flag", result["flags"][0], {"file": str(path)})
        return result
    except Exception as exc:
        LOG.exception("pyinstaller_extract failed")
        return _error("pyinstaller_extract_failed", f"{type(exc).__name__}: {exc}")
