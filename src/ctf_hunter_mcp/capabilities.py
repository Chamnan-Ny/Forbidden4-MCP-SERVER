"""Tool capability inventory, alternatives, and resource-aware budgets.

The manager inventories binaries and Python packages that actually exist in the
execution environment. It never claims a tool is installed when it is missing
and it never installs packages implicitly; missing tools are reported with
static, approved install guidance and available alternatives.
"""

from __future__ import annotations

import importlib.metadata
import importlib.util
import json
import logging
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .config import Settings
from .db import Database
from .envsafe import child_env

LOG = logging.getLogger(__name__)

CAPABILITY_CACHE_VERSION = 1

# name: spec. ``version_args`` is a fixed argv tail (never shell).
KNOWN_BINARIES: dict[str, dict[str, Any]] = {
    "file": {"categories": ["forensics", "misc"], "operations": ["identify"], "alternatives": ["python-magic", "xxd", "strings"], "version_args": ["--version"]},
    "strings": {"categories": ["forensics", "reverse", "pwn"], "operations": ["strings"], "alternatives": ["python-strings"], "version_args": ["--version"]},
    "xxd": {"categories": ["forensics", "misc"], "operations": ["hexdump"], "alternatives": ["hexdump", "od"], "version_args": ["-h"]},
    "hexdump": {"categories": ["forensics", "misc"], "operations": ["hexdump"], "alternatives": ["xxd", "od"], "version_args": ["--version"]},
    "od": {"categories": ["forensics", "misc"], "operations": ["hexdump"], "alternatives": ["xxd", "hexdump"], "version_args": ["--version"]},
    "binwalk": {"categories": ["forensics"], "operations": ["carve", "signatures"], "alternatives": ["foremost", "scalpel", "7z", "python-carve"], "version_args": ["--version"]},
    "foremost": {"categories": ["forensics"], "operations": ["carve"], "alternatives": ["scalpel", "binwalk", "photorec"], "version_args": ["-V"]},
    "scalpel": {"categories": ["forensics"], "operations": ["carve"], "alternatives": ["foremost", "binwalk"], "version_args": []},
    "exiftool": {"categories": ["forensics", "stego", "osint"], "operations": ["metadata"], "alternatives": ["file", "identify", "python-pillow"], "version_args": ["-ver"]},
    "tshark": {"categories": ["forensics"], "operations": ["pcap"], "alternatives": ["tcpdump", "scapy", "python-pcap"], "version_args": ["--version"]},
    "tcpdump": {"categories": ["forensics"], "operations": ["pcap"], "alternatives": ["tshark", "scapy"], "version_args": ["--version"]},
    "vol": {"categories": ["forensics"], "operations": ["memory"], "alternatives": ["volatility3", "strings"], "version_args": []},
    "volatility3": {"categories": ["forensics"], "operations": ["memory"], "alternatives": ["vol", "strings"], "version_args": []},
    "fls": {"categories": ["forensics"], "operations": ["filesystem"], "alternatives": ["tsk_recover", "debugfs", "testdisk"], "version_args": []},
    "icat": {"categories": ["forensics"], "operations": ["filesystem"], "alternatives": ["tsk_recover", "debugfs"], "version_args": []},
    "sqlite3": {"categories": ["forensics"], "operations": ["database"], "alternatives": ["python-sqlite3"], "version_args": ["--version"]},
    "openssl": {"categories": ["crypto"], "operations": ["crypto"], "alternatives": ["python-cryptography"], "version_args": ["version"]},
    "gdb": {"categories": ["pwn", "reverse"], "operations": ["debug"], "alternatives": ["lldb", "rizin"], "version_args": ["--version"]},
    "ROPgadget": {"categories": ["pwn"], "operations": ["gadgets"], "alternatives": ["ropper", "ropper-python"], "version_args": ["--version"]},
    "ropper": {"categories": ["pwn"], "operations": ["gadgets"], "alternatives": ["ROPgadget"], "version_args": []},
    "checksec": {"categories": ["pwn"], "operations": ["mitigations"], "alternatives": ["readelf", "pwntools"], "version_args": ["--version"]},
    "readelf": {"categories": ["pwn", "reverse"], "operations": ["elf"], "alternatives": ["objdump", "rizin", "pwntools"], "version_args": ["--version"]},
    "objdump": {"categories": ["reverse", "pwn"], "operations": ["disassemble"], "alternatives": ["rizin", "radare2", "llvm-objdump"], "version_args": ["--version"]},
    "rizin": {"categories": ["reverse", "pwn"], "operations": ["disassemble", "analysis"], "alternatives": ["radare2", "objdump", "ghidra"], "version_args": ["-v"]},
    "radare2": {"categories": ["reverse", "pwn"], "operations": ["disassemble", "analysis"], "alternatives": ["rizin", "objdump", "ghidra"], "version_args": ["-v"]},
    "ghidraRun": {"categories": ["reverse"], "operations": ["decompile"], "alternatives": ["analyzeHeadless", "rizin", "objdump"], "version_args": []},
    "analyzeHeadless": {"categories": ["reverse"], "operations": ["decompile"], "alternatives": ["rizin", "objdump", "ghidra-mcp"], "version_args": []},
    "jadx": {"categories": ["reverse"], "operations": ["decompile-android"], "alternatives": ["apktool", "dexdump", "jadx-mcp"], "version_args": ["--version"]},
    "apktool": {"categories": ["reverse"], "operations": ["decompile-android"], "alternatives": ["jadx", "unzip", "dexdump"], "version_args": ["--version"]},
    "zsteg": {"categories": ["stego"], "operations": ["lsb"], "alternatives": ["binwalk", "stegseek", "python-stego"], "version_args": ["--version"]},
    "steghide": {"categories": ["stego"], "operations": ["extract"], "alternatives": ["stegseek", "binwalk"], "version_args": ["--version"]},
    "stegseek": {"categories": ["stego"], "operations": ["extract"], "alternatives": ["steghide", "john"], "version_args": ["--version"]},
    "zbarimg": {"categories": ["stego", "misc"], "operations": ["barcode"], "alternatives": ["python-zbar", "zxing"], "version_args": ["--version"]},
    "ffmpeg": {"categories": ["stego", "audio"], "operations": ["audio", "video"], "alternatives": ["sox", "python-audio"], "version_args": ["-version"]},
    "sox": {"categories": ["stego", "audio"], "operations": ["audio"], "alternatives": ["ffmpeg", "python-audio"], "version_args": ["--version"]},
    "nmap": {"categories": ["web", "osint"], "operations": ["scan"], "alternatives": ["python-socket", "scapy"], "version_args": ["--version"]},
    "sqlmap": {"categories": ["web"], "operations": ["sqli"], "alternatives": ["python-requests", "web_fuzz"], "version_args": ["--version"]},
    "ffuf": {"categories": ["web"], "operations": ["fuzz"], "alternatives": ["gobuster", "python-requests"], "version_args": ["-V"]},
    "hashcat": {"categories": ["crypto", "misc"], "operations": ["crack"], "alternatives": ["john", "python-hash"], "version_args": ["--version"]},
    "john": {"categories": ["crypto", "misc"], "operations": ["crack"], "alternatives": ["hashcat"], "version_args": ["--list=build-info"]},
    "zip2john": {"categories": ["crypto", "forensics"], "operations": ["crack-prep"], "alternatives": ["john", "7z2john", "pdf2john"], "version_args": []},
    "7z2john": {"categories": ["crypto", "forensics"], "operations": ["crack-prep"], "alternatives": ["john", "7z"], "version_args": []},
    "tesseract": {"categories": ["forensics", "stego", "osint"], "operations": ["ocr"], "alternatives": ["pytesseract", "python-pillow"], "version_args": ["--version"]},
    "cryptsetup": {"categories": ["forensics"], "operations": ["disk-encryption"], "alternatives": ["dislocker", "libluksde"], "version_args": ["--version"]},
    "dislocker": {"categories": ["forensics"], "operations": ["disk-encryption"], "alternatives": ["cryptsetup", "libbde"], "version_args": ["--version"]},
    "adb": {"categories": ["reverse"], "operations": ["android"], "alternatives": ["frida", "jadx"], "version_args": ["version"]},
    "frida": {"categories": ["reverse"], "operations": ["instrumentation"], "alternatives": ["adb", "objection"], "version_args": ["--version"]},
    "patchelf": {"categories": ["pwn"], "operations": ["elf-edit"], "alternatives": ["objcopy", "python-pwntools"], "version_args": ["--version"]},
    "one_gadget": {"categories": ["pwn"], "operations": ["gadgets"], "alternatives": ["ROPgadget", "ropper"], "version_args": ["--version"]},
    "ncat": {"categories": ["pwn", "misc"], "operations": ["network"], "alternatives": ["socat", "python-socket"], "version_args": ["--version"]},
    "socat": {"categories": ["pwn", "misc"], "operations": ["network"], "alternatives": ["ncat", "python-socket"], "version_args": ["-V"]},
    "docker": {"categories": ["misc"], "operations": ["sandbox"], "alternatives": [], "version_args": ["--version"]},
    "python3": {"categories": ["misc", "crypto", "forensics", "reverse", "web", "pwn", "stego", "osint"], "operations": ["script"], "alternatives": ["python"], "version_args": ["--version"]},
    "node": {"categories": ["web", "reverse"], "operations": ["script"], "alternatives": ["deno", "python3"], "version_args": ["--version"]},
    "sage": {"categories": ["crypto"], "operations": ["math"], "alternatives": ["python3", "sympy"], "version_args": ["--version"]},
    "sleuthkit": {"categories": ["forensics"], "operations": ["filesystem"], "alternatives": ["fls", "icat"], "version_args": []},
    "autopsy": {"categories": ["forensics"], "operations": ["filesystem"], "alternatives": ["sleuthkit", "fls"], "version_args": []},
    "gcc": {"categories": ["pwn", "reverse"], "operations": ["compile"], "alternatives": ["clang"], "version_args": ["--version"]},
    "clang": {"categories": ["pwn", "reverse"], "operations": ["compile"], "alternatives": ["gcc"], "version_args": ["--version"]},
    "g++": {"categories": ["pwn", "reverse"], "operations": ["compile"], "alternatives": ["clang++", "gcc"], "version_args": ["--version"]},
    "make": {"categories": ["pwn", "reverse"], "operations": ["build"], "alternatives": [], "version_args": ["--version"]},
    "curl": {"categories": ["web", "osint"], "operations": ["http"], "alternatives": ["wget", "python3"], "version_args": ["--version"]},
    "wget": {"categories": ["web", "osint"], "operations": ["http"], "alternatives": ["curl"], "version_args": ["--version"]},
    "git": {"categories": ["forensics", "osint"], "operations": ["repository"], "alternatives": ["python3"], "version_args": ["--version"]},
    "ssh": {"categories": ["web", "misc"], "operations": ["network"], "alternatives": ["ncat", "socat"], "version_args": ["-V"]},
    "scp": {"categories": ["web", "misc"], "operations": ["network"], "alternatives": ["ssh"], "version_args": []},
    "dig": {"categories": ["osint", "forensics"], "operations": ["dns"], "alternatives": ["nslookup", "host", "python3"], "version_args": ["-v"]},
    "nslookup": {"categories": ["osint"], "operations": ["dns"], "alternatives": ["dig", "host"], "version_args": []},
    "host": {"categories": ["osint"], "operations": ["dns"], "alternatives": ["dig", "nslookup"], "version_args": ["-V"]},
    "whois": {"categories": ["osint"], "operations": ["whois"], "alternatives": ["python3"], "version_args": ["--version"]},
    "unzip": {"categories": ["forensics", "misc"], "operations": ["archive"], "alternatives": ["7z", "python3"], "version_args": ["-v"]},
    "zip": {"categories": ["forensics", "misc"], "operations": ["archive"], "alternatives": ["7z", "python3"], "version_args": ["-v"]},
    "7z": {"categories": ["forensics", "misc"], "operations": ["archive"], "alternatives": ["unzip", "binwalk"], "version_args": []},
    "tar": {"categories": ["forensics", "misc"], "operations": ["archive"], "alternatives": ["python3"], "version_args": ["--version"]},
    "base64": {"categories": ["crypto", "misc"], "operations": ["encoding"], "alternatives": ["python3"], "version_args": ["--version"]},
    "jq": {"categories": ["misc", "forensics"], "operations": ["json"], "alternatives": ["python3"], "version_args": ["--version"]},
    "nc": {"categories": ["pwn", "misc"], "operations": ["network"], "alternatives": ["ncat", "socat", "python3"], "version_args": ["-h"]},
    "netcat": {"categories": ["pwn", "misc"], "operations": ["network"], "alternatives": ["nc", "ncat", "socat"], "version_args": ["-h"]},
    "python": {"categories": ["misc"], "operations": ["script"], "alternatives": ["python3"], "version_args": ["--version"]},
    "pip": {"categories": ["misc"], "operations": ["packages"], "alternatives": ["python3"], "version_args": ["--version"]},
    "pip3": {"categories": ["misc"], "operations": ["packages"], "alternatives": ["python3"], "version_args": ["--version"]},
    "java": {"categories": ["reverse"], "operations": ["runtime"], "alternatives": ["javac"], "version_args": ["-version"]},
    "javac": {"categories": ["reverse"], "operations": ["compile"], "alternatives": ["java"], "version_args": ["-version"]},
    "ruby": {"categories": ["misc"], "operations": ["script"], "alternatives": ["python3"], "version_args": ["--version"]},
    "php": {"categories": ["web"], "operations": ["script"], "alternatives": ["python3"], "version_args": ["--version"]},
    "bash": {"categories": ["misc"], "operations": ["shell"], "alternatives": ["sh"], "version_args": ["--version"]},
    "sh": {"categories": ["misc"], "operations": ["shell"], "alternatives": ["bash"], "version_args": []},
    "xxd": {"categories": ["forensics", "misc"], "operations": ["hexdump"], "alternatives": ["hexdump", "od"], "version_args": ["-h"]},
    "grep": {"categories": ["misc", "forensics"], "operations": ["search"], "alternatives": ["python3"], "version_args": ["--version"]},
    "sed": {"categories": ["misc"], "operations": ["text"], "alternatives": ["python3"], "version_args": ["--version"]},
    "awk": {"categories": ["misc"], "operations": ["text"], "alternatives": ["python3"], "version_args": ["--version"]},
}

