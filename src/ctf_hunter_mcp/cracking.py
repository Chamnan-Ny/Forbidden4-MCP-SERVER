"""Password-hash and encrypted-file cracking with John the Ripper.

CTF forensics and web challenges routinely hand out a password-protected zip,
PDF, office document, SSH key, or a raw hash dump. This module wraps the
``*2john`` extractors and John with a bounded timeout, and returns the cracked
plaintext instead of a wall of console output.
"""

from __future__ import annotations

import logging
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Any

LOG = logging.getLogger(__name__)

EXTRACTORS = {
    ".zip": ("zip2john", "zip"),
    ".rar": ("rar2john", "rar"),
    ".7z": ("7z2john", "7z"),
    ".pdf": ("pdf2john", "pdf"),
    ".docx": ("office2john", "office"),
    ".xlsx": ("office2john", "office"),
    ".pptx": ("office2john", "office"),
    ".doc": ("office2john", "office"),
    ".xls": ("office2john", "office"),
    ".ppt": ("office2john", "office"),
    ".kdbx": ("keepass2john", "keepass"),
    ".key": ("ssh2john", "ssh"),
    ".pem": ("ssh2john", "ssh"),
}

STRUCTURED_FORMATS = {"zip", "7z", "rar", "pdf", "office", "keepass", "ssh", "gpg", "bitlocker"}

DEFAULT_WORDLISTS = [
    "/usr/share/wordlists/rockyou.txt",
    "/usr/share/john/password.lst",
    "/usr/share/wordlists/100k-most-used-passwords-NCSC.txt",
]


def detect_hash_type(value: str) -> str:
    text = (value or "").strip()
    if text.startswith("$2a$") or text.startswith("$2b$") or text.startswith("$2y$"):
        return "bcrypt"
    if text.startswith("$1$"):
        return "md5crypt"
    if text.startswith("$5$"):
        return "sha256crypt"
    if text.startswith("$6$"):
        return "sha512crypt"
    if text.startswith("$argon2"):
        return "argon2"
    if text.startswith("$pkzip2$"):
        return "zip"
    if text.startswith("$7z$"):
        return "7z"
    if text.startswith("$rar"):
        return "rar"
    if text.startswith("$pdf$"):
        return "pdf"
    if text.startswith("$office$"):
        return "office"
    if text.startswith("$keepass$"):
        return "keepass"
    if text.startswith("$sshng$"):
        return "ssh"
    if "::" in text:
        return "netntlmv2"
    clean = text.strip()
    if re.fullmatch(r"[0-9a-fA-F]{32}", clean):
        return "raw-md5"
    if re.fullmatch(r"[0-9a-fA-F]{40}", clean):
        return "raw-sha1"
    if re.fullmatch(r"[0-9a-fA-F]{64}", clean):
        return "raw-sha256"
    if re.fullmatch(r"[0-9a-fA-F]{96}", clean):
        return "raw-sha384"
    if re.fullmatch(r"[0-9a-fA-F]{128}", clean):
        return "raw-sha512"
    return ""


def pick_wordlist(wordlist: str = "") -> str:
    if wordlist:
        path = Path(wordlist).expanduser()
        if not path.is_file():
            raise ValueError(f"wordlist not found: {wordlist}")
        return str(path)
    for candidate in DEFAULT_WORDLISTS:
        if Path(candidate).is_file():
            return candidate
    raise ValueError("no default wordlist found; pass wordlist=")


def _run(command: list[str], timeout: float) -> dict[str, Any]:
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


ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")


def _parse_show(output: str, hashes: list[str]) -> dict[str, str]:
    """Parse ``john --show`` output, which may print ``?:password`` for
    formats where John canonicalises the hash (raw-md5 becomes dynamic_0).
    """
    cracked: dict[str, str] = {}
    fallback: list[str] = []
    lines = [ANSI_RE.sub("", line).rstrip("\n") for line in output.splitlines() if line.strip()]
    for line in lines:
        matched = False
        for value in hashes:
            if line.startswith(value + ":"):
                cracked[value] = line[len(value) + 1:]
                matched = True
                break
            # zip2john/7z2john hashes look like "file.zip/member:$pkzip$...".
            # John's --show prints "file.zip/member:password:rest".
            if ":$" in value:
                label = value.split(":$", 1)[0]
                if label and line.startswith(label + ":"):
                    rest = line[len(label) + 1:]
                    cracked[value] = rest.split(":", 1)[0]
                    matched = True
                    break
        if matched:
            continue
        if ":" in line and not line.lower().startswith(("use the", "warning")):
            plaintext = line.rsplit(":", 1)[1].strip()
            if plaintext:
                fallback.append(plaintext)
    for value in hashes:
        if value not in cracked and fallback:
            cracked[value] = fallback.pop(0)
    return cracked


