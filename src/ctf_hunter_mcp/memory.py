"""Volatility 3 wrapper for memory-image triage."""

from __future__ import annotations

import logging
import re
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any

from .analyzer_sandbox import run_analyzer_command

LOG = logging.getLogger(__name__)
FLAG_RE = re.compile(r"[A-Za-z0-9_]{2,}\{[^}\r\n]{1,300}\}")

COMMON_PLUGINS = [
    "banners.Banners",
    "windows.info",
    "windows.pslist",
    "windows.cmdline",
    "windows.netscan",
    "windows.filescan",
    "windows.hashdump",
    "linux.pslist",
    "linux.bash",
]


def _run(command: list[str], timeout: float = 300.0) -> dict[str, Any]:
    result = run_analyzer_command(
        command,
        timeout=max(1.0, min(float(timeout), 1800.0)),
        text=True,
        writable_paths=[],
    )
    return {
        "returncode": result["returncode"],
        "stdout": result["stdout"] or "",
        "stderr": result["stderr"] or "",
        "elapsed": result["elapsed"],
        "timed_out": bool(result.get("timed_out")),
        "mode": result.get("mode", ""),
        "sandboxed": bool(result.get("sandboxed")),
    }


def run_plugin(image: Path, plugin: str, *, timeout: float = 300.0, extra_args: str = "") -> dict[str, Any]:
    volatility = shutil.which("volatility3") or shutil.which("vol.py") or shutil.which("vol")
    if not volatility:
        raise ValueError("Volatility 3 is not installed")
    command = [volatility, "-f", str(image), "-q", plugin]
    if extra_args:
        command.extend(extra_args.split())
    run = _run(command, timeout)
    output = run["stdout"] + "\n" + run["stderr"]
    lines = [line.rstrip() for line in output.splitlines() if line.strip()]
    flags = list(dict.fromkeys(FLAG_RE.findall(output)))
    return {
        "plugin": plugin,
        "returncode": run["returncode"],
        "lines": len(lines),
        "elapsed": run["elapsed"],
        "timed_out": run["timed_out"],
        "flags": flags[:20],
        "sample": lines[:1500],
        "stderr_tail": run["stderr"][-1500:],
    }


def memory_triage(image: Path, plugins: list[str], *, timeout: float = 300.0, extra_args: str = "") -> dict[str, Any]:
    results = [run_plugin(image, plugin, timeout=timeout, extra_args=extra_args) for plugin in plugins]
    flags = list(dict.fromkeys(flag for result in results for flag in result.get("flags", [])))
    return {
        "ok": any(result["returncode"] == 0 for result in results),
        "image": str(image),
        "plugins": plugins,
        "results": results,
        "flags": flags,
        "hint": "" if any(result["returncode"] == 0 for result in results) else "If symbols are missing, point Volatility at a symbol pack with -s or use the VolPilot specialist.",
    }