PYTHON_MODULES: dict[str, dict[str, Any]] = {
    "pwn": {"display": "pwntools", "dist": "pwntools", "categories": ["pwn"], "operations": ["exploit", "elf", "rop"]},
    "pwnlib": {"display": "pwntools", "dist": "pwntools", "categories": ["pwn"], "operations": ["exploit", "elf", "rop"]},
    "z3": {"display": "z3-solver", "dist": "z3-solver", "categories": ["reverse", "pwn", "crypto"], "operations": ["solver"]},
    "angr": {"display": "angr", "dist": "angr", "categories": ["reverse", "pwn"], "operations": ["symbolic-execution"]},
    "sympy": {"display": "sympy", "dist": "sympy", "categories": ["crypto", "misc"], "operations": ["math"]},
    "cryptography": {"display": "cryptography", "dist": "cryptography", "categories": ["crypto"], "operations": ["crypto"]},
    "Crypto": {"display": "pycryptodome", "dist": "pycryptodome", "categories": ["crypto"], "operations": ["crypto"]},
    "nacl": {"display": "pynacl", "dist": "pynacl", "categories": ["crypto"], "operations": ["crypto"]},
    "PIL": {"display": "pillow", "dist": "pillow", "categories": ["stego", "forensics"], "operations": ["image"]},
    "numpy": {"display": "numpy", "dist": "numpy", "categories": ["crypto", "forensics", "stego"], "operations": ["math", "arrays"]},
    "requests": {"display": "requests", "dist": "requests", "categories": ["web"], "operations": ["http"]},
    "bs4": {"display": "beautifulsoup4", "dist": "beautifulsoup4", "categories": ["web"], "operations": ["html"]},
    "scapy": {"display": "scapy", "dist": "scapy", "categories": ["forensics"], "operations": ["pcap"]},
    "capstone": {"display": "capstone", "dist": "capstone", "categories": ["reverse", "pwn"], "operations": ["disassemble"]},
    "ropper": {"display": "ropper", "dist": "ropper", "categories": ["pwn"], "operations": ["gadgets"]},
    "pypdf": {"display": "pypdf", "dist": "pypdf", "categories": ["forensics", "misc"], "operations": ["pdf"]},
    "evtx": {"display": "python-evtx", "dist": "python-evtx", "categories": ["forensics"], "operations": ["evtx"]},
    "openlocationcode": {"display": "openlocationcode", "dist": "openlocationcode", "categories": ["osint"], "operations": ["pluscode"]},
    "faster_whisper": {"display": "faster-whisper", "dist": "faster-whisper", "categories": ["stego", "audio"], "operations": ["transcribe"]},
    "impacket": {"display": "impacket", "dist": "impacket", "categories": ["active-directory", "forensics"], "operations": ["windows-protocols"]},
    "pytesseract": {"display": "pytesseract", "dist": "pytesseract", "categories": ["forensics", "stego", "osint"], "operations": ["ocr"]},
    "py7zr": {"display": "py7zr", "dist": "py7zr", "categories": ["forensics", "misc"], "operations": ["archive"]},
    "google.auth": {"display": "google-auth", "dist": "google-auth", "categories": ["misc"], "operations": ["cloud"]},
    "qrcode": {"display": "qrcode", "dist": "qrcode", "categories": ["misc", "stego"], "operations": ["qrcode"]},
}