def crack_hashes(
    hashes: list[str],
    *,
    hash_type: str = "",
    wordlist: str = "",
    timeout: float = 120.0,
    rules: bool = True,
    incremental: bool = False,
) -> dict[str, Any]:
    """Run John against a list of hashes and return the cracked values."""
    values = [item.strip() for item in hashes if item and item.strip()]
    if not values:
        raise ValueError("no hashes supplied")
    john = shutil.which("john") or "/usr/sbin/john"
    if not Path(john).is_file():
        raise ValueError("john is not installed")
    fmt = hash_type.strip() if hash_type and hash_type != "auto" else detect_hash_type(values[0])
    wordlist_path = pick_wordlist(wordlist)
    workdir = Path(tempfile.mkdtemp(prefix="ctf-john-"))
    hash_file = workdir / "hashes.txt"
    hash_file.write_text("\n".join(values) + "\n", encoding="utf-8")
    pot = workdir / "john.pot"

    john_fmt = "" if fmt in STRUCTURED_FORMATS else fmt
    base = [john, f"--pot={pot}", f"--wordlist={wordlist_path}"]
    if john_fmt:
        base.append(f"--format={john_fmt}")
    if rules:
        base.append("--rules")
    run = _run([*base, str(hash_file)], timeout)
    if incremental and not run.get("stdout"):
        inc = _run([john, f"--pot={pot}", "--incremental", *([f"--format={john_fmt}"] if john_fmt else []), str(hash_file)], min(60.0, timeout))
        run["incremental"] = inc

    show_cmd = [john, f"--pot={pot}", "--show"]
    if john_fmt:
        show_cmd.append(f"--format={john_fmt}")
    show_cmd.append(str(hash_file))
    shown = _run(show_cmd, 30)
    cracked = _parse_show(shown["stdout"], values)
    remaining = [value for value in values if value not in cracked]
    return {
        "format": fmt,
        "wordlist": wordlist_path,
        "cracked": cracked,
        "cracked_count": len(cracked),
        "remaining": remaining,
        "elapsed": run["elapsed"],
        "timed_out": bool(run["timed_out"]),
        "stdout_tail": run["stdout"][-2000:],
        "stderr_tail": run["stderr"][-2000:],
    }


def extract_hash(path: Path) -> dict[str, Any]:
    suffix = path.suffix.lower()
    extractor_info = EXTRACTORS.get(suffix)
    if extractor_info is None:
        # Try a generic probe; zip2john refuses non-zip, which is harmless.
        extractor_info = ("zip2john", "")
    extractor, fmt = extractor_info
    binary = shutil.which(extractor)
    if not binary:
        raise ValueError(f"{extractor} is not installed")
    result = _run([binary, str(path)], 60)
    hashes = [
        line.strip()
        for line in result["stdout"].splitlines()
        if line.strip().startswith("$") or "::" in line
    ]
    if not hashes and result["returncode"] != 0:
        return {
            "ok": False,
            "encrypted": None,
            "error": (result["stderr"] or result["stdout"])[-1000:],
            "extractor": extractor,
        }
    return {
        "ok": bool(hashes),
        "encrypted": bool(hashes),
        "extractor": extractor,
        "format": fmt,
        "hashes": hashes,
        "stderr": result["stderr"][-1000:],
    }


def extract_with_password(path: Path, password: str, output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    suffix = path.suffix.lower()
    if suffix == ".zip":
        binary = shutil.which("unzip")
        command = [binary or "unzip", "-P", password, "-o", str(path), "-d", str(output_dir)]
    elif suffix in {".7z", ".rar"}:
        binary = shutil.which("7z") or shutil.which("7za")
        if not binary:
            raise ValueError("7z is not installed")
        command = [binary, "x", f"-p{password}", f"-o{output_dir}", "-y", str(path)]
    else:
        return {"ok": False, "error": f"automatic extraction is not supported for {suffix}"}
    result = _run(command, 120)
    files = sorted(str(item) for item in output_dir.rglob("*") if item.is_file())[:100]
    return {
        "ok": result["returncode"] == 0,
        "returncode": result["returncode"],
        "files": files,
        "stdout_tail": result["stdout"][-1500:],
        "stderr_tail": result["stderr"][-1500:],
    }


def crack_file(
    path: Path,
    *,
    wordlist: str = "",
    timeout: float = 120.0,
    rules: bool = True,
    extract: bool = True,
    output_dir: Path | None = None,
) -> dict[str, Any]:
    extracted = extract_hash(path)
    if not extracted.get("ok"):
        return {"ok": False, "stage": "extract_hash", **extracted}
    cracked = crack_hashes(
        extracted["hashes"],
        hash_type=extracted.get("format", ""),
        wordlist=wordlist,
        timeout=timeout,
        rules=rules,
    )
    passwords = list(dict.fromkeys(cracked["cracked"].values()))
    result: dict[str, Any] = {
        "ok": bool(passwords),
        "stage": "cracked" if passwords else "not_cracked",
        "extractor": extracted["extractor"],
        "format": cracked["format"],
        "passwords": passwords,
        **cracked,
    }
    if passwords and extract and output_dir is not None:
        result["extraction"] = extract_with_password(path, passwords[0], output_dir)
    return result
