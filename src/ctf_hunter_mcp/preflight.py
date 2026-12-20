"""Pre-competition readiness checks.

One call answers: are the external tools, Python modules, wordlists, Khmer OCR
model, and optional solver image actually present on this host? Missing items
are reported with the tool that needs them.
"""

from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

from .runtime import get_runtime

BINARIES: dict[str, list[str]] = {
    "web": ["ffuf", "sqlmap", "feroxbuster", "gobuster", "nikto", "nuclei"],
    "crypto": ["sage", "openssl"],
    "forensics": [
        "tshark", "binwalk", "foremost", "photorec", "mmls", "fls", "icat",
        "regripper", "volatility3", "exiftool", "steghide", "stegseek", "zsteg",
        "zbarimg", "evtx_dump", "7z", "cryptsetup", "dislocker",
        "bdeinfo", "fvdemount", "luksdeinfo",
    ],
    "reverse": [
        "jadx", "javap", "ilspycmd", "pycdc", "uncompyle6", "wasm2wat",
        "wasm-objdump", "upx", "rizin", "radare2", "gdb", "objdump", "readelf",
        "adb", "frida",
    ],
    "pwn": ["checksec", "patchelf", "ROPgadget", "ropper", "one_gadget"],
    "cracking": [
        "john", "hashcat", "zip2john", "7z2john", "pdf2john", "office2john",
        "keepass2john", "ssh2john", "rar2john", "bitlocker2john",
    ],
    "media": ["tesseract", "ffmpeg", "php"],
    "misc": ["docker", "git", "curl", "nmap"],
}

MODULES: dict[str, list[str]] = {
    "crypto": ["Crypto", "cryptography", "sympy", "z3"],
    "pwn": ["pwn", "capstone", "unicorn", "frida"],
    "forensics": ["Evtx", "numpy", "PIL", "pypdf", "pylnk3", "pyscca"],
    "web": ["requests", "bs4", "jwt"],
    "misc": ["qrcode", "sstv", "impacket", "certipy", "pytesseract", "py7zr"],
}

WORDLISTS = [
    "/usr/share/wordlists/dirb/common.txt",
    "/usr/share/wordlists/rockyou.txt",
    "/usr/share/john/password.lst",
]

TOOLKIT = [
    "/opt/ctf-toolkit/bin/ctf-exec",
    "/usr/local/bin/viewstate",
]


def _binary_check(name: str) -> dict[str, Any]:
    path = shutil.which(name)
    return {"check": f"bin:{name}", "ok": bool(path), "path": path or ""}


def _module_check(name: str) -> dict[str, Any]:
    spec = importlib.util.find_spec(name)
    return {"check": f"python:{name}", "ok": spec is not None, "path": getattr(spec, "origin", "") or ""}


def _khmer_model() -> dict[str, Any]:
    candidates = [
        Path.home() / ".cache" / "ctf-hunter-mcp" / "tessdata" / "khm.traineddata",
        Path("/usr/share/tesseract-ocr/5/tessdata/khm.traineddata"),
    ]
    found = next((item for item in candidates if item.is_file()), None)
    return {"check": "khmer:traineddata", "ok": found is not None, "path": str(found) if found else ""}


def _docker_image() -> dict[str, Any]:
    docker = shutil.which("docker")
    image = get_runtime().settings.solver_image
    if not docker:
        return {"check": "docker:solver-image", "ok": False, "path": "", "note": "docker not installed"}
    try:
        proc = subprocess.run(
            [docker, "image", "inspect", image],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        return {
            "check": "docker:solver-image",
            "ok": proc.returncode == 0,
            "path": image if proc.returncode == 0 else "",
            "note": (proc.stderr or "").strip()[-300:],
        }
    except Exception as exc:  # noqa: BLE001
        return {"check": "docker:solver-image", "ok": False, "path": "", "note": str(exc)}


def readiness_report(run_docker_check: bool = True) -> dict[str, Any]:
    runtime = get_runtime()
    checks: list[dict[str, Any]] = []
    for names in BINARIES.values():
        checks.extend(_binary_check(name) for name in names)
    for names in MODULES.values():
        checks.extend(_module_check(name) for name in names)
    for wordlist in WORDLISTS:
        checks.append({"check": f"wordlist:{Path(wordlist).name}", "ok": Path(wordlist).is_file(), "path": wordlist})
    checks.append(_khmer_model())
    for item in TOOLKIT:
        checks.append({"check": f"toolkit:{Path(item).name}", "ok": Path(item).is_file(), "path": item})
    if run_docker_check:
        checks.append(_docker_image())
    checks.append({
        "check": "database:writable",
        "ok": Path(runtime.settings.db_path).parent.exists(),
        "path": str(runtime.settings.db_path),
    })
    checks.append({
        "check": "workspace:configured",
        "ok": bool(runtime.settings.challenges_dir),
        "path": str(runtime.settings.challenges_dir),
    })
    missing = [item["check"] for item in checks if not item["ok"]]
    # Optional tools do not make the server unusable.
    optional = {
        "bin:feroxbuster", "bin:gobuster", "bin:nikto", "bin:nuclei",
        "bin:photorec", "bin:radare2", "bin:rizin", "bin:ropper",
        "bin:hashcat", "bin:nmap", "python:qrcode", "python:frida",
        "python:angr", "docker:solver-image", "wordlist:rockyou.txt",
    }
    required_missing = [item for item in missing if item not in optional]
    total = len(checks)
    passed = total - len(missing)
    return {
        "ok": not required_missing,
        "score": round(passed / max(1, total) * 100.0, 1),
        "checks": checks,
        "missing": missing,
        "required_missing": required_missing,
        "notes": [
            "rockyou is optional; hash_crack falls back to John's password list.",
            "angr runs in the solver image, so a host import failure is not fatal.",
            "docker:solver-image is optional for local-only challenges.",
        ],
    }


def format_markdown(report: dict[str, Any]) -> str:
    lines = [
        f"# CTF Hunter readiness — {report['score']}%",
        "",
        f"Status: **{'READY' if report['ok'] else 'GAPS' }**",
        "",
        "| Check | OK | Path |",
        "|---|---|---|",
    ]
    for item in report["checks"]:
        lines.append(f"| `{item['check']}` | {'yes' if item['ok'] else 'NO'} | `{item.get('path', '')}` |")
    if report["required_missing"]:
        lines += ["", "## Required gaps", ""] + [f"- `{item}`" for item in report["required_missing"]]
    if report["missing"]:
        lines += ["", "## Optional gaps", ""] + [f"- `{item}`" for item in report["missing"] if item not in report["required_missing"]]
    return "\n".join(lines) + "\n"


def main() -> None:
    report = readiness_report()
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