TOOL_ALIASES = {
    "pwntools": "pwnlib", "python-pwntools": "pwnlib", "python3": "python3",
    "python": "python3", "python2": "python3",
    "pycryptodome": "Crypto", "pillow": "PIL", "beautifulsoup4": "bs4",
    "z3-solver": "z3", "python-cryptography": "cryptography", "python-requests": "requests",
    "python-magic": "", "python-strings": "", "python-carve": "", "python-stego": "",
    "python-pcap": "", "python-audio": "", "python-hash": "", "python-socket": "",
    "python-sqlite3": "sqlite3", "python-zbar": "",
    "wireshark": "tshark", "volatility": "volatility3",
    "netcat": "ncat", "nc": "ncat", "sleuthkit": "fls",
    "ida": "rizin", "ida pro": "rizin", "ghidra": "analyzeHeadless",
    "x64dbg": "rizin", "burpsuite": "burp", "burp": "",
}

INSTALL_RECIPES: dict[str, dict[str, str]] = {
    "binwalk": {"manager": "apt", "package": "binwalk"},
    "foremost": {"manager": "apt", "package": "foremost"},
    "scalpel": {"manager": "apt", "package": "scalpel"},
    "exiftool": {"manager": "apt", "package": "libimage-exiftool-perl"},
    "tshark": {"manager": "apt", "package": "tshark"},
    "tcpdump": {"manager": "apt", "package": "tcpdump"},
    "vol": {"manager": "pip", "package": "volatility3"},
    "volatility3": {"manager": "pip", "package": "volatility3"},
    "fls": {"manager": "apt", "package": "sleuthkit"},
    "icat": {"manager": "apt", "package": "sleuthkit"},
    "sqlite3": {"manager": "apt", "package": "sqlite3"},
    "gdb": {"manager": "apt", "package": "gdb"},
    "ROPgadget": {"manager": "pip", "package": "ROPGadget"},
    "ropper": {"manager": "pip", "package": "ropper"},
    "checksec": {"manager": "apt", "package": "checksec"},
    "readelf": {"manager": "apt", "package": "binutils"},
    "objdump": {"manager": "apt", "package": "binutils"},
    "rizin": {"manager": "apt", "package": "rizin"},
    "radare2": {"manager": "apt", "package": "radare2"},
    "jadx": {"manager": "apt", "package": "jadx"},
    "apktool": {"manager": "apt", "package": "apktool"},
    "zsteg": {"manager": "gem", "package": "zsteg"},
    "steghide": {"manager": "apt", "package": "steghide"},
    "stegseek": {"manager": "apt", "package": "stegseek"},
    "zbarimg": {"manager": "apt", "package": "zbar-tools"},
    "ffmpeg": {"manager": "apt", "package": "ffmpeg"},
    "sox": {"manager": "apt", "package": "sox"},
    "nmap": {"manager": "apt", "package": "nmap"},
    "sqlmap": {"manager": "apt", "package": "sqlmap"},
    "hashcat": {"manager": "apt", "package": "hashcat"},
    "john": {"manager": "apt", "package": "john"},
    "tesseract": {"manager": "apt", "package": "tesseract-ocr"},
    "cryptsetup": {"manager": "apt", "package": "cryptsetup-bin"},
    "dislocker": {"manager": "apt", "package": "dislocker"},
    "adb": {"manager": "apt", "package": "adb"},
    "frida": {"manager": "pip", "package": "frida-tools"},
    "certipy": {"manager": "pip", "package": "certipy-ad"},
    "pytesseract": {"manager": "pip", "package": "pytesseract"},
    "py7zr": {"manager": "pip", "package": "py7zr"},
    "patchelf": {"manager": "apt", "package": "patchelf"},
    "one_gadget": {"manager": "gem", "package": "one_gadget"},
    "sage": {"manager": "apt", "package": "sagemath"},
    "gcc": {"manager": "apt", "package": "gcc"},
    "clang": {"manager": "apt", "package": "clang"},
    "pwntools": {"manager": "pip", "package": "pwntools"},
    "pwnlib": {"manager": "pip", "package": "pwntools"},
    "z3-solver": {"manager": "pip", "package": "z3-solver"},
    "z3": {"manager": "pip", "package": "z3-solver"},
    "angr": {"manager": "pip", "package": "angr"},
    "sympy": {"manager": "pip", "package": "sympy"},
    "cryptography": {"manager": "pip", "package": "cryptography"},
    "pycryptodome": {"manager": "pip", "package": "pycryptodome"},
    "Crypto": {"manager": "pip", "package": "pycryptodome"},
    "pillow": {"manager": "pip", "package": "pillow"},
    "PIL": {"manager": "pip", "package": "pillow"},
    "requests": {"manager": "pip", "package": "requests"},
    "beautifulsoup4": {"manager": "pip", "package": "beautifulsoup4"},
    "bs4": {"manager": "pip", "package": "beautifulsoup4"},
    "scapy": {"manager": "pip", "package": "scapy"},
    "capstone": {"manager": "pip", "package": "capstone"},
    "pypdf": {"manager": "pip", "package": "pypdf"},
    "python-evtx": {"manager": "pip", "package": "python-evtx"},
    "evtx": {"manager": "pip", "package": "python-evtx"},
    "faster-whisper": {"manager": "pip", "package": "faster-whisper"},
    "faster_whisper": {"manager": "pip", "package": "faster-whisper"},
    "impacket": {"manager": "pip", "package": "impacket"},
    "crackmapexec": {"manager": "pip", "package": "crackmapexec"},
    "gmpy2": {"manager": "pip", "package": "gmpy2"},
    "fpylll": {"manager": "pip", "package": "fpylll"},
    "scipy": {"manager": "pip", "package": "scipy"},
    "audacity": {"manager": "apt", "package": "audacity"},
    "sonic-visualiser": {"manager": "apt", "package": "sonic-visualiser"},
    "wireshark": {"manager": "apt", "package": "tshark"},
    "volatility": {"manager": "pip", "package": "volatility3"},
    "sleuthkit": {"manager": "apt", "package": "sleuthkit"},
}

INSTALL_GUIDANCE = {
    "binwalk": "apt-get install binwalk (or python3 -m pip install binwalk)",
    "foremost": "apt-get install foremost",
    "scalpel": "apt-get install scalpel",
    "exiftool": "apt-get install libimage-exiftool-perl",
    "tshark": "apt-get install tshark",
    "tcpdump": "apt-get install tcpdump",
    "vol": "python3 -m pip install volatility3",
    "volatility3": "python3 -m pip install volatility3",
    "fls": "apt-get install sleuthkit",
    "icat": "apt-get install sleuthkit",
    "sqlite3": "apt-get install sqlite3",
    "gdb": "apt-get install gdb",
    "ROPgadget": "python3 -m pip install ROPgadget",
    "ropper": "python3 -m pip install ropper",
    "checksec": "apt-get install checksec",
    "readelf": "apt-get install binutils",
    "objdump": "apt-get install binutils",
    "rizin": "apt-get install rizin",
    "radare2": "apt-get install radare2",
    "jadx": "apt-get install jadx",
    "apktool": "apt-get install apktool",
    "zsteg": "gem install zsteg",
    "steghide": "apt-get install steghide",
    "stegseek": "apt-get install stegseek",
    "zbarimg": "apt-get install zbar-tools",
    "ffmpeg": "apt-get install ffmpeg",
    "sox": "apt-get install sox",
    "nmap": "apt-get install nmap",
    "sqlmap": "apt-get install sqlmap",
    "hashcat": "apt-get install hashcat",
    "john": "apt-get install john",
    "patchelf": "apt-get install patchelf",
    "one_gadget": "gem install one_gadget",
    "sage": "apt-get install sagemath",
    "pwnlib": "python3 -m pip install pwntools",
    "z3": "python3 -m pip install z3-solver",
    "angr": "python3 -m pip install angr",
    "sympy": "python3 -m pip install sympy",
    "cryptography": "python3 -m pip install cryptography",
    "Crypto": "python3 -m pip install pycryptodome",
    "PIL": "python3 -m pip install pillow",
    "requests": "python3 -m pip install requests",
    "bs4": "python3 -m pip install beautifulsoup4",
    "scapy": "python3 -m pip install scapy",
    "capstone": "python3 -m pip install capstone",
    "pypdf": "python3 -m pip install pypdf",
    "evtx": "python3 -m pip install python-evtx",
    "faster_whisper": "python3 -m pip install faster-whisper",
}


def _normalize_tool(name: str) -> str:
    value = str(name or "").strip()
    if not value:
        return ""
    mapped = TOOL_ALIASES.get(value.lower())
    if mapped is not None:
        return mapped
    return value


def _version_line(path: str, args: list[str]) -> str:
    if not args:
        return ""
    try:
        proc = subprocess.run(
            [path, *args],
            capture_output=True,
            timeout=2,
            check=False,
            env=child_env({"LC_ALL": "C.UTF-8"}),
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    text = (proc.stdout or proc.stderr or b"").decode("utf-8", errors="replace")
    line = next((item.strip() for item in text.splitlines() if item.strip()), "")
    return re.sub(r"\s+", " ", line)[:160]


class CapabilityManager:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._cache_path = Path(settings.data_dir) / "capabilities.json"
        self._installed_log_path = Path(settings.data_dir) / "installed_tools.json"
        self._cache: dict[str, Any] | None = None
        self._install_lock = threading.Lock()

    # ------------------------------------------------------------- probing
    def _load_cache(self, *, force: bool) -> dict[str, Any] | None:
        ttl = int(getattr(self.settings, "capabilities_cache_ttl_seconds", 300) or 300)
        if not force:
            if self._cache and time.time() - float(self._cache.get("_ts", 0)) < ttl:
                return self._cache
            try:
                data = json.loads(self._cache_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                data = None
            if (
                isinstance(data, dict)
                and data.get("version") == CAPABILITY_CACHE_VERSION
                and time.time() - float(data.get("generated_at_epoch", 0)) < ttl
                and isinstance(data.get("entries"), dict)
            ):
                data["_ts"] = float(data.get("generated_at_epoch", 0))
                self._cache = data
                return data
        return None

    def _probe_binary(self, name: str, spec: dict[str, Any]) -> dict[str, Any]:
        path = shutil.which(name) or ""
        version = _version_line(path, list(spec.get("version_args") or [])) if path else ""
        return {
            "name": name,
            "kind": "binary",
            "available": bool(path),
            "path": path,
            "version": version,
            "categories": list(spec.get("categories") or []),
            "operations": list(spec.get("operations") or []),
            "alternatives": list(spec.get("alternatives") or []),
        }

    def _probe_module(self, name: str, spec: dict[str, Any]) -> dict[str, Any]:
        available = False
        try:
            available = importlib.util.find_spec(name) is not None
        except (ImportError, ValueError):
            available = False
        version = ""
        if available:
            dist = str(spec.get("dist") or "")
            if dist:
                try:
                    version = importlib.metadata.version(dist)
                except importlib.metadata.PackageNotFoundError:
                    version = ""
        entry = {
            "name": str(spec.get("display") or name),
            "module": name,
            "kind": "python",
            "available": available,
            "path": "",
            "version": version,
            "categories": list(spec.get("categories") or []),
            "operations": list(spec.get("operations") or []),
            "alternatives": list(spec.get("alternatives") or []),
        }
        return entry

    def inventory(self, *, force: bool = False, category: str = "") -> dict[str, Any]:
        cached = self._load_cache(force=force)
        if cached is not None:
            data = dict(cached)
            data.pop("_ts", None)
        else:
            entries: dict[str, dict[str, Any]] = {}
            for name, spec in KNOWN_BINARIES.items():
                entries[name] = self._probe_binary(name, spec)
            for module, spec in PYTHON_MODULES.items():
                entry = self._probe_module(module, spec)
                entries[entry["name"]] = entry
            data = {
                "version": CAPABILITY_CACHE_VERSION,
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "generated_at_epoch": time.time(),
                "entries": entries,
            }
            data["_ts"] = data["generated_at_epoch"]
            self._cache = data
            try:
                self._cache_path.parent.mkdir(parents=True, exist_ok=True)
                self._cache_path.write_text(
                    json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8"
                )
            except OSError:
                pass
            data = dict(data)
            data.pop("_ts", None)
        entries = dict(data.get("entries") or {})
        wanted = str(category or "").strip().lower()
        tools: list[dict[str, Any]] = []
        for name in sorted(entries):
            entry = dict(entries[name])
            if wanted and wanted not in [str(item).lower() for item in entry.get("categories", [])]:
                continue
            tool_ref = entry["name"]
            entry["alternatives_detail"] = self._alternatives_from_entries(
                entry.get("alternatives", []), entries
            )
            tools.append(entry)
        available = sorted(item["name"] for item in tools if item.get("available"))
        missing = sorted(item["name"] for item in tools if not item.get("available"))
        by_category: dict[str, list[str]] = {}
        for item in tools:
            if not item.get("available"):
                continue
            for cat in item.get("categories", []):
                by_category.setdefault(str(cat), []).append(item["name"])
        return {
            "generated_at": data.get("generated_at", ""),
            "count": len(tools),
            "available_count": len(available),
            "missing_count": len(missing),
            "available": available,
            "missing": missing,
            "by_category": {key: sorted(set(value)) for key, value in sorted(by_category.items())},
            "tools": tools,
        }

    @staticmethod
    def _alternatives_from_entries(
        alternatives: list[str], entries: dict[str, dict[str, Any]]
    ) -> list[dict[str, Any]]:
        details = []
        for alternative in alternatives:
            normalized = _normalize_tool(alternative)
            entry = entries.get(normalized) or entries.get(alternative)
            if entry is None and normalized:
                path = shutil.which(normalized) or ""
                details.append({
                    "name": alternative,
                    "available": bool(path),
                    "path": path,
                    "kind": "binary",
                })
                continue
            details.append({
                "name": alternative,
                "available": bool(entry and entry.get("available")),
                "path": str((entry or {}).get("path") or ""),
                "kind": str((entry or {}).get("kind") or ""),
            })
        return details

    # ------------------------------------------------------------- queries
    @staticmethod
    def _lookup_entry(
        entries: dict[str, dict[str, Any]], name: str
    ) -> dict[str, Any] | None:
        if not name:
            return None
        normalized = _normalize_tool(name)
        for candidate in (name, normalized):
            entry = entries.get(candidate)
            if entry is not None:
                return entry
        lowered = str(name).strip().lower()
        norm_lower = str(normalized).strip().lower()
        for entry in entries.values():
            fields = {
                str(entry.get("name") or "").lower(),
                str(entry.get("module") or "").lower(),
                str(entry.get("display") or "").lower(),
                str(entry.get("dist") or "").lower(),
            }
            if lowered in fields or (norm_lower and norm_lower in fields):
                return entry
        return None

    def check_tool(self, name: str, *, force: bool = False) -> dict[str, Any]:
        inventory = self.inventory(force=force)
        entries = {item["name"]: item for item in inventory["tools"]}
        normalized = _normalize_tool(name)
        entry = self._lookup_entry(entries, name)
        if entry is not None:
            return {
                "requested": name,
                "normalized": entry["name"],
                "kind": entry["kind"],
                "available": bool(entry["available"]),
                "path": entry.get("path", ""),
                "version": entry.get("version", ""),
                "alternatives": entry.get("alternatives", []),
                "alternatives_detail": entry.get("alternatives_detail", []),
            }
        path = shutil.which(name) or ""
        return {
            "requested": name,
            "normalized": normalized or name,
            "kind": "binary" if path else "unknown",
            "available": bool(path),
            "path": path,
            "version": "",
            "alternatives": [],
            "alternatives_detail": [],
        }

    def alternatives_for(self, name: str, *, include_missing: bool = True) -> dict[str, Any]:
        check = self.check_tool(name)
        alternatives = list(check.get("alternatives_detail") or [])
        if not alternatives and not check.get("available"):
            # Fall back to same-category available tools.
            inventory = self.inventory()
            entry = next(
                (item for item in inventory["tools"] if item["name"] == check["normalized"]),
                None,
            )
            categories = set((entry or {}).get("categories") or [])
            if categories:
                for item in inventory["tools"]:
                    if (
                        item.get("available")
                        and categories & set(item.get("categories") or [])
                        and item["name"] != check["normalized"]
                    ):
                        alternatives.append({
                            "name": item["name"], "available": True,
                            "path": item.get("path", ""), "kind": item.get("kind", ""),
                        })
                    if len(alternatives) >= 6:
                        break
        if not include_missing:
            alternatives = [item for item in alternatives if item.get("available")]
        guidance = INSTALL_GUIDANCE.get(check["normalized"]) or INSTALL_GUIDANCE.get(name, "")
        recipe = self._recipe_for(name)
        if not guidance and recipe:
            guidance = f"{recipe['manager']} package: {recipe['package']}"
        return {
            "tool": name,
            "normalized": check["normalized"],
            "available": check["available"],
            "path": check.get("path", ""),
            "version": check.get("version", ""),
            "alternatives": alternatives,
            "guidance": guidance,
        }

    # ------------------------------------------------------------- approved install
    @staticmethod
    def _recipe_for(tool: str) -> dict[str, str] | None:
        name = str(tool or "").strip()
        if name in INSTALL_RECIPES:
            return dict(INSTALL_RECIPES[name])
        lowered = name.lower()
        for key, recipe in INSTALL_RECIPES.items():
            if key.lower() == lowered:
                return dict(recipe)
        alias = _normalize_tool(name)
        for key, recipe in INSTALL_RECIPES.items():
            if key.lower() == str(alias).lower():
                return dict(recipe)
        return None

    @staticmethod
    def _install_argv(manager: str, package: str) -> list[str]:
        if manager == "apt":
            return ["apt-get", "install", "-y", "--no-install-recommends", package]
        if manager == "pip":
            return [
                sys.executable, "-m", "pip", "install",
                "--disable-pip-version-check", "--no-input", package,
            ]
        if manager == "gem":
            return ["gem", "install", "--no-document", package]
        raise ValueError(f"unsupported package manager: {manager}")

    def _run_install(self, argv: list[str], *, timeout: int = 300) -> dict[str, Any]:
        """Execute one approved install command (no shell). Patchable in tests."""
        started = time.time()
        try:
            proc = subprocess.run(
                argv,
                capture_output=True,
                text=True,
                timeout=timeout,
                check=False,
                env=child_env({"DEBIAN_FRONTEND": "noninteractive"}),
            )
            return {
                "exit_code": proc.returncode,
                "stdout": (proc.stdout or "")[-4000:],
                "stderr": (proc.stderr or "")[-4000:],
                "duration_ms": int((time.time() - started) * 1000),
            }
        except FileNotFoundError as exc:
            return {
                "exit_code": -1,
                "stdout": "",
                "stderr": f"package manager not found: {exc}",
                "duration_ms": int((time.time() - started) * 1000),
            }
        except subprocess.TimeoutExpired:
            return {
                "exit_code": -9,
                "stdout": "",
                "stderr": f"install command timed out after {timeout}s",
                "duration_ms": int((time.time() - started) * 1000),
            }
        except OSError as exc:
            return {
                "exit_code": -1,
                "stdout": "",
                "stderr": str(exc),
                "duration_ms": int((time.time() - started) * 1000),
            }

    def install_tool(
        self,
        tool: str,
        *,
        approve: bool = False,
        dry_run: bool = True,
        timeout: int = 300,
    ) -> dict[str, Any]:
        """Install one approved package when explicitly authorized and enabled.

        Defaults are dry-run and non-executing. Execution requires both
        ``approve=true`` and ``CTF_HUNTER_ALLOW_TOOL_INSTALL=true``. Only static
        allow-listed recipes are eligible; commands run as argv without a shell,
        and the tool is re-probed after install.
        """
        name = str(tool or "").strip()
        if not name:
            return {"ok": False, "error": "missing_tool", "message": "tool is required"}
        check = self.check_tool(name, force=True)
        if check.get("available"):
            return {
                "ok": True,
                "tool": name,
                "available": True,
                "already_installed": True,
                "path": check.get("path", ""),
                "version": check.get("version", ""),
                "message": "tool is already available; nothing to install",
            }
        recipe = self._recipe_for(name) or self._recipe_for(check.get("normalized", ""))
        if not recipe:
            return {
                "ok": False,
                "tool": name,
                "available": False,
                "error": "no_approved_recipe",
                "message": "no allow-listed install recipe for this tool",
                "guidance": INSTALL_GUIDANCE.get(check.get("normalized", ""), ""),
            }
        manager = recipe["manager"]
        package = recipe["package"]
        try:
            argv = self._install_argv(manager, package)
        except ValueError as exc:
            return {"ok": False, "tool": name, "available": False, "error": "unsupported_manager", "message": str(exc)}
        plan = {
            "ok": True,
            "tool": name,
            "normalized": check.get("normalized", name),
            "available": False,
            "manager": manager,
            "package": package,
            "argv": argv,
            "dry_run": bool(dry_run),
            "requires_approval": True,
            "allow_tool_install": bool(getattr(self.settings, "allow_tool_install", False)),
        }
        if dry_run:
            plan["message"] = (
                "dry-run: pass approve=true and enable CTF_HUNTER_ALLOW_TOOL_INSTALL=true to execute"
            )
            return plan
        if not approve:
            return {
                **plan,
                "ok": False,
                "error": "approval_required",
                "message": "pass approve=true to execute this approved install recipe",
            }
        if not bool(getattr(self.settings, "allow_tool_install", False)):
            return {
                **plan,
                "ok": False,
                "error": "tool_install_disabled",
                "message": "set CTF_HUNTER_ALLOW_TOOL_INSTALL=true to allow approved installs",
            }
        with self._install_lock:
            result = self._run_install(argv, timeout=max(10, min(int(timeout), 1800)))
            verified = False
            recheck: dict[str, Any] = {}
            if result.get("exit_code") == 0:
                # Invalidate inventory cache and re-probe.
                self._cache = None
                try:
                    self._cache_path.unlink(missing_ok=True)
                except OSError:
                    pass
                recheck = self.check_tool(name, force=True)
                verified = bool(recheck.get("available"))
            record = {
                "tool": name,
                "normalized": check.get("normalized", name),
                "manager": manager,
                "package": package,
                "argv": argv,
                "exit_code": result.get("exit_code"),
                "verified": verified,
                "path": recheck.get("path", ""),
                "version": recheck.get("version", ""),
                "duration_ms": result.get("duration_ms", 0),
                "installed_at": datetime.now(timezone.utc).isoformat(),
            }
            if verified:
                try:
                    history: list[dict[str, Any]] = []
                    if self._installed_log_path.is_file():
                        history = json.loads(self._installed_log_path.read_text(encoding="utf-8"))
                    if not isinstance(history, list):
                        history = []
                    history.append(record)
                    self._installed_log_path.parent.mkdir(parents=True, exist_ok=True)
                    self._installed_log_path.write_text(
                        json.dumps(history[-200:], indent=2, ensure_ascii=False), encoding="utf-8"
                    )
                except (OSError, ValueError):
                    pass
            return {
                **plan,
                "ok": bool(result.get("exit_code") == 0 and verified),
                "exit_code": result.get("exit_code"),
                "stdout_tail": result.get("stdout", ""),
                "stderr_tail": result.get("stderr", ""),
                "duration_ms": result.get("duration_ms", 0),
                "available": verified,
                "verified": verified,
                "path": recheck.get("path", ""),
                "version": recheck.get("version", ""),
                "recorded": verified,
                "error": (
                    ""
                    if result.get("exit_code") == 0 and verified
                    else "install_failed"
                    if result.get("exit_code") != 0
                    else "verification_failed"
                ),
            }

    def missing_for_tools(self, tools: list[str], *, force: bool = False) -> list[dict[str, Any]]:
        """Return details only for requested tools that are not available."""
        inventory = self.inventory(force=force)
        entries = {item["name"]: item for item in inventory["tools"]}
        missing: list[dict[str, Any]] = []
        for raw in tools or []:
            name = str(raw or "").strip()
            if not name:
                continue
            normalized = _normalize_tool(name)
            entry = self._lookup_entry(entries, name)
            available = bool(entry.get("available")) if entry else bool(shutil.which(name))
            if available:
                continue
            detail = self.alternatives_for(name)
            missing.append({
                "tool": name,
                "normalized": normalized or name,
                "available_alternatives": [
                    item["name"] for item in detail["alternatives"] if item.get("available")
                ],
                "alternatives": detail["alternatives"],
                "guidance": detail.get("guidance", ""),
            })
        return missing


# ---------------------------------------------------------------- resources
def _memory_mb() -> tuple[int, int]:
    total = available = 0
    try:
        for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            if line.startswith("MemTotal:"):
                total = int(line.split()[1]) // 1024
            elif line.startswith("MemAvailable:"):
                available = int(line.split()[1]) // 1024
    except (OSError, ValueError, IndexError):
        pass
    return total, available


def resource_snapshot(settings: Settings, db: Database | None = None) -> dict[str, Any]:
    total_mb, available_mb = _memory_mb()
    data_path = Path(settings.data_dir)
    try:
        data_path.mkdir(parents=True, exist_ok=True)
        usage = shutil.disk_usage(data_path)
        disk = {
            "path": str(data_path),
            "total_mb": round(usage.total / (1024 * 1024), 1),
            "free_mb": round(usage.free / (1024 * 1024), 1),
            "used_percent": round((usage.used / usage.total) * 100, 1) if usage.total else 0.0,
        }
    except OSError:
        disk = {"path": str(data_path), "total_mb": 0.0, "free_mb": 0.0, "used_percent": 0.0}
    try:
        load = [round(value, 2) for value in os.getloadavg()]
    except (OSError, AttributeError):
        load = []
    active_runs = 0
    if db is not None:
        try:
            with db.connect() as conn:
                row = conn.execute(
                    "SELECT COUNT(*) AS n FROM runs WHERE status = 'running'"
                ).fetchone()
                active_runs = int(row["n"] or 0) if row else 0
        except Exception:  # noqa: BLE001
            active_runs = 0
    return {
        "cpu_count": os.cpu_count() or 1,
        "load_average": load,
        "memory_total_mb": total_mb,
        "memory_available_mb": available_mb,
        "disk": disk,
        "active_runs": active_runs,
        "docker_binary": shutil.which("docker") or "",
        "network_default": bool(settings.allow_network),
        "execution_default": bool(settings.enable_execution),
    }


def recommended_budget(
    classification: dict[str, Any] | None = None,
    *,
    attachments: list[dict[str, Any]] | None = None,
    artifact_count: int = 0,
    resources: dict[str, Any] | None = None,
    settings: Settings | None = None,
) -> dict[str, Any]:
    classification = classification or {}
    complexity = str(classification.get("complexity") or "medium").lower()
    base = {
        "easy": (12, 300),
        "medium": (30, 600),
        "hard": (48, 1200),
        "expert": (64, 1800),
    }.get(complexity, (30, 600))
    max_techniques, time_budget = base
    attachment_count = len(attachments or [])
    scale = max(attachment_count, int(artifact_count or 0))
    rationale = [f"complexity={complexity}: base {max_techniques} techniques / {time_budget}s"]
    if scale > 6:
        bump = min(24, scale // 3)
        max_techniques += bump
        time_budget += min(900, bump * 20)
        rationale.append(f"{scale} artifacts: +{bump} techniques, +{min(900, bump * 20)}s")
    resources = resources or {}
    cpus = max(1, int(resources.get("cpu_count") or os.cpu_count() or 1))
    available_mb = int(resources.get("memory_available_mb") or 0)
    parallel = min(4, max(1, cpus // 2))
    if available_mb:
        if available_mb < 1024:
            parallel = 1
            rationale.append(f"low memory ({available_mb} MB available): parallel=1")
        elif available_mb < 2048:
            parallel = min(parallel, 2)
            rationale.append(f"moderate memory ({available_mb} MB available): parallel<=2")
    if settings is not None:
        parallel = min(parallel, max(1, int(settings.max_parallel)))
        max_techniques = min(max_techniques, max(1, int(settings.max_techniques) * 3))
        time_budget = min(time_budget, max(10, int(settings.time_budget_seconds) * 3))
    disk_free = int((resources.get("disk") or {}).get("free_mb") or 0)
    if disk_free and disk_free < 512:
        rationale.append(f"low disk space ({disk_free} MB free): reduce extraction/parallel depth")
        parallel = min(parallel, 1)
    return {
        "complexity": complexity,
        "max_techniques": int(max_techniques),
        "time_budget_seconds": int(time_budget),
        "max_parallel": int(max(1, parallel)),
        "allow_network": False,
        "allow_execution": False,
        "stop_on_strong_candidate": True,
        "rationale": rationale,
        "resources": {
            key: resources.get(key)
            for key in ("cpu_count", "memory_available_mb", "disk", "active_runs")
            if key in resources
        },
    }
