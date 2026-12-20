"""Import public CTF write-ups and technique handbooks as reusable playbooks.

The importer is deliberately conservative:

* it only derives methodology from a source; it does not copy the article;
* every record keeps the repository, file path, commit, author and license;
* commands are only kept when the source actually shows them;
* actual flags, credentials and private keys are redacted;
* records start as ``imported`` and cannot become ``verified`` without an
  independent reproduction note.

Two extraction modes are supported:

``writeup``
    One challenge write-up becomes one playbook. Sections become phases and
    fenced commands become executable steps.

``technique``
    A handbook section (for example an H2 in a CTF skill file) becomes one
    technique playbook. This is used for repositories such as
    ``ljagiello/ctf-skills`` that contain methodology rather than challenge
    reports.
"""

from __future__ import annotations

import ast
import copy
import fnmatch
import hashlib
import json
import logging
import re
import shutil
import subprocess
import tempfile
import textwrap
import time
import urllib.error
import urllib.request
import warnings
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import unquote, urlparse

from .documents import (
    DEFAULT_MAX_PAGES,
    DocumentError,
    ExtractedDocument,
    detect_document_format,
    download_document,
    extract_document,
    safe_source_url,
)
from .playbooks import (
    EXTERNAL_CATEGORIES,
    PlaybookError,
    PlaybookStore,
    make_technique_id,
    normalize_category,
    playbook_fingerprint,
    redact_flag_tokens,
    redact_flags,
)

INGESTION_VERSION = "3"

LOG = logging.getLogger(__name__)

_EXTERNAL_TO_INTERNAL = {
    "crypto": "crypto",
    "forensics": "forensics",
    "steganography": "stego",
    "web_exploitation": "web",
    "reverse_engineering": "reverse",
    "binary_exploitation": "pwn",
    "osint": "osint",
    "miscellaneous": "misc",
}

_PATH_CATEGORY = {
    "pwn": "binary_exploitation",
    "binary": "binary_exploitation",
    "binary-exploitation": "binary_exploitation",
    "exploit": "binary_exploitation",
    "exploitation": "binary_exploitation",
    "web": "web_exploitation",
    "web-exploitation": "web_exploitation",
    "crypto": "crypto",
    "cryptography": "crypto",
    "reverse": "reverse_engineering",
    "rev": "reverse_engineering",
    "reversing": "reverse_engineering",
    "reverse-engineering": "reverse_engineering",
    "re": "reverse_engineering",
    "forensics": "forensics",
    "forensic": "forensics",
    "dfir": "forensics",
    "network": "forensics",
    "pcap": "forensics",
    "stego": "steganography",
    "steganography": "steganography",
    "osint": "osint",
    "misc": "miscellaneous",
    "miscellaneous": "miscellaneous",
    "hardware": "miscellaneous",
    "iot": "miscellaneous",
    "ai": "miscellaneous",
    "ai-ml": "miscellaneous",
    "llm": "miscellaneous",
    "malware": "forensics",
    "cloud": "miscellaneous",
    "ics": "miscellaneous",
    "ics-scada": "miscellaneous",
    "blockchain": "miscellaneous",
    "blockchain-web3": "miscellaneous",
    "web3": "miscellaneous",
    "mobile": "miscellaneous",
    "hardware-iot": "miscellaneous",
    "network-pcap": "forensics",
    "misc": "miscellaneous",
}

_CATEGORY_WORDS = {
    "cryptography": "crypto",
    "crypto": "crypto",
    "web exploitation": "web_exploitation",
    "web": "web_exploitation",
    "reverse engineering": "reverse_engineering",
    "reversing": "reverse_engineering",
    "binary exploitation": "binary_exploitation",
    "pwn": "binary_exploitation",
    "digital forensics": "forensics",
    "forensics": "forensics",
    "steganography": "steganography",
    "stego": "steganography",
    "osint": "osint",
    "miscellaneous": "miscellaneous",
    "misc": "miscellaneous",
}

_TEXT_CATEGORY_SIGNALS: dict[str, tuple[str, ...]] = {
    "web_exploitation": (
        "sql injection", "sqli", "cross-site scripting", "cross site scripting",
        "xss", "ssrf", "server-side request forgery", "local file inclusion",
        "lfi", "rfi", "file upload", "command injection", "authentication bypass",
        "login bypass", "deserialization", "json web token", "jwt", "xxe",
        "csrf", "idor", "path traversal",
    ),
    "crypto": (
        "rsa", "aes", "ciphertext", "plaintext", "modulus", "public exponent",
        "private exponent", "elliptic curve", "ecdsa", "diffie-hellman",
        "padding oracle", "lattice", "repeating-key", "xor", "prng",
    ),
    "forensics": (
        "pcap", "packet capture", "wireshark", "tshark", "memory dump",
        "volatility", "disk image", "autopsy", "event log", "syslog",
        "registry", "prefetch", "mft",
    ),
    "steganography": (
        "steganography", "least significant bit", "lsb", "steghide", "zsteg",
        "spectrogram", "exiftool", "png chunk", "stegsolve",
    ),
    "reverse_engineering": (
        "ghidra", "ida pro", "decompiler", "decompile", "disassembler",
        "radare2", "x64dbg", "objdump",
    ),
    "binary_exploitation": (
        "buffer overflow", "use after free", "heap overflow", "ret2libc",
        "rop chain", "format string", "stack canary", "seccomp", "shellcode",
    ),
    "osint": (
        "osint", "whois", "dns records", "subdomain", "social media",
        "geolocation", "username enumeration",
    ),
}


def _category_signal(text: str) -> str:
    lowered = (text or "").lower()
    scores: dict[str, int] = {}
    for category, phrases in _TEXT_CATEGORY_SIGNALS.items():
        score = 0
        for phrase in phrases:
            pattern = r"(?<![a-z0-9])" + re.escape(phrase) + r"(?![a-z0-9])"
            score += len(re.findall(pattern, lowered))
        if score:
            scores[category] = score
    if not scores:
        return ""
    best = max(scores, key=lambda item: scores[item])
    if scores[best] >= 2 or best in {"web_exploitation", "crypto"} and scores[best] >= 1:
        return best
    return ""


_SUBCATEGORY_PATTERNS: list[tuple[str, str]] = [
    ("web_exploitation", r"\bsql injection|\bsqli\b|\bunion select\b"),
    ("web_exploitation", r"\bxss\b|cross[- ]site scripting|stored xss|reflected xss"),
    ("web_exploitation", r"\bssrf\b|server[- ]side request forgery"),
    ("web_exploitation", r"\blfi\b|local file inclusion"),
    ("web_exploitation", r"\brfi\b|remote file inclusion"),
    ("web_exploitation", r"file upload|upload form|multipart/form-data"),
    ("web_exploitation", r"\bidor\b|insecure direct object"),
    ("web_exploitation", r"path traversal|directory traversal|\.\./"),
    ("web_exploitation", r"command injection|os command"),
    ("web_exploitation", r"authentication bypass|auth bypass|login bypass"),
    ("web_exploitation", r"deseriali[sz]ation|unserialize"),
    ("web_exploitation", r"\bjwt\b|json web token"),
    ("web_exploitation", r"\bxxe\b|xml external entity"),
    ("web_exploitation", r"\bcsrf\b|cross[- ]site request forgery"),
    ("web_exploitation", r"prototype pollution|type juggling"),
    ("crypto", r"common modulus|hastad|franklin[- ]reiter|partial key|small private exponent|batch gcd"),
    ("crypto", r"\brsa\b|small public exponent|wiener|coppersmith|boneh"),
    ("crypto", r"\baes\b|block cipher|\bcbc\b|\becb\b|\bgcm\b"),
    ("crypto", r"\bxor\b|repeating[- ]key"),
    ("crypto", r"hash crack|hashcat|john the ripper|md5|sha1"),
    ("crypto", r"caesar|vigen[eè]re|substitution cipher|classical cipher"),
    ("crypto", r"elliptic curve|\becc\b|\becdsa\b"),
    ("crypto", r"padding oracle|bleichenbacher|manger"),
    ("crypto", r"\bprng\b|mersenne|random seed|lcg\b"),
    ("crypto", r"diffie[- ]hellman|\bdh\b"),
    ("crypto", r"lattice|\blwe\b|coppersmith"),
    ("forensics", r"memory dump|memory forensics|volatility|mimikatz"),
    ("forensics", r"disk image|disk forensics|autopsy|sleuth kit|photorec"),
    ("forensics", r"pcap|packet capture|network forensics|wireshark|tshark"),
    ("forensics", r"log analysis|event log|syslog|auth\.log"),
    ("forensics", r"malware|remnux|reverse engineer.*sample"),
    ("forensics", r"file recovery|carving|deleted file"),
    ("forensics", r"registry|usb artifact|prefetch|shimcache"),
    ("steganography", r"lsb|least significant bit|zsteg|stegsolve"),
    ("steganography", r"audio stego|spectrogram|sonic visuali[sz]er|wav"),
    ("steganography", r"video stego|frame extraction|ffmpeg"),
    ("steganography", r"exiftool|metadata|png chunk|jpeg comment"),
    ("steganography", r"steghide|outguess|binwalk"),
    ("reverse_engineering", r"ghidra|ida pro|decompil|disassembl"),
    ("reverse_engineering", r"dynamic analysis|gdb|ltrace|strace|x64dbg"),
    ("reverse_engineering", r"binary patch|patch.*binary|nop(?:ped|ping)?"),
    ("reverse_engineering", r"obfusc|packed|upx|anti[- ]debug"),
    ("reverse_engineering", r"android|apk|jadx|frida"),
    ("reverse_engineering", r"python bytecode|pyc|uncompyle|decompyle"),
    ("binary_exploitation", r"buffer overflow|stack overflow|eip|rip control"),
    ("binary_exploitation", r"ret2libc|return[- ]to[- ]libc"),
    ("binary_exploitation", r"\brop\b|return[- ]oriented"),
    ("binary_exploitation", r"format string|%p|%n"),
    ("binary_exploitation", r"heap exploit|use[- ]after[- ]free|uaf|tcache"),
    ("binary_exploitation", r"shellcode|nop sled"),
    ("binary_exploitation", r"stack canary|checksec|aslr|pie"),
    ("osint", r"username|sherlock|whatsmyname"),
    ("osint", r"domain|whois|dns|subdomain"),
    ("osint", r"image osint|reverse image|geolocat|exif"),
    ("osint", r"social media|twitter|instagram|linkedin"),
    ("osint", r"metadata|email address"),
    ("miscellaneous", r"prompt injection|jailbreak|llm"),
    ("miscellaneous", r"encoding|base64|base32|hex|rot13"),
    ("miscellaneous", r"esolang|brainfuck|regex|programming"),
    ("miscellaneous", r"networking|subnet|routing|dns"),
]

_TOOL_PATTERNS = {
    "nmap": r"\bnmap\b",
    "gobuster": r"\bgobuster\b",
    "ffuf": r"\bffuf\b",
    "feroxbuster": r"\bferoxbuster\b",
    "dirb": r"\bdirb\b",
    "nikto": r"\bnikto\b",
    "burpsuite": r"\bburp(?:suite)?\b",
    "sqlmap": r"\bsqlmap\b",
    "curl": r"\bcurl\b",
    "wget": r"\bwget\b",
    "netcat": r"\bnc\b|\bnetcat\b",
    "socat": r"\bsocat\b",
    "python": r"\bpython3?\b",
    "pwntools": r"\bpwntools\b|\bfrom pwn\b|\bimport pwn\b",
    "gdb": r"\bgdb\b|\bpwndbg\b|\bgef\b",
    "checksec": r"\bchecksec\b",
    "objdump": r"\bobjdump\b",
    "strings": r"\bstrings\b",
    "file": r"\bfile\b",
    "binwalk": r"\bbinwalk\b",
    "exiftool": r"\bexiftool\b",
    "steghide": r"\bsteghide\b",
    "zsteg": r"\bzsteg\b",
    "foremost": r"\bforemost\b",
    "volatility": r"\bvolatility[23]?\b|\bvol\.py\b",
    "wireshark": r"\bwireshark\b",
    "tshark": r"\btshark\b",
    "tcpdump": r"\btcpdump\b",
    "hashcat": r"\bhashcat\b",
    "john": r"\bjohn\b",
    "hydra": r"\bhydra\b",
    "openssl": r"\bopenssl\b",
    "cyberchef": r"\bcyberchef\b",
    "dcode": r"\bdcode\b",
    "ghidra": r"\bghidra\b",
    "ida": r"\bida pro\b|\bida64\b|\bida32\b",
    "radare2": r"\bradare2\b|\br2\b",
    "x64dbg": r"\bx64dbg\b",
    "ltrace": r"\bltrace\b",
    "strace": r"\bstrace\b",
    "photorec": r"\bphotorec\b",
    "autopsy": r"\bautopsy\b",
    "sleuthkit": r"\bsleuth ?kit\b",
    "git": r"\bgit\b",
    "docker": r"\bdocker\b",
    "smbclient": r"\bsmbclient\b",
    "crackmapexec": r"\bcrackmapexec\b|\bnxc\b",
    "impacket": r"\bimpacket\b",
    "bloodhound": r"\bbloodhound\b",
    "responder": r"\bresponder\b",
    "evil-winrm": r"\bevil-winrm\b",
    "subfinder": r"\bsubfinder\b",
    "amass": r"\bamass\b",
    "whois": r"\bwhois\b",
    "dig": r"\bdig\b",
    "nslookup": r"\bnslookup\b",
    "sherlock": r"\bsherlock\b",
    "holehe": r"\bholehe\b",
    "theharvester": r"\btheharvester\b",
    "pngcheck": r"\bpngcheck\b",
    "qpdf": r"\bqpdf\b",
    "pdfinfo": r"\bpdfinfo\b",
    "audacity": r"\baudacity\b",
    "sonic-visualiser": r"\bsonic visuali[sz]er\b",
    "jadx": r"\bjadx\b",
    "frida": r"\bfrida\b",
    "uncompyle6": r"\buncompyle6\b|\bdecompyle3\b",
    "gmpy2": r"\bgmpy2\b",
    "pycryptodome": r"\bfrom Crypto\b|\bimport Crypto\b",
    "z3": r"\bz3\b|\bz3-solver\b",
    "sage": r"\bsage(math)?\b",
    "fpylll": r"\bfpylll\b",
}

_TECHNOLOGIES = {
    "PHP": r"\bphp\b",
    "MySQL": r"\bmysql\b",
    "MariaDB": r"\bmariadb\b",
    "PostgreSQL": r"\bpostgres(?:ql)?\b",
    "SQLite": r"\bsqlite\b",
    "Node.js": r"\bnode(?:\.js)?\b",
    "Express": r"\bexpress(?:\.js)?\b",
    "Python": r"\bpython3?\b",
    "Flask": r"\bflask\b",
    "Django": r"\bdjango\b",
    "Ruby": r"\bruby\b",
    "Rails": r"\brails\b",
    "Java": r"\bjava\b",
    "Spring": r"\bspring\b",
    "Tomcat": r"\btomcat\b",
    "Apache": r"\bapache\b",
    "nginx": r"\bnginx\b",
    "WordPress": r"\bwordpress\b",
    "Joomla": r"\bjoomla\b",
    "Drupal": r"\bdrupal\b",
    ".NET": r"\b\.net\b|\basp\.net\b",
    "Go": r"\bgolang\b",
    "Rust": r"\brust\b",
    "React": r"\breact\b",
    "Angular": r"\bangular\b",
    "Vue": r"\bvue(?:\.js)?\b",
    "Redis": r"\bredis\b",
    "Docker": r"\bdocker\b",
    "Kubernetes": r"\bkubernetes\b|\bk8s\b",
    "AWS": r"\baws\b|\bs3 bucket\b",
    "Git": r"\bgit\b",
    "RabbitMQ": r"\brabbitmq\b",
    "Nodemailer": r"\bnodemailer\b",
    "fontTools": r"\bfonttools\b",
    "setuptools": r"\bsetuptools\b",
    "SMB": r"\bsmb\b",
    "LDAP": r"\bldap\b",
    "Kerberos": r"\bkerberos\b",
}

_SERVICE_PATTERNS = {
    "http": r"\bhttp\b",
    "https": r"\bhttps\b",
    "ssh": r"\bssh\b",
    "ftp": r"\bftp\b",
    "smtp": r"\bsmtp\b",
    "smb": r"\bsmb\b",
    "dns": r"\bdns\b",
    "mysql": r"\bmysql\b",
    "postgresql": r"\bpostgres(?:ql)?\b",
    "redis": r"\bredis\b",
    "mongodb": r"\bmongodb\b",
    "rdp": r"\brdp\b",
    "ldap": r"\bldap\b",
    "kerberos": r"\bkerberos\b",
    "snmp": r"\bsnmp\b",
    "nfs": r"\bnfs\b",
    "telnet": r"\btelnet\b",
    "amqp": r"\bamqp\b",
    "docker": r"\bdocker\b",
}

_PHASE_PATTERNS: list[tuple[str, str]] = [
    (r"privilege|privesc|escalat|getting root|root shell|become root|sudo|suid", "privilege_escalation"),
    (r"lateral|pivot", "lateral_movement"),
    (r"flag|user\.txt|root\.txt|capture the flag", "flag_recovery"),
    (r"exploit|foothold|attack|inject|upload|bypass|initial access|rce|shell", "exploitation"),
    (r"solution|solve|walkthrough|decod|decrypt|recover|risoluzione|soluzione|résolution|lösung|solución", "exploitation"),
    (r"recon|scan|discover|footprint|information gathering", "recon"),
    (r"enumerat|enum\b|directory bust|content discovery", "enumeration"),
    (r"analys|inspect|review|investigat|identify|examine|understand|static|dynamic", "analysis"),
    (r"exfil|dump|extract|recover", "exfiltration"),
    (r"cleanup|cover tracks|persistence", "post_exploitation"),
]

_NON_SOLUTION_SECTIONS = {
    "description",
    "challenge",
    "challenge description",
    "challenge info",
    "room info",
    "overview",
    "summary",
    "concept glossary",
    "table of contents",
    "objective",
    "setup",
    "hint",
    "hints",
    "references",
    "contents",
    "sommario",
    "indice",
    "indice delle figure",
    "bibliografia",
}

_COMMAND_RE = re.compile(
    r"^(?:sudo\s+)?(?:\./|/[\w./-]+|"
    r"nmap|gobuster|ffuf|feroxbuster|dirb|nikto|sqlmap|curl|wget|nc|netcat|socat|"
    r"python3?|pip3?|gdb|pwndbg|checksec|objdump|readelf|strings|file|binwalk|exiftool|"
    r"steghide|zsteg|foremost|volatility|vol\.py|wireshark|tshark|tcpdump|hashcat|john|"
    r"hydra|openssl|ghidra|radare2|r2|x64dbg|ltrace|strace|photorec|git|docker|"
    r"smbclient|crackmapexec|nxc|impacket|bloodhound|evil-winrm|subfinder|amass|"
    r"whois|dig|nslookup|sherlock|holehe|theharvester|pngcheck|qpdf|pdfinfo|"
    r"jadx|frida|java|node|npm|make|gcc|clang|cat|ls|find|grep|awk|sed|echo|chmod|"
    r"export|cd|cp|mv|rm|tar|unzip|7z|ssh|scp|mysql|psql|redis-cli)\b",
    re.IGNORECASE,
)
_OUTPUT_RE = re.compile(
    r"(?:^|\n)\s*(?:\d{1,5}/tcp\s+open|uid=\d+|gid=\d+|root:|drwx|"
    r"HTTP/\d\.\d\s+\d{3}|\S+\s+\(Status:\s*\d{3}\)|"
    r"[0-9a-f]{16,}\s*$|\{.*\}|\[.*\])",
    re.IGNORECASE,
)
_SECRET_RE = re.compile(
    r"(?i)\b(password|passwd|pwd|secret|token|api[_-]?key|private[_-]?key)"
    r"(\s*[:=]\s*)([\"']?)([^\s\"'`,;]{5,})"
)
_TOKEN_RE = re.compile(
    r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|"
    r"xox[baprs]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9]{20,})\b"
)
_FLAG_SHAPE_RE = re.compile(
    r'(?i)\b[A-Za-z0-9][A-Za-z0-9_]{1,24}\{[^}\n"\',]{4,300}\}'
)
_PREREQ_HEADING_RE = re.compile(
    r"(?i)\b(?:prereqs?|prerequisites?|requirements?|dependencies?|"
    r"before you (?:start|begin)|tools? (?:needed|required|used)|setup|environment)\b"
)
_INSTALL_COMMAND_RE = re.compile(
    r"(?i)^\s*(?:sudo\s+)?(?:pip3?|python3?\s+-m\s+pip|apt(?:-get)?|"
    r"go|gem|cargo|npm|yarn|brew)\s+(?:install|get|add)\b"
)
_PLACEHOLDER_FLAG_RE = re.compile(
    r"(?i)(?:PREFIX|EXAMPLE|PLACEHOLDER)\{[a-z0-9_]{1,120}\}"
)
_PRIVATE_KEY_RE = re.compile(
    r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----.*?"
    r"-----END (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",
    re.DOTALL,
)
_IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
_LINK_RE = re.compile(r"!?\[([^\]]*)\]\(([^)]+)\)")
_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]+\)")
_HTML_RE = re.compile(r"<[^>]+>")
_FRONTMATTER_RE = re.compile(r"\A---\s*\n.*?\n---\s*\n", re.DOTALL)
_HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*#*\s*$")
_FENCE_RE = re.compile(r"^```([\w+.-]*)\s*$")
_ANCHOR_RE = re.compile(r"[^a-z0-9 -]")

_SKIP_DIRS = {
    ".git",
    ".github",
    ".opencode",
    "node_modules",
    "vendor",
    "assets",
    "static",
    "screenshots",
    "images",
    "img",
    "site",
    "_site",
    "_includes",
    "evals",
    "templates",
    "lib",
    "libs",
    "forge-std",
    "dependencies",
    "third_party",
    "third-party",
    "external",
    "tests",
    "test",
    "__pycache__",
}
_SKIP_NAMES = {
    "license",
    "license.md",
    "copying",
    "changelog.md",
    "contributing.md",
    "code_of_conduct.md",
    "security.md",
    "template.md",
    "templates.md",
    "skill.md",
    "readme.md",
}
_WRITEUP_MARKERS = re.compile(
    r"(?im)^#{2,4}\s*(?:\d+(?:\.\d+)*[.)]?\s+)?(?:solution|walkthrough|exploitation|attack plan|attack path|"
    r"foothold|exploration|finding|doing|step\s+\d+|recon(?:naissance)?|"
    r"ghidra|ida|x64dbg|radare2|static analysis|dynamic analysis|reverse engineering|"
    r"enumeration|analysis|privilege escalation|getting root|flag|lessons learned|summary|"
    r"risoluzione|soluzione|résolution|resolución|lösung|solución|write-?up)\b"
)
_INDEX_WORDS = re.compile(
    r"(?i)^(?:awesome|resources?|index|write-?ups?|ctf write-?ups?|"
    r"table of contents|learning path|tooling|cheat ?sheets?)\b"
)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _slug(value: str, limit: int = 120) -> str:
    value = re.sub(r"[^a-z0-9]+", "-", (value or "").lower()).strip("-")
    return value[:limit] or "playbook"


def _anchor(value: str) -> str:
    value = re.sub(r"[^\w\s-]", "", (value or "").lower())
    return re.sub(r"[\s_]+", "-", value).strip("-")


def _as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value] if value.strip() else []
    if isinstance(value, (list, tuple, set)):
        return [str(item).strip() for item in value if str(item).strip()]
    return [str(value)]


def _unique(values: Iterable[str], limit: int = 20) -> list[str]:
    seen: set[str] = set()
    output: list[str] = []
    for value in values:
        cleaned = re.sub(r"\s+", " ", str(value)).strip(" \t-*`")
        key = cleaned.lower()
        if not cleaned or key in seen:
            continue
        seen.add(key)
        output.append(cleaned)
        if len(output) >= limit:
            break
    return output


def _strip_markdown(value: str) -> str:
    value = _IMAGE_RE.sub("", value or "")
    value = _LINK_RE.sub(lambda match: match.group(1) or match.group(2), value)
    value = _HTML_RE.sub("", value)
    value = value.replace("**", "").replace("__", "").replace("`", "")
    value = re.sub(r"^[\s>*\-+|#]+", "", value, flags=re.MULTILINE)
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def _clean_title(value: str) -> str:
    value = _strip_markdown(value)
    value = re.sub(r"^\[[^\]]+\]\s*", "", value)
    value = re.sub(r":[a-z0-9_+-]+:", "", value, flags=re.IGNORECASE)
    value = re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]", "", value)
    value = value.lstrip()
    value = re.sub(
        r"(?i)^(?:tryhackme|hack\s*the\s*box|htb|thm)\s*[—:-]\s*",
        "",
        value,
    )
    value = re.sub(r"(?i)\s*[-—]\s*(?:tryhackme|hack\s*the\s*box|htb|thm)\s*$", "", value)
    value = re.sub(r"^[\W_]+", "", value, flags=re.UNICODE)
    value = re.sub(r"[\s*_`]+", " ", value)
    return value.strip(" -—:")


def _clean_paragraph(value: str) -> str:
    lines = []
    for line in (value or "").splitlines():
        stripped = line.strip()
        if not stripped:
            if lines and lines[-1] != "":
                lines.append("")
            continue
        if stripped.startswith(("![", "|", "---", "___", "<!--", "[](ctf=")):
            continue
        if stripped.startswith("```"):
            continue
        lines.append(stripped)
    text = "\n".join(lines)
    text = _strip_markdown(text)
    return re.sub(r"\s+", " ", text).strip()


def sanitize_text(value: str, *, commands: bool = False) -> str:
    """Redact flags, credentials and challenge-specific IP addresses."""
    value = value or ""
    # Protect previously inserted redaction markers so sanitizing an already
    # sanitized record is idempotent (the markers look like HTML tags).
    protected: dict[str, str] = {}

    def protect_marker(match: re.Match[str]) -> str:
        key = f"\x00REDACTION{len(protected)}\x00"
        protected[key] = match.group(0)
        return key

    value = re.sub(r"<REDACTED_[A-Z_]+>", protect_marker, value)
    # Strip markup before inserting redaction markers, otherwise the marker
    # itself would look like an HTML tag and be removed.
    value = _IMAGE_RE.sub("", value)
    value = _HTML_RE.sub("", value)
    value = _PRIVATE_KEY_RE.sub("<REDACTED_PRIVATE_KEY>", value)
    value = _TOKEN_RE.sub("<REDACTED_TOKEN>", value)
    value = _SECRET_RE.sub(
        lambda match: f"{match.group(1)}{match.group(2)}<REDACTED_SECRET>", value
    )
    value = redact_flags(value)

    def replace_ip(match: re.Match[str]) -> str:
        ip = match.group(0)
        if ip in {"127.0.0.1", "0.0.0.0", "255.255.255.255"}:
            return ip
        return "{target_ip}"

    value = _IPV4_RE.sub(replace_ip, value)
    value = re.sub(r"\n{3,}", "\n\n", value)
    for key, marker in protected.items():
        value = value.replace(key, marker)
    return value.strip()


def _github_slug(remote: str) -> tuple[str, str]:
    remote = (remote or "").strip()
    if remote.startswith("git@github.com:"):
        remote = "https://github.com/" + remote.split(":", 1)[1]
    if remote.endswith(".git"):
        remote = remote[:-4]
    parsed = urlparse(remote)
    parts = [part for part in parsed.path.split("/") if part]
    if parsed.hostname in {"github.com", "www.github.com"} and len(parts) >= 2:
        return parts[0], parts[1]
    return "", ""


def _run_git(path: Path, *args: str) -> str:
    try:
        result = subprocess.run(
            ["git", "-C", str(path), *args],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        return result.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


@dataclass
class CodeBlock:
    language: str
    content: str
    start: int
    end: int


@dataclass
class Section:
    level: int
    title: str
    start: int
    end: int
    lines: list[str]
    code_blocks: list[CodeBlock] = field(default_factory=list)

    @property
    def text(self) -> str:
        return "\n".join(self.lines)

    @property
    def paragraphs(self) -> list[str]:
        chunks: list[str] = []
        current: list[str] = []
        block_lines: set[int] = set()
        for block in self.code_blocks:
            # Section.lines starts one line after the heading.
            start = max(0, block.start - self.start - 1)
            end = max(start, block.end - self.start)
            block_lines.update(range(start, end + 1))
        for index, line in enumerate(self.lines):
            if index in block_lines:
                continue
            if line.strip():
                current.append(line)
            elif current:
                chunks.append("\n".join(current))
                current = []
        if current:
            chunks.append("\n".join(current))
        return [text for text in (_clean_paragraph(chunk) for chunk in chunks) if text]

    def paragraph_text(self, limit: int = 700) -> str:
        return " ".join(self.paragraphs)[:limit].strip()


@dataclass
class ParsedDocument:
    path: Path
    text: str
    lines: list[str]
    sections: list[Section]
    code_blocks: list[CodeBlock]
    frontmatter: dict[str, str]
    page_map: dict[int, int] = field(default_factory=dict)
    section_anchors: dict[int, str] = field(default_factory=dict)

    def section(self, *names: str) -> Section | None:
        wanted = {name.lower() for name in names}
        for section in self.sections:
            title = section.title.lower().strip()
            if title in wanted:
                return section
        for section in self.sections:
            title = section.title.lower().strip()
            if any(name in title for name in wanted):
                return section
        return None

    def first_h1(self) -> str:
        for section in self.sections:
            if section.level == 1 and section.title:
                return section.title
        return ""


@dataclass
class RepoInfo:
    root: Path
    owner: str
    name: str
    repository: str
    remote: str
    commit: str
    license: str
    author: str
    usage_note: str

    @property
    def slug(self) -> str:
        base = self.repository or self.root.name
        return _slug(base.replace("/", "-"))


def parse_markdown(path: Path, text: str | None = None) -> ParsedDocument:
    if text is None:
        text = path.read_text(encoding="utf-8", errors="replace")
    text = text.replace("\r\n", "\n").replace("\r", "\n").lstrip("\ufeff")
    frontmatter: dict[str, str] = {}
    raw = text
    match = _FRONTMATTER_RE.match(raw)
    if match:
        for line in match.group(0).splitlines()[1:-1]:
            if ":" in line:
                key, value = line.split(":", 1)
                frontmatter[key.strip().lower()] = value.strip().strip("\"'")
        raw = raw[match.end() :]
    lines = raw.split("\n")

    code_blocks: list[CodeBlock] = []
    in_code = False
    fence = ""
    start = 0
    language = ""
    content: list[str] = []
    for index, line in enumerate(lines):
        if not in_code:
            fence_match = _FENCE_RE.match(line)
            if fence_match:
                in_code = True
                fence = "```"
                language = fence_match.group(1).lower()
                start = index
                content = []
            continue
        if line.strip().startswith(fence):
            code_blocks.append(
                CodeBlock(language=language, content="\n".join(content).strip(), start=start, end=index)
            )
            in_code = False
            content = []
            continue
        content.append(line)
    if in_code:
        code_blocks.append(
            CodeBlock(language=language, content="\n".join(content).strip(), start=start, end=len(lines) - 1)
        )

    code_lines: set[int] = set()
    for block in code_blocks:
        code_lines.update(range(block.start, block.end + 1))

    headings: list[tuple[int, int, str]] = []
    for index, line in enumerate(lines):
        if index in code_lines:
            continue
        heading = _HEADING_RE.match(line)
        if heading:
            headings.append((index, len(heading.group(1)), heading.group(2).strip()))

    sections: list[Section] = []
    if not headings or headings[0][0] > 0:
        end = headings[0][0] if headings else len(lines)
        sections.append(Section(0, "Overview", 0, end, lines[:end]))
    for position, (index, level, title) in enumerate(headings):
        end = headings[position + 1][0] if position + 1 < len(headings) else len(lines)
        sections.append(Section(level, title, index, end, lines[index + 1 : end]))
    for section in sections:
        section.code_blocks = [
            block
            for block in code_blocks
            if section.start <= block.start < section.end
        ]
    return ParsedDocument(path, raw, lines, sections, code_blocks, frontmatter)


def _file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _license_for(root: Path) -> str:
    candidates = [
        "LICENSE",
        "LICENSE.md",
        "LICENSE.txt",
        "COPYING",
        "COPYING.md",
        "COPYRIGHT",
    ]
    for name in candidates:
        path = root / name
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")[:4000]
        lowered = text.lower()
        if "cc0" in lowered or "creative commons zero" in lowered:
            return "CC0-1.0"
        if "mit license" in lowered or "permission is hereby granted, free of charge" in lowered:
            return "MIT"
        if "apache license" in lowered:
            return "Apache-2.0"
        if "gnu general public license" in lowered:
            return "GPL"
        if "bsd" in lowered and "redistribution" in lowered:
            return "BSD"
        return "custom/see LICENSE"
    return "not stated"


_GITHUB_FOLDER_RE = re.compile(
    r"^https://github\.com/([^/]+)/([^/]+)/tree/[^/]+(?:/(.+?))?/?$"
)


def split_github_folder_url(value: str) -> tuple[str, str]:
    """Return (repository URL, folder prefix) for a GitHub tree URL."""
    match = _GITHUB_FOLDER_RE.match((value or "").strip())
    if not match:
        return value, ""
    owner, name, folder = match.groups()
    return (
        f"https://github.com/{owner}/{name}",
        unquote(folder or "").strip("/"),
    )


def repo_info(root: Path) -> RepoInfo:
    root = root.expanduser().resolve()
    remote = _run_git(root, "config", "--get", "remote.origin.url")
    owner, name = _github_slug(remote)
    if not owner:
        owner = root.parent.name
        name = root.name
    commit = _run_git(root, "rev-parse", "HEAD")
    license_name = _license_for(root)
    usage_note = (
        "Derived methodology from a public write-up; original prose remains under "
        "the source repository's terms."
        if license_name == "not stated"
        else f"Derived methodology; source repository license: {license_name}."
    )
    return RepoInfo(
        root=root,
        owner=owner,
        name=name,
        repository=f"{owner}/{name}" if owner and name else "",
        remote=remote,
        commit=commit,
        license=license_name,
        author=owner,
        usage_note=usage_note,
    )


def _source_url(repo: RepoInfo, relative: str, *, anchor: str = "") -> str:
    if not repo.repository or "github.com" not in (repo.remote or ""):
        return ""
    commit = repo.commit or "main"
    url = f"https://github.com/{repo.repository}/blob/{commit}/{relative.replace(' ', '%20')}"
    if anchor:
        url += f"#{_anchor(anchor)}"
    return url


def _mirror_metadata(doc: ParsedDocument) -> dict[str, str]:
    """Parse the header used by mirrored-article collections."""
    head = "\n".join(doc.text.splitlines()[:24])
    metadata: dict[str, str] = {}
    source = re.search(r"Original Source:?\**\s*\[[^\]]*\]\(([^)]+)\)", head, re.IGNORECASE)
    if source:
        metadata["original_url"] = source.group(1).strip()
    for key in ("platform", "category", "event", "year", "author"):
        match = re.search(
            rf"(?im)^\s*(?:[-*|]\s*)?(?:\*\*)?{key}(?:\*\*)?\s*:\s*([^|\n]+)",
            head,
        )
        if match:
            value = _strip_markdown(match.group(1)).strip("`* ")
            value = value.split("**")[0].strip()
            if value:
                metadata[key] = value
    return metadata


def _metadata_category(value: str) -> str:
    token = re.sub(r"[^a-z]", "", (value or "").lower())
    mapping = {
        "web": "web_exploitation",
        "crypto": "crypto",
        "cryptography": "crypto",
        "forensics": "forensics",
        "dfir": "forensics",
        "reverse": "reverse_engineering",
        "reversing": "reverse_engineering",
        "pwn": "binary_exploitation",
        "binary": "binary_exploitation",
        "stego": "steganography",
        "steganography": "steganography",
        "osint": "osint",
        "misc": "miscellaneous",
        "general": "miscellaneous",
        "mobile": "miscellaneous",
        "hardware": "miscellaneous",
        "blockchain": "miscellaneous",
        "ai": "miscellaneous",
    }
    return mapping.get(token, "")


def _metadata_line(doc: ParsedDocument) -> dict[str, str]:
    for line in doc.text.splitlines()[:12]:
        match = re.search(r"\[\]\(([^)]*)\)", line)
        if not match:
            continue
        metadata: dict[str, str] = {}
        for part in match.group(1).split(","):
            if "=" in part:
                key, value = part.split("=", 1)
                metadata[key.strip().lower()] = value.strip()
            elif part.strip():
                metadata.setdefault("type", "")
                metadata["type"] = (metadata["type"] + "," + part.strip()).strip(",")
        return metadata
    return {}


def _table_fields(doc: ParsedDocument) -> dict[str, str]:
    fields: dict[str, str] = {}
    for line in doc.text.splitlines()[:120]:
        if not line.strip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        key = _strip_markdown(cells[0]).lower().strip("* ")
        value = _strip_markdown(cells[1])
        if key and value and not set(key) <= {"-", ":"}:
            fields.setdefault(key, value)
    return fields


def _badges(doc: ParsedDocument) -> dict[str, str]:
    badges: dict[str, str] = {}
    for line in doc.text.splitlines()[:40]:
        for alt, url in re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", line):
            decoded = url.replace("%20", " ").replace("%2F", "/")
            for key in ("Platform", "Difficulty", "Category", "OS"):
                match = re.search(rf"{key}-([^&?)]+)", decoded, re.IGNORECASE)
                if match:
                    badges[key.lower()] = _strip_markdown(match.group(1).replace("-", " "))
    return badges


def infer_category(relative: Path, doc: ParsedDocument) -> str:
    metadata = _metadata_line(doc)
    type_value = (metadata.get("type") or "").lower()
    for token in re.split(r"[,\s]+", type_value):
        if token in _PATH_CATEGORY:
            return _PATH_CATEGORY[token]
    mirror_category = _metadata_category(_mirror_metadata(doc).get("category", ""))
    if mirror_category:
        return mirror_category
    if any("stego" in part.lower() for part in relative.parts):
        return "steganography"
    for part in relative.parts:
        key = re.sub(r"[\s_]+", "-", part.lower()).strip("-")
        key = re.sub(r"^\d+-", "", key)
        if key in _PATH_CATEGORY:
            return _PATH_CATEGORY[key]
        if key.startswith("ctf-") and key[4:] in _PATH_CATEGORY:
            return _PATH_CATEGORY[key[4:]]
    lowered_parts = {part.lower() for part in relative.parts}
    if "machines" in lowered_parts:
        # A boot2root machine is a multi-stage box, not only its web foothold.
        return "miscellaneous"
    text_head = doc.text[:6000].lower()
    for phrase, category in _CATEGORY_WORDS.items():
        if re.search(rf"\b{re.escape(phrase)}\b", text_head):
            return category
    # A PDF/HTML write-up often names the vulnerability without a category
    # heading. Require a strong, whole-word signal rather than matching short
    # abbreviations inside unrelated words.
    return _category_signal(doc.text[:20000])


def infer_subcategory(category: str, text: str) -> str:
    lowered = (text or "").lower()
    internal = normalize_category(category)
    for expected, pattern in _SUBCATEGORY_PATTERNS:
        if normalize_category(expected) != internal:
            continue
        if re.search(pattern, lowered, re.IGNORECASE):
            return _subcategory_name(pattern)
    return "general"


def _subcategory_name(pattern: str) -> str:
    mapping = {
        r"\bsql injection|\bsqli\b|\bunion select\b": "sql_injection",
        r"\bxss\b|cross[- ]site scripting|stored xss|reflected xss": "xss",
        r"\bssrf\b|server[- ]side request forgery": "ssrf",
        r"\blfi\b|local file inclusion": "lfi",
        r"\brfi\b|remote file inclusion": "rfi",
        r"file upload|upload form|multipart/form-data": "file_upload",
        r"\bidor\b|insecure direct object": "idor",
        r"path traversal|directory traversal|\.\./": "path_traversal",
        r"command injection|os command": "command_injection",
        r"authentication bypass|auth bypass|login bypass": "authentication_bypass",
        r"deseriali[sz]ation|unserialize": "deserialization",
        r"\bjwt\b|json web token": "jwt",
        r"\bxxe\b|xml external entity": "xxe",
        r"\bcsrf\b|cross[- ]site request forgery": "csrf",
        r"prototype pollution|type juggling": "prototype_pollution",
        r"common modulus|hastad|franklin[- ]reiter|partial key|small private exponent|batch gcd": "rsa",
        r"\brsa\b|small public exponent|wiener|coppersmith|boneh": "rsa",
        r"\baes\b|block cipher|\bcbc\b|\becb\b|\bgcm\b": "aes",
        r"\bxor\b|repeating[- ]key": "xor",
        r"hash crack|hashcat|john the ripper|md5|sha1": "hash_cracking",
        r"caesar|vigen[eè]re|substitution cipher|classical cipher": "classical_ciphers",
        r"elliptic curve|\becc\b|\becdsa\b": "elliptic_curve",
        r"padding oracle|bleichenbacher|manger": "padding_oracle",
        r"\bprng\b|mersenne|random seed|lcg\b": "prng",
        r"diffie[- ]hellman|\bdh\b": "diffie_hellman",
        r"lattice|\blwe\b|coppersmith": "lattice",
        r"memory dump|memory forensics|volatility|mimikatz": "memory_forensics",
        r"disk image|disk forensics|autopsy|sleuth kit|photorec": "disk_forensics",
        r"pcap|packet capture|network forensics|wireshark|tshark": "network_forensics",
        r"log analysis|event log|syslog|auth\.log": "log_analysis",
        r"malware|remnux|reverse engineer.*sample": "malware_analysis",
        r"file recovery|carving|deleted file": "file_recovery",
        r"registry|usb artifact|prefetch|shimcache": "registry_analysis",
        r"lsb|least significant bit|zsteg|stegsolve": "lsb_extraction",
        r"audio stego|spectrogram|sonic visuali[sz]er|wav": "audio_steganography",
        r"video stego|frame extraction|ffmpeg": "video_steganography",
        r"exiftool|metadata|png chunk|jpeg comment": "metadata_analysis",
        r"steghide|outguess|binwalk": "image_steganography",
        r"ghidra|ida pro|decompil|disassembl": "decompilation",
        r"dynamic analysis|gdb|ltrace|strace|x64dbg": "dynamic_analysis",
        r"binary patch|patch.*binary|nop(?:ped|ping)?": "binary_patching",
        r"obfusc|packed|upx|anti[- ]debug": "obfuscation",
        r"android|apk|jadx|frida": "android_reversing",
        r"python bytecode|pyc|uncompyle|decompyle": "python_bytecode",
        r"buffer overflow|stack overflow|eip|rip control": "buffer_overflow",
        r"ret2libc|return[- ]to[- ]libc": "ret2libc",
        r"\brop\b|return[- ]oriented": "rop",
        r"format string|%p|%n": "format_string",
        r"heap exploit|use[- ]after[- ]free|uaf|tcache": "heap_exploitation",
        r"shellcode|nop sled": "shellcode",
        r"stack canary|checksec|aslr|pie": "mitigations",
        r"username|sherlock|whatsmyname": "username_investigation",
        r"domain|whois|dns|subdomain": "domain_investigation",
        r"image osint|reverse image|geolocat|exif": "image_osint",
        r"social media|twitter|instagram|linkedin": "social_media_osint",
        r"metadata|email address": "metadata_osint",
        r"prompt injection|jailbreak|llm": "ai_prompt_injection",
        r"encoding|base64|base32|hex|rot13": "encoding",
        r"esolang|brainfuck|regex|programming": "scripting",
        r"networking|subnet|routing|dns": "networking",
    }
    return mapping.get(pattern, "general")


def infer_platform(relative: Path, doc: ParsedDocument, repo: RepoInfo) -> str:
    metadata = _metadata_line(doc)
    mirror = _mirror_metadata(doc)
    fields = _table_fields(doc)
    badges = _badges(doc)
    candidates = [
        mirror.get("event", ""),
        metadata.get("platform", ""),
        fields.get("platform", ""),
        badges.get("platform", ""),
        doc.frontmatter.get("platform", ""),
        mirror.get("platform", ""),
    ]
    for value in candidates:
        cleaned = _strip_markdown(value)
        if cleaned:
            if "tryhackme" in cleaned.lower() or "thm" == cleaned.lower():
                return "TryHackMe"
            if "hack the box" in cleaned.lower() or cleaned.lower() == "htb":
                return "Hack The Box"
            return cleaned
    lowered = relative.as_posix().lower()
    if any(part.startswith("thm_") for part in relative.parts) or "tryhackme" in lowered:
        return "TryHackMe"
    if any(part.startswith("htb_") for part in relative.parts) or "hack the box" in lowered:
        return "Hack The Box"
    if repo.repository == "momenbasel/htb-writeups":
        return "Hack The Box"
    if "picoctf" in lowered:
        return "picoCTF"
    # Event directories such as UTCTF2020, plaid-ctf-2020 or 20-events/corctf.
    parts = list(relative.parts)
    if parts and parts[0] == "20-events" and len(parts) > 1:
        return _display_event(parts[1])
    if parts:
        first = parts[0]
        if re.search(r"(?i)(ctf|202\d|20[0-2]\d)", first) and first.lower() not in {
            "web",
            "crypto",
            "pwn",
            "reverse",
            "forensics",
            "misc",
            "steganography",
        }:
            return _display_event(first)
    repo_name = repo.repository.rsplit("/", 1)[-1]
    if (
        re.search(r"(?i)(ctf|20\d\d)", repo_name)
        and not re.search(r"(?i)write-?ups?", repo_name)
    ):
        return _display_event(repo_name)
    return "Unknown"


def _display_event(value: str) -> str:
    value = re.sub(r"[-_]+", " ", value).strip()
    value = re.sub(r"(?<=[A-Za-z])(?=\d)", " ", value)
    value = re.sub(r"(?<=\d)(?=[A-Za-z])", " ", value)
    words = []
    known = {
        "utctf": "UTCTF",
        "picoctf": "picoCTF",
        "htb": "HTB",
        "thm": "THM",
        "corctf": "corCTF",
        "plaidctf": "PlaidCTF",
        "dice": "DiceCTF",
        "csaw": "CSAW",
        "defcon": "DEF CON",
        "0ctf": "0CTF",
        "tctf": "TCTF",
        "tryhackme": "TryHackMe",
        "hackthebox": "Hack The Box",
        "picoctf": "picoCTF",
        "nahamcon": "NahamCon",
        "imaginaryctf": "ImaginaryCTF",
        "downunderctf": "DownUnderCTF",
        "defcon": "DEF CON",
        "icectf": "IceCTF",
        "intigriti": "Intigriti",
    }
    for word in value.split():
        lowered = word.lower()
        if lowered in known:
            words.append(known[lowered])
        elif lowered == "ctf":
            words.append("CTF")
        elif word.isdigit():
            words.append(word)
        else:
            words.append(word[:1].upper() + word[1:])
    return " ".join(words)


def infer_difficulty(doc: ParsedDocument) -> str:
    fields = _table_fields(doc)
    badges = _badges(doc)
    for value in (fields.get("difficulty", ""), badges.get("difficulty", "")):
        cleaned = _strip_markdown(value).lower()
        for word in ("beginner", "intermediate", "advanced", "expert", "easy", "medium", "hard", "insane"):
            if word in cleaned:
                return word
    match = re.search(
        r"(?im)^\s*(?:difficulty|level)\s*[:|]\s*(beginner|intermediate|advanced|expert|easy|medium|hard|insane)",
        doc.text,
    )
    return match.group(1).lower() if match else ""


def infer_os(doc: ParsedDocument) -> str:
    fields = _table_fields(doc)
    value = _strip_markdown(fields.get("os", ""))
    if value:
        for word in ("Linux", "Windows", "Android", "macOS", "FreeBSD"):
            if word.lower() in value.lower():
                return word
    match = re.search(r"(?im)^\s*(?:os|operating system)\s*[:|]\s*(Linux|Windows|Android|macOS|FreeBSD)", doc.text)
    return match.group(1) if match else ""


def infer_tools(text: str) -> list[str]:
    found: list[str] = []
    for tool, pattern in _TOOL_PATTERNS.items():
        if re.search(pattern, text, re.IGNORECASE):
            found.append(tool)
    return _unique(found, limit=16)


def infer_technologies(text: str) -> list[str]:
    found = [name for name, pattern in _TECHNOLOGIES.items() if re.search(pattern, text, re.IGNORECASE)]
    return _unique(found, limit=16)


def infer_services(text: str) -> list[str]:
    found = [name for name, pattern in _SERVICE_PATTERNS.items() if re.search(pattern, text, re.IGNORECASE)]
    return _unique(found, limit=16)


def _phase_for(title: str) -> str:
    lowered = (title or "").lower()
    for pattern, phase in _PHASE_PATTERNS:
        if re.search(pattern, lowered):
            return phase
    return "analysis"


def _strip_prompt(line: str) -> str:
    return re.sub(r"^\s*(?:\$|>|#|PS>|C:\\\\>)\s+", "", line or "").strip()


def _looks_like_output(block: CodeBlock) -> bool:
    content = block.content.strip()
    if not content:
        return False
    if block.language in {"output", "text", "txt", "log", "nmap", "hex", "http-response"}:
        return True
    first = _strip_prompt(content.splitlines()[0])
    if _COMMAND_RE.match(first):
        return False
    if _OUTPUT_RE.search(content):
        return True
    if block.language in {"", "console"} and len(content.splitlines()) <= 3 and not re.search(r"[=<>{}]", content):
        return True
    return False


def _command_content(block: CodeBlock) -> str:
    lines = []
    for line in block.content.splitlines():
        stripped = line.rstrip()
        if not stripped.strip():
            lines.append("")
            continue
        if re.match(r"^\s*(?:\$|>|PS>)\s+", stripped):
            stripped = _strip_prompt(stripped)
        lines.append(stripped)
    return "\n".join(lines).strip()


def _block_step(block: CodeBlock) -> dict[str, str]:
    language = (block.language or "").lower()
    content = block.content.strip()
    if not content:
        return {"expected": "", "language": language}
    if _looks_like_output(block):
        return {"expected": content[:1200], "language": language}
    if language in {"python", "py", "python3", "ruby", "perl", "javascript", "js", "php"}:
        return {"code": content[:5000], "language": language or "python"}
    if language in {"gdb", "pwndbg"}:
        return {"command": _command_content(block)[:3000], "language": "gdb"}
    if language in {"bash", "sh", "shell", "zsh", "console", "terminal", "powershell", "ps1", "cmd"}:
        return {"command": _command_content(block)[:3000], "language": "bash"}
    if language in {"c", "cpp", "java", "go", "rust", "asm", "nasm"}:
        return {"code": content[:5000], "language": language}
    if language in {"xml", "html", "sql", "http", "json", "yaml", "text", "txt"}:
        return {"artifact": content[:3000], "language": language}
    if _COMMAND_RE.match(_strip_prompt(content.splitlines()[0])):
        return {"command": _command_content(block)[:3000], "language": "bash"}
    if len(content.splitlines()) > 3 and re.search(r"(?m)^\s*(?:import|from|def|class|#include|fn |func )", content):
        return {"code": content[:5000], "language": language or "text"}
    return {"artifact": content[:3000], "language": language or "text"}


def _fallback_for(section: Section) -> str:
    text = section.paragraph_text(1200)
    match = re.search(
        r"(?i)(?:if|when)\s+[^.]{0,160}(?:fail|doesn't work|does not work|not work|no result|unable|nothing)[^.]*\.",
        text,
    )
    return _strip_markdown(match.group(0))[:300] if match else ""


def _expected_for(section: Section, code_blocks: list[CodeBlock]) -> str:
    outputs = [block.content.strip()[:1000] for block in code_blocks if _looks_like_output(block)]
    if outputs:
        return "\n...\n".join(outputs)[:1200]
    match = re.search(
        r"(?i)(?:we see|output|returns?|reveals?|shows?|gives us|the result is)[^.]{0,240}\.",
        section.paragraph_text(1500),
    )
    return _strip_markdown(match.group(0))[:400] if match else ""


def _is_noise_text(text: str) -> bool:
    compact = re.sub(r"\s+", "", text or "")
    if not compact:
        return True
    dots = compact.count(".") + compact.count("·")
    digits = sum(character.isdigit() for character in compact)
    if len(compact) >= 20 and dots / len(compact) > 0.25:
        return True
    return len(compact) < 100 and digits / max(1, len(compact)) > 0.35


def _section_steps(doc: ParsedDocument) -> list[dict[str, str]]:
    solution_sections = [
        section
        for section in doc.sections
        if section.level >= 2
        and section.title
        and section.code_blocks
        and section.title.lower().strip() not in _NON_SOLUTION_SECTIONS
    ]
    if not solution_sections:
        solution_sections = [
            section
            for section in doc.sections
            if section.level >= 2
            and section.title
            and section.title.lower().strip() not in _NON_SOLUTION_SECTIONS
            and any(
                word in section.title.lower()
                for word in (
                    "solution", "walkthrough", "attack", "exploit", "recon", "analysis",
                    "risoluzione", "soluzione", "résolution", "resolución", "lösung",
                    "solución", "writeup",
                )
            )
        ]
    # Repeated headings are common in PDFs because a table of contents repeats
    # the real section title. Keep the occurrence with the most body text and
    # discard dot-leader/index sections.
    deduped: dict[str, Section] = {}
    for section in solution_sections:
        if _is_noise_text(section.paragraph_text(300)):
            continue
        key = re.sub(r"^\s*\d+(?:\.\d+)*[.)]?\s*", "", section.title.lower()).strip()
        previous = deduped.get(key)
        if previous is None or len(section.paragraph_text(2000)) > len(previous.paragraph_text(2000)):
            deduped[key] = section
    solution_sections = sorted(deduped.values(), key=lambda item: item.start)
    steps: list[dict[str, str]] = []
    for position, section in enumerate(solution_sections):
        phase = _phase_for(section.title)
        action = section.paragraph_text(500)
        if not action:
            action = f"Perform the documented {section.title} step."
        next_title = solution_sections[position + 1].title if position + 1 < len(solution_sections) else ""
        fallback = _fallback_for(section)
        expected = _expected_for(section, section.code_blocks)
        command_blocks = [block for block in section.code_blocks if not _looks_like_output(block)]
        if not command_blocks:
            steps.append(
                {
                    "phase": phase,
                    "title": section.title,
                    "action": action,
                    "command": "",
                    "code": "",
                    "language": "text",
                    "expected": expected,
                    "next_step": next_title,
                    "fallback": fallback,
                    "_line": section.start,
                    "_section_title": section.title,
                    "_anchor": doc.section_anchors.get(section.start, ""),
                }
            )
            continue
        for block_index, block in enumerate(command_blocks[:3], start=1):
            block_step = _block_step(block)
            title = section.title if block_index == 1 else f"{section.title} (command {block_index})"
            step = {
                "phase": phase,
                "title": title,
                "action": action,
                "command": block_step.get("command", ""),
                "code": block_step.get("code", ""),
                "language": block_step.get("language", "bash"),
                "expected": expected,
                "next_step": next_title,
                "fallback": fallback,
                "_line": block.start,
                "_section_title": section.title,
                "_anchor": doc.section_anchors.get(section.start, ""),
            }
            artifact = block_step.get("artifact", "")
            if artifact:
                step["action"] = (action + "\n\nDocumented artifact:\n" + artifact[:1200]).strip()
            steps.append(step)
    if not steps:
        for index, block in enumerate(doc.code_blocks[:6], start=1):
            block_step = _block_step(block)
            step = {
                "phase": "exploitation" if index > 1 else "analysis",
                "title": f"Documented command {index}",
                "action": f"Run the documented command {index} and inspect its output.",
                "command": block_step.get("command", ""),
                "code": block_step.get("code", ""),
                "language": block_step.get("language", "bash"),
                "expected": block_step.get("expected", ""),
                "next_step": "",
                "fallback": "",
                "_line": block.start,
                "_section_title": "",
                "_anchor": "",
            }
            artifact = block_step.get("artifact", "")
            if artifact:
                step["action"] += "\n\nDocumented artifact:\n" + artifact[:1200]
            steps.append(step)
    return steps[:12]


def _prerequisites(doc: ParsedDocument) -> str:
    """Collect documented prerequisites and install commands, without inventing any."""
    chunks: list[str] = []
    for section in doc.sections:
        if section.level <= 3 and _PREREQ_HEADING_RE.search(section.title):
            text = section.paragraph_text(500)
            if text:
                chunks.append(text)
    requirement_line = re.compile(
        r"(?i)^\s*(?:[-*]\s*)?(?:\*\*)?"
        r"(requirements?|prerequisites?|dependencies|tools? needed|you(?:'ll| will)? need)"
        r"(?:\*\*)?\s*[:=-]\s*(.+)$"
    )
    for line in doc.lines[:120]:
        match = requirement_line.match(line)
        if match:
            chunks.append(_strip_markdown(match.group(2)))
    installs: list[str] = []
    for block in doc.code_blocks:
        for line in block.content.splitlines():
            if _INSTALL_COMMAND_RE.match(line):
                cleaned = _strip_markdown(line.strip())
                if cleaned and cleaned not in installs:
                    installs.append(cleaned)
    text = " ".join(chunks).strip()[:400]
    if installs:
        text = (text + " Install: " + "; ".join(installs[:3])).strip()
    return sanitize_text(text)[:600]


def _description(doc: ParsedDocument, name: str, platform: str) -> str:
    section = doc.section("description", "challenge", "summary", "overview", "scenario", "task")
    if section:
        text = section.paragraph_text(900)
        # Room-info tables and the ByteBandits metadata line are not prose.
        if (
            len(text) >= 40
            and not _is_noise_text(text)
            and not text.lower().startswith(("platform", "room", "field", "tags=", "ctf=", "type="))
            and not re.match(r"^(?:tags|ctf|type|tools|techniques)=", text, re.IGNORECASE)
        ):
            return text
    objective = doc.section("objective", "goal", "mission")
    if objective:
        text = objective.paragraph_text(700)
        if text:
            return text
    for section in doc.sections:
        if section.level <= 1:
            continue
        text = section.paragraph_text(700)
        if len(text) >= 50 and not _is_noise_text(text):
            return text
    return f"Public {platform.lower() if platform != 'Unknown' else ''} write-up for {name}.".replace("  ", " ")


def _objective(doc: ParsedDocument, name: str) -> str:
    section = doc.section("objective", "goal", "mission", "aim")
    if section:
        text = section.paragraph_text(700)
        if text:
            return text
    return f"Reproduce the documented solution for {name} and recover the flag."


def _concept(doc: ParsedDocument, description: str, objective: str) -> str:
    """Extract the underlying vulnerability/concept when the source documents it."""
    section = doc.section(
        "vulnerability",
        "root cause",
        "core idea",
        "underlying concept",
        "concept",
        "why it works",
        "analysis",
    )
    if section:
        text = section.paragraph_text(700)
        if len(text) >= 40:
            return sanitize_text(text)[:900]
    for candidate in (description, objective):
        text = sanitize_text(candidate or "").strip()
        if len(text) >= 40:
            return text[:900]
    return ""


def _flag_method(doc: ParsedDocument) -> dict[str, str]:
    section = doc.section("flag", "flags", "flag recovery", "trouver le flag", "get the flag")
    if section:
        text = section.paragraph_text(500)
        return {
            "method": text or f"The source documents the flag in the '{section.title}' section.",
            "location": section.title,
            "format": _flag_format(doc.text),
        }
    match = re.search(
        r"(?i)(?:the\s+)?flag\s+(?:is|was|:)\s*([^\n.]{4,160})",
        doc.text,
    )
    if match:
        return {
            "method": f"The write-up states: {match.group(0).strip()[:300]}",
            "location": "solution text",
            "format": _flag_format(doc.text),
        }
    return {
        "method": "Not explicitly documented in the source.",
        "location": "",
        "format": _flag_format(doc.text),
    }


def _flag_format(text: str) -> str:
    text = text or ""
    explicit = re.search(
        r"(?i)(?:flag\s+)?format\s+(?:is|:)?\s*([A-Za-z0-9][A-Za-z0-9_]{1,24})\{",
        text[:5000],
    )
    if explicit:
        return f"{explicit.group(1)}{{...}}"
    prefixes = re.findall(r"\b([A-Za-z0-9][A-Za-z0-9_]{1,20})\{", text)
    known = {
        "flag",
        "ctf",
        "htb",
        "thm",
        "picoctf",
        "utflag",
        "utctf",
        "csaw",
        "plaidctf",
        "corctf",
        "dice",
        "ductf",
        "ecw",
        "fcsc",
        "404ctf",
        "sekaictf",
        "lactf",
        "idek",
        "grey",
        "wctf",
    }
    ignored = {"if", "for", "while", "function", "def", "class", "import", "from", "return"}
    for prefix in prefixes:
        if prefix.lower() in known:
            return f"{prefix}{{...}}"
    for prefix in prefixes:
        if prefix.lower() not in ignored:
            return f"{prefix}{{...}}"
    return "not stated"


def _lessons(doc: ParsedDocument) -> list[str]:
    section = doc.section("lessons learned", "lessons", "takeaways", "what i learned")
    if not section:
        return []
    lessons: list[str] = []
    for line in section.lines:
        stripped = line.strip()
        if re.match(r"^[-*+]\s+", stripped):
            lessons.append(_strip_markdown(re.sub(r"^[-*+]\s+", "", stripped)))
        elif stripped.startswith(">") and len(stripped) > 20:
            lessons.append(_strip_markdown(stripped.lstrip("> ")))
    if not lessons:
        text = section.paragraph_text(900)
        if text:
            lessons = [part.strip() for part in re.split(r"(?<=[.!?])\s+", text) if len(part.strip()) > 30][:6]
    return _unique(lessons, limit=8)


def _negative_results(doc: ParsedDocument) -> list[str]:
    """Preserve explicitly documented failed approaches and dead ends."""
    pattern = re.compile(
        r"(?i)\b(?:failed|failure|didn.?t work|did not work|dead end|"
        r"unsuccessful|negative result|what not to do|rabbit hole)\b"
    )
    values: list[str] = []
    for section in doc.sections:
        if not pattern.search(section.title or ""):
            continue
        for line in section.lines:
            stripped = line.strip()
            if re.match(r"^[-*+]\s+", stripped):
                values.append(_strip_markdown(re.sub(r"^[-*+]\s+", "", stripped)))
            elif stripped.startswith(">") and len(stripped) > 20:
                values.append(_strip_markdown(stripped.lstrip("> ")))
        if not values:
            text = section.paragraph_text(900)
            if text:
                values.append(text)
    return [sanitize_text(item)[:700] for item in _unique(values, limit=6)]


def _indicators(doc: ParsedDocument, steps: list[dict[str, str]]) -> list[str]:
    section = doc.section("key techniques", "indicators", "techniques", "tags", "skills")
    values: list[str] = []
    if section:
        for line in section.lines:
            stripped = line.strip()
            if re.match(r"^[-*+]\s+", stripped):
                values.append(_strip_markdown(re.sub(r"^[-*+]\s+", "", stripped)))
            elif stripped and not stripped.startswith("|"):
                values.append(_strip_markdown(stripped))
    metadata = _metadata_line(doc)
    for key in ("tags", "techniques"):
        values.extend(part for part in re.split(r"[,;]", metadata.get(key, "")) if part.strip())
    if not values:
        values = [step["title"] for step in steps[:4]]
    return _unique(values, limit=8)


def _author(doc: ParsedDocument, repo: RepoInfo, relative: Path) -> str:
    metadata = _metadata_line(doc)
    if metadata.get("author"):
        return metadata["author"]
    match = re.search(r"(?im)^(?:by|author)\s*:?\s*([A-Za-z0-9_. -]{2,50})\s*$", doc.text[:2000])
    if match:
        return match.group(1).strip()
    # ByteBandits stores the author as the directory below the challenge name.
    if "ByteBandits" in repo.name and len(relative.parts) >= 2:
        candidate = relative.parts[-2]
        if re.fullmatch(r"[A-Za-z0-9_.-]{2,40}", candidate) and candidate.lower() not in {
            "readme",
            "writeup",
            "solution",
        } and candidate.lower() not in _PATH_CATEGORY:
            return candidate
    return repo.author


def _quality_gate(
    doc: ParsedDocument, relative: Path, steps: list[dict[str, str]], description: str
) -> tuple[bool, str]:
    name = doc.first_h1().lower()
    if relative.name.lower() == "readme.md" and _INDEX_WORDS.search(name or relative.parent.name):
        return False, "index_or_readme"
    if _INDEX_WORDS.search(name) and len(doc.code_blocks) < 2:
        return False, "index_or_resource_list"
    nonempty = [line for line in doc.lines if line.strip()]
    link_lines = [
        line
        for line in nonempty
        if re.search(r"(?<!!)\[[^\]]+\]\([^)]+\)", line)
    ]
    if (
        nonempty
        and len(link_lines) / len(nonempty) > 0.35
        and len(doc.code_blocks) < 2
        and not _WRITEUP_MARKERS.search(doc.text)
    ):
        return False, "link_index"
    if not steps:
        return False, "no_extractable_steps"
    if not description or len(description) < 30:
        return False, "insufficient_description"
    if not any(step.get("command") or step.get("code") for step in steps):
        prose_size = len(description) + sum(
            len(str(step.get("action") or "")) for step in steps
        )
        if len(steps) < 2 and prose_size < 400:
            return False, "no_actionable_step"
    if not _WRITEUP_MARKERS.search(doc.text) and len(doc.code_blocks) < 2:
        return False, "no_solution_evidence"
    return True, ""


_GENERIC_TITLE_RE = re.compile(
    r"(?i)(?:ctf\s+)?(?:challenge\s+)?write-?up|day\s*\d+|cyber\s+quest|"
    r"medium|unknown|untitled|readme|preface|overview|introduction|summary|"
    r"description|solution|solve|main|challenge"
)
_GENERIC_PATH_PARTS = {
    "players", "writeups", "writeup", "challenges", "solutions", "solution",
    "solve", "solves", "events", "event", "src", "source", "public", "files",
    "handout", "handouts", "dist", "distfiles",
}


def _name_from_path(relative: Path) -> str:
    components = [relative.stem, *reversed(relative.parent.parts)]
    for component in components:
        cleaned = _clean_title(component.replace("_", " ").replace("-", " "))
        lowered = cleaned.lower()
        if not cleaned or _GENERIC_TITLE_RE.fullmatch(cleaned):
            continue
        if lowered in _GENERIC_PATH_PARTS or lowered in _PATH_CATEGORY:
            continue
        if lowered in _SKIP_NAMES:
            continue
        return cleaned[:180]
    return ""


def _apply_document_maps(doc: ParsedDocument, context: dict[str, Any] | None) -> None:
    if not context:
        return
    page_map = context.get("page_map") or {}
    if isinstance(page_map, dict):
        doc.page_map = {
            int(key): int(value)
            for key, value in page_map.items()
            if str(key).lstrip("-").isdigit() and str(value).lstrip("-").isdigit()
        }
    anchors = context.get("section_anchors") or {}
    if isinstance(anchors, dict):
        doc.section_anchors = {
            int(key): str(value)
            for key, value in anchors.items()
            if str(key).lstrip("-").isdigit()
        }


def _apply_document_context(
    playbook: dict[str, Any],
    doc: ParsedDocument,
    context: dict[str, Any] | None,
    source_url_override: str = "",
) -> dict[str, Any]:
    """Attach document format, page references, and extraction provenance."""
    if not context:
        return playbook
    source = playbook.setdefault("source", {})
    if source_url_override:
        source["url"] = source_url_override
    if context.get("source_path"):
        source["path"] = str(context["source_path"])
    metadata = context.get("metadata") if isinstance(context.get("metadata"), dict) else {}
    if context.get("format"):
        source["format"] = str(context.get("format"))
        source["mime_type"] = str(context.get("mime_type") or "")
        source["document_title"] = str(context.get("title") or "")[:300]
        source["page_count"] = int(context.get("pages") or 0)
        source["document_sha256"] = str(context.get("sha256") or "")
        source["extraction_confidence"] = float(context.get("confidence") or 0.0)
        source["extraction_warnings"] = [
            str(item)[:500] for item in (context.get("warnings") or [])[:20]
        ]
        source["extractor"] = str(context.get("extractor") or "")
        if context.get("ocr"):
            source["ocr"] = context.get("ocr")
        source["links"] = [
            sanitize_text(str(item))[:500] for item in (context.get("links") or [])[:200]
        ]
        source["images"] = [
            {
                "src": sanitize_text(str(item.get("src") or ""))[:500],
                "alt": sanitize_text(str(item.get("alt") or ""))[:300],
            }
            for item in (context.get("images") or [])[:100]
            if isinstance(item, dict)
        ]
        source["document"] = {
            key: sanitize_text(value)[:1000] if isinstance(value, str) else value
            for key, value in metadata.items()
            if key not in {"content", "text"}
            and isinstance(value, (str, int, float, bool, list, dict))
        }

    pages: set[int] = set()
    sections: list[str] = []
    anchors: list[str] = []
    for step in playbook.get("phases") or playbook.get("steps") or []:
        if not isinstance(step, dict):
            continue
        line = step.pop("_line", None)
        section_title = str(step.pop("_section_title", "") or "")
        anchor = str(step.pop("_anchor", "") or "")
        if line is not None:
            try:
                page = doc.page_map.get(int(line))
            except (TypeError, ValueError):
                page = None
            if page:
                step["source_page"] = int(page)
                pages.add(int(page))
        if section_title:
            step["source_section"] = section_title[:300]
            sections.append(section_title)
        if anchor:
            step["source_anchor"] = anchor[:160]
            anchors.append(anchor)

    source["page_refs"] = sorted(pages)
    source["section_refs"] = _unique(sections, limit=50)
    source["section_anchors"] = _unique(anchors, limit=50)
    source["location"] = {
        "pages": source["page_refs"],
        "sections": source["section_refs"],
        "anchors": source["section_anchors"],
    }
    urls: list[str] = []
    for candidate in (
        source.get("url"),
        source.get("original_url"),
        context.get("source_url"),
        metadata.get("canonical_url"),
        metadata.get("source_url"),
    ):
        value = str(candidate or "").strip()
        if value.startswith(("http://", "https://")):
            urls.append(value)
    playbook["source_urls"] = _unique(urls, limit=20)
    return playbook


def extract_writeup(
    path: Path,
    repo: RepoInfo,
    *,
    relative: Path | None = None,
    category_override: str = "",
    text_override: str = "",
    source_url_override: str = "",
    document_context: dict[str, Any] | None = None,
) -> dict[str, Any]:
    relative = relative or path.resolve().relative_to(repo.root)
    doc = parse_markdown(path, text_override or None)
    _apply_document_maps(doc, document_context)
    name = _clean_title(doc.first_h1())
    name = re.sub(r"^\[[^\]]+\]\s*", "", name).strip()
    if not name or _GENERIC_TITLE_RE.fullmatch(name):
        name = _name_from_path(relative)
    if not name:
        name = _clean_title(relative.parent.name) or _clean_title(relative.stem)
    if not name:
        return {}
    category = infer_category(relative, doc) or category_override or "miscellaneous"
    platform = infer_platform(relative, doc, repo)
    steps = _section_steps(doc)
    prerequisites = _prerequisites(doc)
    if steps and prerequisites:
        steps[0]["precondition"] = prerequisites
    description = sanitize_text(_description(doc, name, platform))
    ok, reason = _quality_gate(doc, relative, steps, description)
    if not ok:
        LOG.debug("skip %s: %s", relative, reason)
        return {}
    scheme_category = category
    subcategory = infer_subcategory(category, doc.text)
    metadata = _metadata_line(doc)
    tags = _as_list(metadata.get("tags"))
    tags.extend(_as_list(metadata.get("techniques")))
    tools = _unique(infer_tools(doc.text) + _as_list(metadata.get("tools")), limit=16)
    technologies = infer_technologies(doc.text)
    services = _unique(infer_services(doc.text) + _as_list(_table_fields(doc).get("services", "")), limit=12)
    os_name = infer_os(doc)
    author = _author(doc, repo, relative)
    source_url = source_url_override or _source_url(repo, relative.as_posix())
    flag_method = _flag_method(doc)
    flag_method = {
        key: redact_flag_tokens(sanitize_text(value))[:600]
        for key, value in flag_method.items()
        if value
    }
    steps = [
        {
            **step,
            "title": sanitize_text(step.get("title", ""))[:300],
            "action": sanitize_text(step.get("action", ""), commands=True)[:1500],
            "command": sanitize_text(step.get("command", ""), commands=True)[:3000],
            "code": sanitize_text(step.get("code", ""), commands=True)[:5000],
            "expected": sanitize_text(step.get("expected", ""), commands=True)[:1200],
            "fallback": sanitize_text(step.get("fallback", ""), commands=True)[:500],
            "precondition": sanitize_text(step.get("precondition", ""), commands=True)[:600],
            "next_step": sanitize_text(step.get("next_step", ""))[:300],
        }
        for step in steps
    ]
    playbook_id = (
        f"{repo.slug}-"
        f"{hashlib.sha1(relative.as_posix().encode()).hexdigest()[:12]}"
    )
    objective = sanitize_text(_objective(doc, name))[:700]
    concept = _concept(doc, description, objective)
    original_url = _mirror_metadata(doc).get("original_url", "")
    source_urls = [url for url in (source_url, original_url) if url]
    record = {
        "id": playbook_id,
        "technique_id": make_technique_id(f"playbook:{playbook_id}"),
        "name": name[:180],
        "category": scheme_category,
        "schema_category": scheme_category,
        "subcategory": subcategory,
        "platform": platform,
        "difficulty": infer_difficulty(doc),
        "os": os_name,
        "services": services,
        "technologies": technologies,
        "description": description[:900],
        "concept": concept,
        "objective": objective,
        "prerequisites": [prerequisites] if prerequisites else [],
        "tools": tools,
        "indicators": [
            sanitize_text(item)[:180] for item in _unique(tags + _indicators(doc, steps), limit=8)
        ],
        "phases": steps,
        "flag_method": flag_method,
        "negative_results": _negative_results(doc),
        "lessons_learned": [sanitize_text(item)[:300] for item in _lessons(doc)],
        "source": {
            "repository": repo.repository,
            "url": source_url,
            "author": author,
            "license": repo.license,
            "path": relative.as_posix(),
            "commit": repo.commit,
            "retrieved_at": _now(),
            "content_sha256": hashlib.sha256(doc.text.encode("utf-8")).hexdigest(),
            "original_url": original_url,
            "usage_note": repo.usage_note,
            "extractor_version": INGESTION_VERSION,
            "format": "markdown",
        },
        "source_urls": source_urls,
        "source_repository": repo.repository,
        "author": author,
        "license": repo.license,
        "verification": {
            "status": "imported",
            "tested": False,
            "notes": "Extracted from a public write-up; not independently executed.",
            "evidence": "",
            "updated_at": _now(),
        },
        "validation_status": "unverified",
        "validation_notes": (
            "Extracted from a public write-up; not independently reproduced or "
            "executed in a challenge environment."
        ),
        "playbook_type": "challenge",
        "when": {
            "signals": _unique(tags + [name, subcategory, platform], limit=12),
            "services": services,
            "os": os_name,
        },
    }
    record = _apply_document_context(
        record, doc, document_context, source_url_override
    )
    return sanitize_playbook_record(record)


def _technique_sections(doc: ParsedDocument) -> list[Section]:
    return [
        section
        for section in doc.sections
        if section.level == 2
        and section.title
        and not re.search(r"(?i)table of contents|references|see also", section.title)
        and section.code_blocks
        and len(section.paragraph_text(1200)) >= 100
    ]


def extract_technique_playbooks(
    path: Path,
    repo: RepoInfo,
    *,
    relative: Path | None = None,
    category_override: str = "",
    text_override: str = "",
    source_url_override: str = "",
    document_context: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    relative = relative or path.resolve().relative_to(repo.root)
    doc = parse_markdown(path, text_override or None)
    _apply_document_maps(doc, document_context)
    category = infer_category(relative, doc) or category_override or "miscellaneous"
    doc_title = _clean_title(doc.first_h1()) or _clean_title(path.stem)
    if _GENERIC_TITLE_RE.fullmatch(doc_title):
        doc_title = _name_from_path(relative) or doc_title
    source_url = source_url_override or _source_url(repo, relative.as_posix())
    playbooks: list[dict[str, Any]] = []
    for section in _technique_sections(doc):
        body = section.paragraph_text(1400)
        if not body:
            continue
        title = _clean_title(section.title)
        if _GENERIC_TITLE_RE.fullmatch(title):
            title = _name_from_path(relative) or title
        if len(title) < 4:
            continue
        pattern = sanitize_text(_pattern_text(section))
        block_steps: list[dict[str, str]] = []
        for block_index, block in enumerate(section.code_blocks[:3], start=1):
            block_step = _block_step(block)
            step = {
                "phase": "exploitation" if block_index == 1 else "analysis",
                "title": title if block_index == 1 else f"{title} (implementation {block_index})",
                "action": (
                    f"Apply the documented {title.lower()} technique with challenge-specific "
                    "parameters and inspect the result."
                ),
                "command": block_step.get("command", ""),
                "code": block_step.get("code", ""),
                "language": block_step.get("language", "python"),
                "expected": block_step.get("expected", ""),
                "next_step": "",
                "fallback": _failure_advice(section),
                "_line": block.start,
                "_section_title": title,
                "_anchor": doc.section_anchors.get(section.start, ""),
            }
            artifact = block_step.get("artifact", "")
            if artifact:
                step["action"] += "\n\nDocumented artifact:\n" + artifact[:1500]
            block_steps.append(step)
        if not block_steps:
            continue
        block_steps.insert(
            0,
            {
                "phase": "analysis",
                "title": f"Recognize {title}",
                "action": pattern
                or f"Check whether the challenge matches the documented {title} pattern.",
                "command": "",
                "code": "",
                "language": "text",
                "expected": "",
                "next_step": title,
                "fallback": "",
                "_line": section.start,
                "_section_title": title,
                "_anchor": doc.section_anchors.get(section.start, ""),
            },
        )
        prerequisites = _prerequisites(doc)
        if prerequisites:
            block_steps[0]["precondition"] = prerequisites
        block_steps = [
            {
                **step,
                "action": sanitize_text(step.get("action", ""), commands=True)[:1500],
                "command": sanitize_text(step.get("command", ""), commands=True)[:3000],
                "code": sanitize_text(step.get("code", ""), commands=True)[:5000],
                "expected": sanitize_text(step.get("expected", ""), commands=True)[:1200],
                "fallback": sanitize_text(step.get("fallback", ""), commands=True)[:500],
                "precondition": sanitize_text(step.get("precondition", ""), commands=True)[:600],
            }
            for step in block_steps
        ]
        description = sanitize_text(pattern or body[:600])
        name = f"{doc_title} - {title}"[:190]
        subcategory = infer_subcategory(category, section.title + "\n" + section.text)
        tools = _unique(
            infer_tools(section.text)
            + _import_tools(section.text)
            + _as_list(_metadata_line(doc).get("tools")),
            limit=14,
        )
        playbook_id = (
            f"{repo.slug}-"
            f"{hashlib.sha1((relative.as_posix() + '#' + title).encode()).hexdigest()[:14]}"
        )
        record = {
                    "id": playbook_id,
                    "technique_id": make_technique_id(f"playbook:{playbook_id}"),
                    "name": name,
                    "category": category,
                    "schema_category": category,
                    "subcategory": subcategory,
                    "platform": "CTF Skills",
                    "difficulty": "",
                    "os": "",
                    "services": infer_services(section.text),
                    "technologies": infer_technologies(section.text),
                    "description": description[:900],
                    "concept": sanitize_text(pattern or body[:900])[:900],
                    "objective": (
                        f"Apply the documented {title} technique when a challenge shows the "
                        "same pattern."
                    ),
                    "prerequisites": [prerequisites] if prerequisites else [],
                    "tools": tools,
                    "indicators": [
                        sanitize_text(item)[:180]
                        for item in _unique([pattern or title, title], limit=5)
                    ],
                    "phases": block_steps,
                    "flag_method": {
                        "method": "Not applicable; this is a reusable technique extracted from a public handbook.",
                        "location": "",
                        "format": "not stated",
                    },
                    "negative_results": [
                        sanitize_text(item)[:700]
                        for item in _failure_advice(section, as_list=True)
                    ],
                    "lessons_learned": [
                        sanitize_text(item)[:300]
                        for item in _failure_advice(section, as_list=True)
                    ],
                    "source": {
                        "repository": repo.repository,
                        "url": _source_url(repo, relative.as_posix(), anchor=title),
                        "author": repo.author,
                        "license": repo.license,
                        "path": relative.as_posix(),
                        "commit": repo.commit,
                        "retrieved_at": _now(),
                        "content_sha256": hashlib.sha256(doc.text.encode("utf-8")).hexdigest(),
                        "usage_note": repo.usage_note,
                        "extractor_version": INGESTION_VERSION,
                        "format": "markdown",
                    },
                    "source_urls": [source_url] if source_url else [],
                    "source_repository": repo.repository,
                    "author": repo.author,
                    "license": repo.license,
                    "verification": {
                        "status": "imported",
                        "tested": False,
                        "notes": "Extracted from a public technique handbook; not independently executed.",
                        "evidence": "",
                        "updated_at": _now(),
                    },
                    "validation_status": "unverified",
                    "validation_notes": (
                        "Extracted from a public technique handbook; not independently "
                        "reproduced or executed in a challenge environment."
                    ),
                    "playbook_type": "technique",
                    "when": {
                        "signals": _unique([title, subcategory, category], limit=10),
                        "services": infer_services(section.text),
                        "os": "",
                    },
                }
        record = _apply_document_context(
            record, doc, document_context, source_url_override
        )
        playbooks.append(sanitize_playbook_record(record))
    return playbooks


def _pattern_text(section: Section) -> str:
    for paragraph in section.paragraphs:
        match = re.search(r"(?i)\*{0,2}pattern\*{0,2}\s*:?\s*(.+)", paragraph)
        if match:
            return _strip_markdown(match.group(1))[:700]
    return section.paragraphs[0][:700] if section.paragraphs else ""


def _failure_advice(section: Section, *, as_list: bool = False) -> Any:
    text = section.paragraph_text(1600)
    match = re.search(
        r"(?i)(?:when it fails|if (?:this|that|it) fails|failure modes?|troubleshooting)"
        r"\s*:?\s*(.+?)(?:\n\n|$)",
        text,
    )
    value = _strip_markdown(match.group(1))[:500] if match else ""
    if as_list:
        return [value] if value else []
    return value


def _import_tools(text: str) -> list[str]:
    mapping = {
        "gmpy2": "gmpy2",
        "Crypto": "pycryptodome",
        "pwn": "pwntools",
        "z3": "z3",
        "sage": "sage",
        "fpylll": "fpylll",
        "sympy": "sympy",
        "numpy": "numpy",
    }
    found: list[str] = []
    for module, tool in mapping.items():
        if re.search(rf"(?m)^\s*(?:import|from)\s+{re.escape(module)}\b", text):
            found.append(tool)
    return found


def _iter_playbook_strings(value: Any, path: str = "") -> Iterable[tuple[str, str]]:
    """Yield every string in a nested playbook structure with its field path."""
    if isinstance(value, dict):
        for key, item in value.items():
            child = f"{path}.{key}" if path else str(key)
            yield from _iter_playbook_strings(item, child)
    elif isinstance(value, (list, tuple)):
        for index, item in enumerate(value):
            yield from _iter_playbook_strings(item, f"{path}[{index}]")
    elif isinstance(value, str):
        yield path, value


def _syntax_failure(kind: str, exc: BaseException) -> str:
    message = re.sub(r"\s+", " ", str(exc)).strip()
    return f"{kind}: {type(exc).__name__}: {message[:180]}"


def static_validate_playbook(playbook: dict[str, Any]) -> dict[str, Any]:
    """Parse-check snippets locally without executing them.

    This is deliberately a *static* check. Downloaded write-up code is never
    executed; python snippets are compiled and shell snippets are passed to
    ``bash -n`` only. Dynamic validation remains a manual, sandboxed step.
    """
    steps = playbook.get("steps") if playbook.get("steps") is not None else playbook.get("phases")
    steps = steps if isinstance(steps, list) else []
    checked = passed = failed = skipped = 0
    failures: list[dict[str, Any]] = []
    python_languages = {"python", "python3", "py", "pyc", "sage"}
    shell_languages = {"bash", "sh", "shell", "zsh", "console", "terminal"}
    for index, step in enumerate(steps, start=1):
        if not isinstance(step, dict):
            continue
        code = str(step.get("code") or "").strip()
        command = str(step.get("command") or "").strip()
        language = str(step.get("language") or "").strip().lower()
        checks: list[tuple[str, str]] = []
        if code:
            checks.append(("python" if not language or language in python_languages else language, code))
        if command:
            checks.append(("bash", command))
        for kind, snippet in checks:
            if kind in python_languages:
                checked += 1
                try:
                    with warnings.catch_warnings():
                        warnings.simplefilter("ignore", SyntaxWarning)
                        compile(textwrap.dedent(snippet), f"<step-{index}>", "exec")
                except (SyntaxError, ValueError) as exc:
                    failed += 1
                    if len(failures) < 8:
                        failures.append({"step": index, "kind": "python", "error": _syntax_failure("python", exc)})
                else:
                    passed += 1
            elif kind in shell_languages:
                checked += 1
                try:
                    result = subprocess.run(
                        ["bash", "-n"],
                        input=snippet,
                        capture_output=True,
                        text=True,
                        timeout=10,
                        check=False,
                    )
                except (OSError, subprocess.SubprocessError) as exc:
                    skipped += 1
                    checked -= 1
                    continue
                if result.returncode == 0:
                    passed += 1
                else:
                    failed += 1
                    if len(failures) < 8:
                        detail = (result.stderr or "bash -n failed").strip().splitlines()[-1]
                        failures.append({"step": index, "kind": "bash", "error": detail[:200]})
            else:
                skipped += 1
    return {
        "method": "static_parse_only",
        "note": "Snippets were parsed by a local interpreter but not executed.",
        "checked": checked,
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
        "failures": failures,
    }


def validate_playbook(data: dict[str, Any]) -> dict[str, Any]:
    """Validate the public playbook schema without silently repairing it."""
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(data, dict):
        return {"ok": False, "errors": ["playbook must be a JSON object"], "warnings": []}
    name = str(data.get("name") or "").strip()
    if not name:
        errors.append("name is required")
    elif len(name) > 200:
        errors.append("name must be 200 characters or fewer")
    technique_id = str(data.get("technique_id") or "")
    if technique_id and not re.fullmatch(r"TECH-[A-F0-9]{16}", technique_id):
        errors.append("technique_id must match TECH-XXXXXXXXXXXXXXXX")
    validation_status = str(data.get("validation_status") or "").lower()
    if validation_status and validation_status not in {
        "disputed",
        "unverified",
        "partially_verified",
        "verified",
    }:
        errors.append(
            "validation_status must be disputed, unverified, partially_verified, or verified"
        )
    category = str(data.get("category") or "").strip().lower().replace(" ", "_")
    if category not in EXTERNAL_CATEGORIES and normalize_category(category) == "misc" and category != "misc":
        errors.append(
            "category must be one of: " + ", ".join(sorted(EXTERNAL_CATEGORIES))
        )
    category = category or "miscellaneous"
    subcategory = str(data.get("subcategory") or "").strip()
    if subcategory and not re.fullmatch(r"[a-z0-9_]+", subcategory):
        errors.append("subcategory must use lowercase snake_case")
    phases = data.get("phases") if data.get("phases") is not None else data.get("steps")
    if not isinstance(phases, list) or not phases:
        errors.append("phases must be a non-empty list")
        phases = []
    actionable = 0
    for index, phase in enumerate(phases, start=1):
        if not isinstance(phase, dict):
            errors.append(f"phase {index} must be an object")
            continue
        phase_name = str(phase.get("phase") or "").strip()
        if not phase_name:
            errors.append(f"phase {index} requires a phase name")
        elif not re.fullmatch(r"[a-z0-9_]+", phase_name):
            errors.append(f"phase {index} name must use lowercase snake_case")
        action = str(phase.get("action") or phase.get("purpose") or "").strip()
        if not action:
            errors.append(f"phase {index} requires an action or purpose")
        command = str(phase.get("command") or "").strip()
        code = str(phase.get("code") or "").strip()
        if command or code:
            actionable += 1
        for field_name, value in (("command", command), ("code", code)):
            if "REPLACE_WITH" in value:
                errors.append(f"phase {index} {field_name} still contains a template placeholder")
            if _PRIVATE_KEY_RE.search(value):
                errors.append(f"phase {index} {field_name} contains a private key")
    if not actionable:
        warnings.append("no phase contains a command or code block; the playbook is prose-only")
    description = str(data.get("description") or "").strip()
    if not description:
        warnings.append("description is empty")
    source = data.get("source") if isinstance(data.get("source"), dict) else {}
    if not source.get("repository") and not source.get("url"):
        errors.append("source.repository or source.url is required")
    if not source.get("license"):
        warnings.append("source.license is missing")
    url = str(source.get("url") or "")
    if url and urlparse(url).scheme not in {"http", "https"}:
        errors.append("source.url must be an http(s) URL")
    for source_url in data.get("source_urls") or []:
        parsed = urlparse(str(source_url))
        if parsed.scheme and parsed.scheme not in {"http", "https"}:
            errors.append("source_urls must contain only http(s) URLs")
            break
    verification = data.get("verification") if isinstance(data.get("verification"), dict) else {}
    status = str(verification.get("status") or "imported").lower()
    if status not in {
        "imported",
        "unverified",
        "tested",
        "verified",
        "failed",
        "disputed",
        "needs_review",
    }:
        errors.append("verification.status is invalid")
    if status == "verified" and not (
        verification.get("tested") and (verification.get("evidence") or verification.get("notes"))
    ):
        errors.append("verified requires tested=true and evidence or notes")
    def has_real_flag(text: str) -> bool:
        return any(
            not _PLACEHOLDER_FLAG_RE.fullmatch(match.group(0))
            for match in _FLAG_SHAPE_RE.finditer(text)
        )

    strings = list(_iter_playbook_strings(data))
    flag_fields = [path for path, text in strings if has_real_flag(text)]
    if flag_fields:
        errors.append("playbook contains an unredacted flag")
        warnings.append(f"unredacted flag field: {flag_fields[0]}")
    secret_fields = [
        path
        for path, text in strings
        if _TOKEN_RE.search(text) or _PRIVATE_KEY_RE.search(text)
    ]
    if secret_fields:
        errors.append("playbook contains a credential or private key")
        warnings.append(f"credential field: {secret_fields[0]}")
    if any(re.search(r"(?i)\b(?:TODO|FIXME|TBD)\b", text) for _, text in strings):
        warnings.append("playbook contains TODO/FIXME/TBD text")
    return {
        "ok": not errors,
        "errors": errors,
        "warnings": warnings,
        "category": category,
        "phase_count": len(phases),
    }


def sanitize_playbook_record(playbook: dict[str, Any]) -> dict[str, Any]:
    """Re-apply redaction to an existing playbook without changing provenance."""
    clean = copy.deepcopy(playbook)
    for key in (
        "name",
        "description",
        "objective",
        "concept",
        "platform",
        "difficulty",
        "os",
        "subcategory",
        "validation_notes",
    ):
        if isinstance(clean.get(key), str):
            clean[key] = sanitize_text(clean[key])
    for key in (
        "indicators",
        "lessons_learned",
        "tools",
        "technologies",
        "services",
        "prerequisites",
        "negative_results",
    ):
        if isinstance(clean.get(key), list):
            clean[key] = [sanitize_text(str(item))[:600] for item in clean[key]]
    flag_method = clean.get("flag_method")
    if isinstance(flag_method, dict):
        clean["flag_method"] = {
            key: redact_flag_tokens(sanitize_text(str(value)))[:700]
            for key, value in flag_method.items()
        }
    when = clean.get("when")
    if isinstance(when, dict):
        when = dict(when)
        for key in ("signals", "services"):
            if isinstance(when.get(key), list):
                when[key] = [sanitize_text(str(item))[:200] for item in when[key]]
        if isinstance(when.get("os"), str):
            when["os"] = sanitize_text(when["os"])
        clean["when"] = when
    for container in ("steps", "phases"):
        raw_steps = clean.get(container)
        if not isinstance(raw_steps, list):
            continue
        steps = []
        for step in raw_steps:
            if not isinstance(step, dict):
                continue
            updated = dict(step)
            for key in (
                "title",
                "action",
                "command",
                "code",
                "expected",
                "fallback",
                "purpose",
                "precondition",
                "next_step",
            ):
                if isinstance(updated.get(key), str):
                    updated[key] = sanitize_text(updated[key], commands=True)
            steps.append(updated)
        clean[container] = steps
    verification = clean.get("verification")
    if isinstance(verification, dict):
        clean["verification"] = {
            **verification,
            "notes": sanitize_text(str(verification.get("notes") or ""))[:2000],
            "evidence": sanitize_text(str(verification.get("evidence") or ""))[:2000],
        }
    return clean


def _writeup_markdown(playbook: dict[str, Any]) -> str:
    source = playbook.get("source") or {}
    category = playbook.get("schema_category") or playbook.get("category") or "misc"
    lines = [
        f"# {playbook.get('name', 'Imported playbook')}",
        "",
        "> Companion write-up derived from a structured playbook.",
        f"> Technique ID: `{playbook.get('technique_id', '')}`",
        f"> Repository: {source.get('repository', 'unknown')}",
        f"> Original path: {source.get('path', '')}",
        f"> Source: {source.get('url', '')}",
    ]
    if source.get("original_url"):
        lines.append(f"> Original article: {source['original_url']}")
    lines.extend(
        [
            f"> License: {source.get('license', 'not stated')}",
            f"> Validation: {playbook.get('validation_status', 'unverified')}",
            f"> Verification: {(playbook.get('verification') or {}).get('status', 'imported')}",
            f"> Category: {category}",
            "",
            f"**Category:** `{category}`",
            f"**Subcategory:** `{playbook.get('subcategory', '')}`",
            f"**Platform:** {playbook.get('platform', '')}",
            f"**Difficulty:** {playbook.get('difficulty', '')}",
            "",
        ]
    )
    if playbook.get("description"):
        lines.extend(["## Description", "", playbook["description"], ""])
    if playbook.get("concept"):
        lines.extend(["## Concept", "", playbook["concept"], ""])
    if playbook.get("objective"):
        lines.extend(["## Objective", "", playbook["objective"], ""])
    prerequisites = playbook.get("prerequisites") or []
    if prerequisites:
        lines.extend(["## Prerequisites", ""])
        lines.extend(f"- {item}" for item in prerequisites)
        lines.append("")
    if playbook.get("validation_notes"):
        lines.extend(["## Validation Notes", "", playbook["validation_notes"], ""])
    indicators = playbook.get("indicators") or []
    if indicators:
        lines.extend(["## Indicators", ""])
        lines.extend(f"- {item}" for item in indicators)
        lines.append("")
    tools = playbook.get("tools") or []
    if tools:
        lines.extend(["## Tools", "", ", ".join(tools), ""])
    lines.extend(["## Phases", ""])
    for step in playbook.get("steps", []):
        lines.append(f"### {step.get('phase', 'test')}: {step.get('title', step.get('id', ''))}")
        lines.append("")
        if step.get("action"):
            lines.extend([str(step["action"]), ""])
        if step.get("command"):
            lines.extend(["```bash", str(step["command"]), "```", ""])
        if step.get("code"):
            language = step.get("language") or "text"
            lines.extend([f"```{language}", str(step["code"]), "```", ""])
        if step.get("expected"):
            lines.extend([f"**Expected:** {step['expected']}", ""])
        if step.get("fallback"):
            lines.extend([f"**Fallback:** {step['fallback']}", ""])
    negative = playbook.get("negative_results") or []
    if negative:
        lines.extend(["## Failed Approaches / Negative Results", ""])
        lines.extend(f"- {item}" for item in negative)
        lines.append("")
    lessons = playbook.get("lessons_learned") or []
    if lessons:
        lines.extend(["## Lessons Learned", ""])
        lines.extend(f"- {item}" for item in lessons)
        lines.append("")
    lines.extend(
        [
            "## Source",
            "",
            f"- Repository: `{source.get('repository', 'unknown')}`",
            f"- Path: `{source.get('path', '')}`",
            f"- Commit: `{source.get('commit', '')}`",
            f"- URL: {source.get('url', '')}",
        ]
    )
    for url in playbook.get("source_urls") or []:
        if url and url != source.get("url"):
            lines.append(f"- Source: {url}")
    lines.extend(
        [
            "",
            "This companion is a derived methodology document, not a copy of the",
            "original article. See the source URL for the author's full text.",
        ]
    )
    return "\n".join(lines).strip() + "\n"


def export_companion_writeup(
    store: PlaybookStore,
    playbook: dict[str, Any],
    *,
    overwrite: bool = True,
) -> Path:
    """Write and index a derived Markdown write-up for an imported playbook."""
    source = playbook.get("source") or {}
    if not source.get("repository"):
        raise PlaybookError("playbook has no repository provenance")
    category = normalize_category(playbook.get("category", "misc"))
    repo_slug = _slug(str(source["repository"]).replace("/", "-"))
    directory = (
        store.settings.knowledge_dir
        / "writeups"
        / "imported"
        / category
        / repo_slug
    )
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / f"{playbook.get('id', 'playbook')}.md"
    if destination.exists() and not overwrite:
        return destination
    safe = sanitize_playbook_record(playbook)
    destination.write_text(_writeup_markdown(safe), encoding="utf-8")
    store.ingest_writeup(destination, category=category)
    return destination


def export_imported_writeups(
    store: PlaybookStore,
    *,
    limit: int = 0,
) -> dict[str, Any]:
    """Backfill companion Markdown for every imported playbook."""
    exported: list[str] = []
    errors: list[dict[str, str]] = []
    playbooks = store.list_playbooks(limit=5000)
    for item in playbooks:
        if limit and len(exported) >= limit:
            break
        playbook = store.get_playbook(item["doc_id"].split(":", 1)[-1])
        if not playbook or not (playbook.get("source") or {}).get("repository"):
            continue
        try:
            path = export_companion_writeup(store, playbook)
            exported.append(str(path))
        except Exception as exc:  # noqa: BLE001
            errors.append(
                {
                    "playbook_id": playbook.get("id", ""),
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )
    return {
        "ok": not errors,
        "exported": len(exported),
        "errors": errors,
        "sample": exported[:5],
    }


def _checkpoint_path(settings_data: Path, repo: RepoInfo) -> Path:
    directory = settings_data / "ingestion" / "checkpoints"
    directory.mkdir(parents=True, exist_ok=True)
    return directory / f"{repo.slug}.json"


def _load_checkpoint(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {"version": 1, "files": {}, "updated_at": _now()}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict) and isinstance(data.get("files"), dict):
            return data
    except (OSError, json.JSONDecodeError):
        pass
    return {"version": 1, "files": {}, "updated_at": _now()}


def _append_ingestion_errors(
    store: PlaybookStore, entries: list[dict[str, Any]]
) -> str:
    """Append structured ingestion errors to the shared JSONL log."""
    if not entries:
        return ""
    try:
        log_dir = store.settings.data_dir / "ingestion"
        log_dir.mkdir(parents=True, exist_ok=True)
        log_path = log_dir / "errors.jsonl"
        with log_path.open("a", encoding="utf-8") as handle:
            for entry in entries:
                handle.write(json.dumps({"at": _now(), **entry}, ensure_ascii=False) + "\n")
        return str(log_path)
    except OSError as exc:
        LOG.warning("could not write ingestion error log: %s", exc)
        return ""


def _write_checkpoint(path: Path, data: dict[str, Any]) -> None:
    data["updated_at"] = _now()
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    temp.replace(path)


_LANGUAGE_CODES = {
    "en", "fr", "it", "es", "de", "pt", "ru", "zh", "ja", "ko", "nl", "pl", "tr",
}


def _language_code(stem: str) -> str:
    match = re.search(r"(?:^|[-_.])([a-z]{2})(?:[-_.]|$)", stem.lower())
    return match.group(1) if match and match.group(1) in _LANGUAGE_CODES else ""


def _skip_language_variant(path: Path) -> bool:
    """Prefer the English/default file when a write-up has language variants."""
    code = _language_code(path.stem)
    if not code or code == "en":
        return False
    base = re.sub(r"(?i)(?:[-_.])%s(?:[-_.]|$)" % re.escape(code), "", path.stem).strip("-_ .")
    variants: list[tuple[Path, str]] = []
    try:
        siblings = list(path.parent.iterdir())
    except OSError:
        return False
    for sibling in siblings:
        if sibling == path or not sibling.is_file() or sibling.suffix.lower() not in {".md", ".markdown"}:
            continue
        sibling_code = _language_code(sibling.stem)
        sibling_base = re.sub(
            r"(?i)(?:[-_.])%s(?:[-_.]|$)" % re.escape(sibling_code), "", sibling.stem
        ).strip("-_ .") if sibling_code else sibling.stem.lower()
        if sibling_base == base:
            variants.append((sibling, sibling_code))
    if not variants:
        return False
    if any(v_code in {"", "en"} for _, v_code in variants):
        return code != "en"
    return path != min((item[0] for item in variants), key=lambda p: p.name.lower())


def _iter_markdown(root: Path, *, include_root_readme: bool = False) -> Iterable[Path]:
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".md", ".markdown", ".ipynb"}:
            continue
        relative = path.relative_to(root)
        if any(part.lower() in _SKIP_DIRS for part in relative.parts):
            continue
        if (
            len(relative.parts) == 1
            and path.name.lower() in _SKIP_NAMES
            and not include_root_readme
        ):
            continue
        if path.name.lower() in {
            "skill.md",
            "template.md",
            "challenge-writeup.ipynb",
            "template.ipynb",
        }:
            continue
        yield path


def _iter_extra_documents(
    root: Path, *, max_document_mb: int = 50
) -> Iterable[Path]:
    """Yield PDF/HTML documents that may contain write-ups.

    The size limit is applied before extraction so a repository cannot force a
    huge PDF or HTML page through the importer.
    """
    limit = max(1, int(max_document_mb)) * 1024 * 1024
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in {".pdf", ".html", ".htm", ".xhtml"}:
            continue
        relative = path.relative_to(root)
        if any(part.lower() in _SKIP_DIRS for part in relative.parts):
            continue
        if path.name.lower() in _SKIP_NAMES:
            continue
        try:
            if path.stat().st_size > limit:
                continue
        except OSError:
            continue
        yield path


def _iter_scripts(root: Path) -> Iterable[Path]:
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".py", ".sh", ".bash", ".ps1", ".c"}:
            continue
        relative = path.relative_to(root)
        if any(part.lower() in _SKIP_DIRS for part in relative.parts):
            continue
        yield path


def _script_documentation(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")
    prose = ""
    if path.suffix.lower() == ".py":
        try:
            prose = ast.get_docstring(ast.parse(text)) or ""
        except (SyntaxError, ValueError):
            prose = ""
    if not prose and path.suffix.lower() == ".c":
        match = re.search(r"/\*+(.*?)\*+/", text, re.DOTALL)
        if match:
            prose = match.group(1)
    if not prose:
        comments = [
            line[1:].strip()
            for line in text.splitlines()[:30]
            if line.strip().startswith("#")
        ]
        prose = " ".join(comments)
    return sanitize_text(prose)[:900]


def extract_script_playbook(
    path: Path,
    repo: RepoInfo,
    *,
    relative: Path | None = None,
    category_override: str = "",
) -> dict[str, Any]:
    """Convert a documented solve/exploit script into a conservative playbook."""
    relative = relative or path.resolve().relative_to(repo.root)
    stem_re = re.compile(
        r"(?i)(solve|exploit|recon|crack|brute|decode|pwn|attack|scan|extract|recover|forge)"
    )
    exclude_re = re.compile(r"(?i)(test|chall|main|turn|try|driver|helper|template|setup|util)")
    if path.suffix.lower() != ".c" and (
        not stem_re.search(path.stem) or exclude_re.search(path.stem)
    ):
        return {}
    # Prefer documented writeups over their solve scripts; only ingest scripts
    # that are not already represented by a sibling Markdown writeup.
    try:
        if any(path.parent.glob("*.md")) or any(path.parent.glob("*.markdown")):
            return {}
    except OSError:
        return {}
    try:
        code = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return {}
    if len(code.splitlines()) < 10 or len(code) > 60_000:
        return {}
    prose = _script_documentation(path)
    if len(prose) < 40:
        return {}
    doc = parse_markdown(path, text=f"# {path.stem}\n\n{prose}\n")
    category = infer_category(relative, doc) or category_override or "miscellaneous"
    name_source = path.stem
    if name_source.lower() in {"solve", "exploit", "recon", "main", "scan"}:
        name_source = relative.parent.name
    name = _clean_title(name_source.replace("_", " ").replace("-", " "))[:180]
    playbook_id = (
        f"{repo.slug}-"
        f"{hashlib.sha1(('script:' + relative.as_posix()).encode()).hexdigest()[:12]}"
    )
    language = (
        "python" if path.suffix.lower() == ".py"
        else "c" if path.suffix.lower() == ".c"
        else "bash"
    )
    negative = []
    if re.search(r"(?i)(dead end|do not run|failed|didn't work|did not work)", prose):
        negative = [prose[:700]]
    source_url = _source_url(repo, relative.as_posix())
    return sanitize_playbook_record(
        {
            "id": playbook_id,
            "technique_id": make_technique_id(f"playbook:{playbook_id}"),
            "name": name,
            "category": category,
            "schema_category": category,
            "subcategory": infer_subcategory(category, code + "\n" + prose),
            "platform": infer_platform(relative, doc, repo),
            "difficulty": "",
            "os": "",
            "services": infer_services(code),
            "technologies": infer_technologies(code),
            "description": prose[:900],
            "concept": prose[:900],
            "objective": f"Use the documented {name} script when the same challenge pattern appears.",
            "prerequisites": [],
            "tools": _unique(infer_tools(code) + _import_tools(code), limit=14),
            "indicators": _unique([name, category, *infer_technologies(code)], limit=8),
            "phases": [
                {
                    "phase": "analysis",
                    "title": "Review the documented script",
                    "action": prose,
                    "expected": "The script's inputs and assumptions match the target.",
                    "fallback": "",
                },
                {
                    "phase": "exploitation",
                    "title": name,
                    "action": f"Run the documented {name} script with challenge-specific values.",
                    "code": code[:50_000],
                    "language": language,
                    "expected": "The script produces the documented output or exploit result.",
                    "fallback": "",
                },
            ],
            "flag_method": {
                "method": "The script produces a candidate that must be verified separately.",
                "location": "script output",
                "format": "not stated",
            },
            "negative_results": negative,
            "lessons_learned": [],
            "source": {
                "repository": repo.repository,
                "url": source_url,
                "author": repo.author,
                "license": repo.license,
                "path": relative.as_posix(),
                "commit": repo.commit,
                "retrieved_at": _now(),
                "content_sha256": hashlib.sha256(code.encode("utf-8")).hexdigest(),
                "usage_note": repo.usage_note,
                "extractor_version": INGESTION_VERSION,
            },
            "source_urls": [source_url] if source_url else [],
            "source_repository": repo.repository,
            "author": repo.author,
            "license": repo.license,
            "verification": {
                "status": "imported",
                "tested": False,
                "notes": "Extracted from a documented script; not executed.",
                "evidence": "",
                "updated_at": _now(),
            },
            "validation_status": "unverified",
            "validation_notes": (
                "Script was parsed but not executed. Dynamic validation requires an "
                "authorized challenge environment."
            ),
            "playbook_type": "script",
            "when": {
                "signals": _unique([name, category, *infer_technologies(code)], limit=10),
                "services": infer_services(code),
                "os": "",
            },
        }
    )


def notebook_markdown(path: Path, *, max_cells: int = 80) -> str:
    """Convert a Jupyter notebook into a Markdown document without executing it."""
    try:
        data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    except (OSError, json.JSONDecodeError):
        return ""
    cells = data.get("cells") if isinstance(data, dict) else None
    if not isinstance(cells, list) or not cells or len(cells) > max_cells:
        return ""
    language = (
        ((data.get("metadata") or {}).get("kernelspec") or {}).get("language")
        or "python"
    )
    stem = path.stem
    title_source = path.parent.name if stem.lower() in {
        "main", "index", "readme", "solve", "solution", "exploit", "writeup"
    } else stem
    title = title_source.replace("_", " ").replace("-", " ").strip().title()
    body: list[str] = []
    for cell in cells:
        if not isinstance(cell, dict):
            continue
        source = cell.get("source", "")
        if isinstance(source, list):
            source = "".join(str(item) for item in source)
        source = str(source).strip()
        if not source:
            continue
        kind = str(cell.get("cell_type") or "")
        if kind == "markdown":
            body.extend([source, ""])
        elif kind == "code":
            fence = str(language or "python").lower()
            if fence not in {"python", "bash", "sh", "javascript", "js", "ruby", "php", "sql"}:
                fence = "text"
            body.extend([f"```{fence}", source, "```", ""])
    text = "\n".join(body).strip()
    if not re.search(r"(?m)^#\s+\S", text):
        text = f"# {title}\n\n{text}"
    return text.strip() + "\n"


def _auto_mode(relative: Path) -> str:
    first = relative.parts[0].lower() if relative.parts else ""
    if first.startswith("ctf-") or first in {"solve-challenge", "ctf-writeup"}:
        return "technique"
    return "writeup"


def ingest_repository(
    store: PlaybookStore,
    repository: str | Path,
    *,
    limit: int = 50,
    category: str = "",
    force_category: str = "",
    mode: str = "auto",
    include: str = "",
    include_scripts: bool = False,
    include_root_readme: bool = False,
    include_documents: bool = True,
    max_document_mb: int = 50,
    max_document_pages: int = DEFAULT_MAX_PAGES,
    ocr: str = "auto",
    repository_label: str = "",
    source_url_map: dict[str, str] | None = None,
    source_path_map: dict[str, str] | None = None,
    paths: list[str] | None = None,
    force: bool = False,
    dry_run: bool = False,
    reset: bool = False,
) -> dict[str, Any]:
    """Extract and import playbooks from a local repository checkout."""
    started = time.time()
    force = bool(force or reset)
    root = Path(repository).expanduser().resolve()
    if not root.is_dir():
        raise PlaybookError(f"repository not found: {root}")
    repo = repo_info(root)
    if repository_label:
        repo.repository = repository_label
    source_url_map = source_url_map or {}
    source_path_map = source_path_map or {}
    checkpoint_path = _checkpoint_path(store.settings.data_dir, repo)
    checkpoint = {"version": 1, "files": {}, "updated_at": _now()} if reset else _load_checkpoint(checkpoint_path)
    checkpoint["repository"] = repo.repository
    checkpoint["commit"] = repo.commit
    checkpoint["license"] = repo.license
    previous_extractor = checkpoint.get("extractor_version")
    extractor_changed = bool(
        previous_extractor and previous_extractor != INGESTION_VERSION
    )
    checkpoint["extractor_version"] = INGESTION_VERSION

    report: dict[str, Any] = {
        "ok": True,
        "repository": repo.repository,
        "path": str(root),
        "commit": repo.commit,
        "license": repo.license,
        "mode": mode,
        "include": include,
        "include_scripts": include_scripts,
        "include_root_readme": include_root_readme,
        "include_documents": include_documents,
        "max_document_mb": max_document_mb,
        "max_document_pages": max_document_pages,
        "ocr": ocr,
        "force_category": force_category,
        "force": force,
        "dry_run": dry_run,
        "discovered": 0,
        "candidates": 0,
        "imported": 0,
        "updated": 0,
        "writeups": 0,
        "previewed": 0,
        "cached": 0,
        "language_skipped": 0,
        "notebooks_discovered": 0,
        "notebooks_skipped": 0,
        "scripts_discovered": 0,
        "pdf_discovered": 0,
        "pdf_processed": 0,
        "html_discovered": 0,
        "html_processed": 0,
        "documents_skipped": 0,
        "ocr_used": 0,
        "ocr_required": 0,
        "by_format": {},
        "duplicates": 0,
        "near_duplicates": 0,
        "merged": 0,
        "techniques_created": 0,
        "techniques_updated": 0,
        "unverified": 0,
        "writeups_processed": 0,
        "writeup_only": 0,
        "writeup_chunks": 0,
        "validation_results": {},
        "rejected": 0,
        "static_checked": 0,
        "static_passed": 0,
        "static_failed": 0,
        "by_category": {},
        "playbooks": [],
        "errors": [],
        "warnings": [],
        "checkpoint": str(checkpoint_path),
    }
    files = list(_iter_markdown(root, include_root_readme=include_root_readme))
    if include_scripts:
        files.extend(_iter_scripts(root))
    if include_documents:
        files.extend(_iter_extra_documents(root, max_document_mb=max_document_mb))
    files = sorted(set(files))
    if include:
        files = [
            path
            for path in files
            if fnmatch.fnmatch(path.relative_to(root).as_posix(), include)
        ]
    if paths:
        wanted = {Path(item).as_posix() for item in paths}
        files = [
            path for path in files if path.relative_to(root).as_posix() in wanted
        ]
        report["explicit_paths"] = len(wanted)
    report["discovered"] = len(files)
    for path in files:
        relative = path.relative_to(root)
        if _skip_language_variant(path):
            report["language_skipped"] += 1
            checkpoint["files"][relative.as_posix()] = {
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "status": "skipped",
                "reason": "language_variant",
                "updated_at": _now(),
            }
            continue
        if limit and (
            report["imported"]
            + report["updated"]
            + report["previewed"]
            + report["merged"]
        ) >= limit:
            report["limit_reached"] = True
            break
        try:
            digest = _file_sha256(path)
        except OSError as exc:
            report["errors"].append({"path": relative.as_posix(), "error": str(exc)})
            continue
        cached = checkpoint["files"].get(relative.as_posix())
        if (
            not force
            and not extractor_changed
            and cached
            and cached.get("sha256") == digest
            and cached.get("status") in {"imported", "updated", "skipped", "writeup_indexed"}
        ):
            report["cached"] += 1
            continue
        text_override = ""
        if path.suffix.lower() == ".ipynb":
            report["notebooks_discovered"] += 1
            text_override = notebook_markdown(path)
            if not text_override:
                report["notebooks_skipped"] += 1
                checkpoint["files"][relative.as_posix()] = {
                    "sha256": digest,
                    "status": "skipped",
                    "reason": "notebook_too_large_or_invalid",
                    "updated_at": _now(),
                }
                continue
        document_context: dict[str, Any] = {}
        document_format = detect_document_format(path=path)
        source_url_override = source_url_map.get(relative.as_posix(), "")
        source_path_override = source_path_map.get(relative.as_posix(), "")
        if source_path_override:
            document_context["source_path"] = source_path_override
        if document_format in {"pdf", "html"}:
            report[f"{document_format}_discovered"] += 1
            try:
                extraction = extract_document(
                    path,
                    source_url=source_url_override,
                    ocr=ocr,
                    max_pages=max_document_pages,
                )
            except DocumentError as exc:
                report["documents_skipped"] += 1
                report["rejected"] += 1
                if exc.code == "ocr_required":
                    report["ocr_required"] += 1
                report["errors"].append(
                    {
                        "path": relative.as_posix(),
                        "format": document_format,
                        "error": f"{exc.code}: {exc}",
                        "hint": exc.hint,
                    }
                )
                checkpoint["files"][relative.as_posix()] = {
                    "sha256": digest,
                    "format": document_format,
                    "status": "error",
                    "error": f"{exc.code}: {exc}",
                    "updated_at": _now(),
                }
                if not dry_run:
                    _write_checkpoint(checkpoint_path, checkpoint)
                continue
            text_override = extraction.markdown
            document_context = extraction.context()
            if source_path_override:
                document_context["source_path"] = source_path_override
            if extraction.source_url:
                source_url_override = source_url_override or extraction.source_url
            if extraction.ocr.get("used"):
                report["ocr_used"] += 1
            if extraction.text_chars < 40 or extraction.confidence <= 0.3:
                report["documents_skipped"] += 1
                if document_format == "pdf":
                    report["ocr_required"] += 1
                report["warnings"].append(
                    {
                        "path": relative.as_posix(),
                        "format": document_format,
                        "warning": "insufficient extracted text; document was not converted",
                        "details": extraction.warnings[:5],
                    }
                )
                checkpoint["files"][relative.as_posix()] = {
                    "sha256": digest,
                    "format": document_format,
                    "status": "skipped",
                    "reason": "insufficient_extracted_text",
                    "warnings": extraction.warnings,
                    "updated_at": _now(),
                }
                if not dry_run:
                    _write_checkpoint(checkpoint_path, checkpoint)
                continue
            report[f"{document_format}_processed"] += 1
        selected_mode = mode
        if mode == "auto":
            selected_mode = _auto_mode(relative)
        is_script = path.suffix.lower() in {".py", ".sh", ".bash", ".ps1", ".c"}
        try:
            if is_script:
                report["scripts_discovered"] += 1
                playbook = extract_script_playbook(
                    path,
                    repo,
                    relative=relative,
                    category_override=force_category,
                )
                playbooks = [playbook] if playbook else []
            elif selected_mode == "technique":
                playbooks = extract_technique_playbooks(
                    path,
                    repo,
                    relative=relative,
                    category_override=force_category,
                    text_override=text_override,
                    source_url_override=source_url_override,
                    document_context=document_context,
                )
            else:
                playbook = extract_writeup(
                    path,
                    repo,
                    relative=relative,
                    category_override=force_category,
                    text_override=text_override,
                    source_url_override=source_url_override,
                    document_context=document_context,
                )
                playbooks = [playbook] if playbook else []
        except Exception as exc:  # noqa: BLE001
            report["rejected"] += 1
            report["errors"].append({"path": relative.as_posix(), "error": f"{type(exc).__name__}: {exc}"})
            checkpoint["files"][relative.as_posix()] = {
                "sha256": digest,
                "status": "error",
                "error": f"{type(exc).__name__}: {exc}",
                "updated_at": _now(),
            }
            if not dry_run:
                _write_checkpoint(checkpoint_path, checkpoint)
            continue
        if not playbooks:
            # A short or non-spoiler note often yields no quality playbook, but
            # its text is still useful for retrieval. In write-up mode, index
            # the document instead of discarding it.
            if (
                selected_mode == "writeup"
                and path.suffix.lower() in {".md", ".markdown", ".txt"}
            ):
                if dry_run:
                    report["writeup_only"] = report.get("writeup_only", 0) + 1
                    checkpoint["files"][relative.as_posix()] = {
                        "sha256": digest,
                        "status": "would_index_writeup",
                        "updated_at": _now(),
                    }
                    continue
                try:
                    chunks = store.ingest_writeup(
                        path,
                        category=force_category or category,
                    )
                except Exception as exc:  # noqa: BLE001
                    report["errors"].append(
                        {
                            "path": relative.as_posix(),
                            "error": f"writeup_index: {type(exc).__name__}: {exc}",
                        }
                    )
                else:
                    report["writeup_only"] = report.get("writeup_only", 0) + 1
                    report["writeup_chunks"] = report.get("writeup_chunks", 0) + len(chunks)
                    checkpoint["files"][relative.as_posix()] = {
                        "sha256": digest,
                        "status": "writeup_indexed",
                        "chunks": len(chunks),
                        "updated_at": _now(),
                    }
                    _write_checkpoint(checkpoint_path, checkpoint)
                    continue
            report["rejected"] += 1
            checkpoint["files"][relative.as_posix()] = {
                "sha256": digest,
                "status": "skipped",
                "reason": "no_quality_playbook",
                "updated_at": _now(),
            }
            if not dry_run:
                _write_checkpoint(checkpoint_path, checkpoint)
            continue
        for playbook in playbooks:
            if category and normalize_category(category) != normalize_category(playbook.get("category", "")):
                continue
            report["candidates"] += 1
            incoming_source = playbook.setdefault("source", {})
            static_validation = static_validate_playbook(playbook)
            incoming_source["static_validation"] = static_validation
            if static_validation["checked"]:
                verification = playbook.setdefault("verification", {})
                note = str(verification.get("notes") or "").strip()
                if "Static parse check" not in note:
                    verification["notes"] = (
                        f"{note} Static parse check: {static_validation['passed']}/"
                        f"{static_validation['checked']} snippets parsed; none executed."
                    ).strip()
            fingerprint = playbook_fingerprint(playbook)
            incoming_source["playbook_sha256"] = fingerprint
            validation = validate_playbook(playbook)
            if not validation["ok"]:
                report["rejected"] += 1
                report["errors"].append(
                    {"path": relative.as_posix(), "name": playbook.get("name"), "error": validation["errors"]}
                )
                continue
            existing = store.find_playbook_by_source(
                repository=repo.repository or str(root),
                path=relative.as_posix(),
                url=incoming_source.get("url", ""),
            )
            fingerprint_match = None
            if not existing:
                fingerprint_match = store.find_playbook_by_fingerprint(fingerprint)
                existing = fingerprint_match
            existing_source = (existing or {}).get("source") or {}
            same_source = bool(
                existing
                and existing_source.get("repository") == incoming_source.get("repository")
                and existing_source.get("path") == incoming_source.get("path")
            )
            same_extractor = (
                existing_source.get("extractor_version")
                == incoming_source.get("extractor_version")
            )
            source_changed = bool(
                same_source
                and (
                    force
                    or existing_source.get("extractor_version")
                    != incoming_source.get("extractor_version")
                    or existing_source.get("document_sha256")
                    != incoming_source.get("document_sha256")
                )
            )
            duplicate = bool(
                existing
                and not source_changed
                and (
                    fingerprint_match
                    or (
                        same_extractor
                        and existing_source.get("playbook_sha256") == fingerprint
                    )
                    or (
                        not same_source
                        and incoming_source.get("content_sha256")
                        and existing_source.get("content_sha256") == incoming_source.get("content_sha256")
                    )
                )
            )
            if duplicate:
                report["duplicates"] += 1
                checkpoint["files"][relative.as_posix()] = {
                    "sha256": digest,
                    "status": "imported",
                    "format": document_format if document_format in {"pdf", "html"} else "markdown",
                    "playbook_id": existing["id"],
                    "updated_at": _now(),
                }
                if not dry_run:
                    _write_checkpoint(checkpoint_path, checkpoint)
                continue
            if dry_run:
                report["previewed"] += 1
                static = static_validation
                for key in ("checked", "passed", "failed"):
                    report[f"static_{key}"] += static[key]
                report["playbooks"].append(
                    {
                        "name": playbook.get("name"),
                        "category": playbook.get("category"),
                        "subcategory": playbook.get("subcategory"),
                        "steps": len(playbook.get("phases", [])),
                        "source": (playbook.get("source") or {}).get("url"),
                        "verification": (playbook.get("verification") or {}).get("status"),
                        "static_validation": static,
                    }
                )
                continue
            merge_target = existing
            near_match = False
            if not merge_target:
                merge_target = store.find_near_duplicate(playbook)
                near_match = merge_target is not None
            try:
                if merge_target:
                    merged = store.merge_playbook(
                        merge_target,
                        playbook,
                        source_url=incoming_source.get("url", ""),
                        replace_steps=same_source,
                    )
                    saved = merged["playbook"]
                    report["merged"] += 1
                    if near_match:
                        report["near_duplicates"] += 1
                    if existing:
                        report["updated"] += 1
                        report["techniques_updated"] += 1
                else:
                    destination = (
                        store.settings.knowledge_dir
                        / "playbooks"
                        / "imported"
                        / f"{playbook['id']}.json"
                    )
                    saved = store.save_playbook(playbook, path=destination)
                    report["imported"] += 1
                    report["techniques_created"] += 1
                try:
                    export_companion_writeup(store, saved)
                    report["writeups"] = report.get("writeups", 0) + 1
                except Exception as exc:  # noqa: BLE001
                    report["errors"].append(
                        {
                            "path": relative.as_posix(),
                            "name": playbook.get("name"),
                            "error": f"writeup export: {type(exc).__name__}: {exc}",
                        }
                    )
            except Exception as exc:  # noqa: BLE001
                report["rejected"] += 1
                report["errors"].append(
                    {"path": relative.as_posix(), "name": playbook.get("name"), "error": str(exc)}
                )
                continue
            validation_status = str(saved.get("validation_status") or "unverified")
            report["validation_results"][validation_status] = (
                report["validation_results"].get(validation_status, 0) + 1
            )
            if validation_status == "unverified":
                report["unverified"] += 1
            for key in ("checked", "passed", "failed"):
                report[f"static_{key}"] += static_validation[key]
            category_name = saved.get("schema_category") or saved.get("category") or "unknown"
            report["by_category"][category_name] = report["by_category"].get(category_name, 0) + 1
            saved_format = str((saved.get("source") or {}).get("format") or "markdown")
            report["by_format"][saved_format] = report["by_format"].get(saved_format, 0) + 1
            report["playbooks"].append(
                {
                    "id": saved["id"],
                    "technique_id": saved.get("technique_id"),
                    "name": saved["name"],
                    "category": category_name,
                    "subcategory": saved.get("subcategory"),
                    "steps": len(saved.get("steps", [])),
                    "source": (saved.get("source") or {}).get("url"),
                    "source_path": (saved.get("source") or {}).get("path"),
                    "format": (saved.get("source") or {}).get("format"),
                    "page_refs": (saved.get("source") or {}).get("page_refs", []),
                    "validation_status": validation_status,
                }
            )
            checkpoint["files"][relative.as_posix()] = {
                "sha256": digest,
                "status": "imported",
                "format": document_format if document_format in {"pdf", "html"} else "markdown",
                "playbook_id": saved["id"],
                "updated_at": _now(),
            }
            if not dry_run:
                _write_checkpoint(checkpoint_path, checkpoint)
    if not dry_run:
        _write_checkpoint(checkpoint_path, checkpoint)
    report["writeups_processed"] = max(
        0,
        report["discovered"]
        - report["cached"]
        - report["language_skipped"],
    )
    report["total_techniques"] = store.count_playbooks()
    if report["errors"]:
        log_path = _append_ingestion_errors(
            store,
            [
                {
                    "repository": repo.repository,
                    "path": item.get("path", ""),
                    "name": item.get("name", ""),
                    "error": str(item.get("error", ""))[:1000],
                }
                for item in report["errors"]
            ],
        )
        if log_path:
            report["error_log"] = log_path
    report["elapsed_seconds"] = round(time.time() - started, 2)
    report["ok"] = not report["errors"]
    return report


def _staging_copy(source: Path, staging: Path) -> Path:
    name = re.sub(r"[^A-Za-z0-9._-]+", "-", source.name).strip(".-") or "document"
    target = staging / name
    shutil.copy2(source, target)
    return target


def ingest_document_path(
    store: PlaybookStore,
    path: str | Path,
    *,
    source_url: str = "",
    category: str = "",
    force_category: str = "",
    mode: str = "writeup",
    ocr: str = "auto",
    max_document_mb: int = 50,
    max_document_pages: int = DEFAULT_MAX_PAGES,
    repository_label: str = "",
    force: bool = False,
    dry_run: bool = False,
    reset: bool = False,
) -> dict[str, Any]:
    """Ingest one local PDF, HTML, notebook, or Markdown write-up."""
    source = Path(path).expanduser().resolve()
    if not source.is_file():
        raise PlaybookError(f"document not found: {source}")
    suffix = source.suffix.lower()
    if suffix not in {".pdf", ".html", ".htm", ".xhtml", ".md", ".markdown", ".ipynb"}:
        raise PlaybookError(
            "unsupported document extension; use pdf, html, htm, md, markdown, or ipynb"
        )
    if source.stat().st_size > max(1, max_document_mb) * 1024 * 1024:
        raise PlaybookError(f"document is larger than {max_document_mb} MB")
    with tempfile.TemporaryDirectory(prefix="ctf-hunter-document-") as temporary:
        staging = Path(temporary)
        target = _staging_copy(source, staging)
        label = repository_label or (
            f"local/{_slug(source.parent.name)}-"
            f"{hashlib.sha1(str(source).encode()).hexdigest()[:10]}"
        )
        report = ingest_repository(
            store,
            staging,
            limit=1,
            category=category,
            force_category=force_category or category,
            mode=mode,
            include=target.name,
            include_documents=True,
            max_document_mb=max_document_mb,
            max_document_pages=max_document_pages,
            ocr=ocr,
            repository_label=label,
            source_url_map={target.name: source_url} if source_url else {},
            source_path_map={target.name: str(source)},
            force=force,
            dry_run=dry_run,
            reset=reset,
        )
        report["source_kind"] = "file"
        report["source"] = str(source)
        report["format"] = detect_document_format(path=source)
        report["original_path"] = str(source)
        return report


def ingest_folder(
    store: PlaybookStore,
    folder: str | Path,
    *,
    category: str = "",
    force_category: str = "",
    mode: str = "auto",
    include: str = "",
    limit: int = 50,
    include_documents: bool = True,
    include_scripts: bool = False,
    max_document_mb: int = 50,
    max_document_pages: int = DEFAULT_MAX_PAGES,
    ocr: str = "auto",
    force: bool = False,
    dry_run: bool = False,
    reset: bool = False,
) -> dict[str, Any]:
    """Ingest every supported write-up in a local folder."""
    root = Path(folder).expanduser().resolve()
    if not root.is_dir():
        raise PlaybookError(f"folder not found: {root}")
    label = f"local/{_slug(root.name)}-{hashlib.sha1(str(root).encode()).hexdigest()[:10]}"
    report = ingest_repository(
        store,
        root,
        limit=max(0, int(limit)),
        category=category,
        force_category=force_category or category,
        mode=mode,
        include=include,
        include_scripts=include_scripts,
        include_documents=include_documents,
        max_document_mb=max_document_mb,
        max_document_pages=max_document_pages,
        ocr=ocr,
        repository_label=label,
        force=force,
        dry_run=dry_run,
        reset=reset,
    )
    report["source_kind"] = "folder"
    report["source"] = str(root)
    return report


def ingest_url(
    store: PlaybookStore,
    url: str,
    *,
    category: str = "",
    force_category: str = "",
    mode: str = "writeup",
    expected_format: str = "",
    ocr: str = "auto",
    timeout: int = 30,
    max_document_mb: int = 50,
    max_document_pages: int = DEFAULT_MAX_PAGES,
    repository_label: str = "",
    force: bool = False,
    dry_run: bool = False,
    reset: bool = False,
) -> dict[str, Any]:
    """Download one public PDF/HTML URL into a temporary workspace and ingest it."""
    parsed = urlparse(url or "")
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise PlaybookError("only http(s) document URLs are supported")
    with tempfile.TemporaryDirectory(prefix="ctf-hunter-url-") as temporary:
        staging = Path(temporary)
        try:
            downloaded = download_document(
                url,
                staging,
                timeout=timeout,
                max_bytes=max(1, max_document_mb) * 1024 * 1024,
            )
        except DocumentError as exc:
            raise PlaybookError(f"{exc.code}: {exc}") from exc
        head = downloaded.path.open("rb").read(8192)
        detected = detect_document_format(
            path=downloaded.path,
            data=head,
            content_type=downloaded.content_type,
            url=downloaded.final_url,
        )
        if expected_format and detected != expected_format:
            raise PlaybookError(
                f"expected {expected_format} but downloaded content looks like {detected}"
            )
        safe_url = safe_source_url(downloaded.final_url)
        label = repository_label or (
            f"url/{_slug(parsed.hostname)}-"
            f"{hashlib.sha1(url.encode()).hexdigest()[:10]}"
        )
        report = ingest_repository(
            store,
            staging,
            limit=1,
            category=category,
            force_category=force_category or category,
            mode=mode,
            include=downloaded.path.name,
            include_documents=True,
            max_document_mb=max_document_mb,
            max_document_pages=max_document_pages,
            ocr=ocr,
            repository_label=label,
            source_url_map={downloaded.path.name: safe_url},
            source_path_map={downloaded.path.name: safe_url},
            force=force,
            dry_run=dry_run,
            reset=reset,
        )
        report.update(
            {
                "source_kind": "url",
                "source": safe_source_url(url),
                "final_url": safe_url,
                "content_type": downloaded.content_type,
                "downloaded_bytes": downloaded.bytes,
                "download_sha256": downloaded.sha256,
                "format": detected,
            }
        )
        return report


def ingest_github_release_assets(
    store: PlaybookStore,
    repository: str,
    *,
    max_assets: int = 10,
    max_document_mb: int = 50,
    category: str = "",
    force_category: str = "",
    mode: str = "writeup",
    ocr: str = "auto",
    dry_run: bool = False,
    reset: bool = False,
    token: str = "",
) -> dict[str, Any]:
    """Ingest PDF/HTML assets attached to a GitHub repository's releases."""
    owner, name = _github_slug(repository)
    if not owner or not name:
        raise PlaybookError("only https://github.com/owner/repo URLs are supported")
    releases = _github_api(f"/repos/{owner}/{name}/releases?per_page=20", token)
    if not isinstance(releases, list):
        raise PlaybookError("unexpected GitHub releases response")
    assets: list[dict[str, Any]] = []
    for release in releases:
        if not isinstance(release, dict):
            continue
        for asset in release.get("assets") or []:
            if not isinstance(asset, dict):
                continue
            asset_name = str(asset.get("name") or "")
            if Path(asset_name).suffix.lower() not in {".pdf", ".html", ".htm"}:
                continue
            size = int(asset.get("size") or 0)
            if size and size > max(1, max_document_mb) * 1024 * 1024:
                continue
            assets.append(
                {
                    "name": asset_name,
                    "url": asset.get("browser_download_url") or "",
                    "size": size,
                    "release": release.get("tag_name") or release.get("name") or "",
                }
            )
            if len(assets) >= max(1, min(int(max_assets), 50)):
                break
        if len(assets) >= max(1, min(int(max_assets), 50)):
            break
    reports: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []
    for asset in assets:
        if not asset["url"]:
            continue
        try:
            report = ingest_url(
                store,
                asset["url"],
                category=category,
                force_category=force_category,
                mode=mode,
                ocr=ocr,
                max_document_mb=max_document_mb,
                repository_label=f"github-release/{owner}/{name}",
                dry_run=dry_run,
                reset=reset,
            )
            report["release"] = asset["release"]
            report["asset"] = asset["name"]
            reports.append(report)
        except Exception as exc:  # noqa: BLE001
            errors.append(
                {
                    "asset": asset["name"],
                    "url": asset["url"],
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )
    totals: dict[str, int] = {}
    for report in reports:
        for key, value in report.items():
            if key in {
                "discovered",
                "candidates",
                "imported",
                "updated",
                "previewed",
                "cached",
                "duplicates",
                "merged",
                "techniques_created",
                "techniques_updated",
                "rejected",
            } and isinstance(value, (int, float)):
                totals[key] = totals.get(key, 0) + int(value)
    return {
        "ok": not errors,
        "repository": f"{owner}/{name}",
        "assets_discovered": len(assets),
        "assets_ingested": len(reports),
        "results": reports,
        "errors": errors,
        "totals": totals,
        "repository_url": f"https://github.com/{owner}/{name}",
    }


_REPO_SIGNAL_RE = re.compile(
    r"(?i)(ctf|write-?ups?|hackthebox|htb|tryhackme|thm|security|pwn|crypto|forensics|reverse|web|osint)"
)
_REPO_EXCLUDE_RE = re.compile(
    r"(?i)(profile|dotfiles|portfolio|website|github\.io|bounty|challenge-writing|exploit-page|template|bot|tool|roadmap|cs-notes|vulnerable-code|devops)"
)


def _github_api(path: str, token: str = "") -> Any:
    url = "https://api.github.com" + path
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "ctf-hunter-mcp/0.1",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read(4 * 1024 * 1024))
    except urllib.error.HTTPError as exc:
        body = exc.read(1000).decode("utf-8", errors="replace")
        raise PlaybookError(f"GitHub API HTTP {exc.code}: {body}") from exc
    except (urllib.error.URLError, OSError) as exc:
        raise PlaybookError(f"GitHub API unreachable: {exc}") from exc


def _repo_is_candidate(repo: dict) -> bool:
    if repo.get("fork") or repo.get("archived") or repo.get("private"):
        return False
    name = str(repo.get("name") or "")
    description = str(repo.get("description") or "")
    topics = " ".join(str(item) for item in (repo.get("topics") or []))
    text = f"{name} {description} {topics}"
    if _REPO_EXCLUDE_RE.search(text):
        return False
    return bool(_REPO_SIGNAL_RE.search(text))


def list_github_account_repositories(
    account: str,
    *,
    max_repos: int = 10,
    max_repo_kb: int = 50_000,
    token: str = "",
) -> list[dict[str, Any]]:
    """Discover likely CTF/write-up repositories for a GitHub account."""
    account = (account or "").strip()
    if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", account):
        raise PlaybookError("invalid GitHub account name")
    repositories: list[dict[str, Any]] = []
    page = 1
    while page <= 3 and len(repositories) < max_repos:
        data = _github_api(
            f"/users/{account}/repos?per_page=100&type=owner&sort=updated&page={page}",
            token,
        )
        if not isinstance(data, list):
            raise PlaybookError("unexpected GitHub API response")
        for repo in data:
            if not isinstance(repo, dict):
                continue
            size = int(repo.get("size") or 0)
            if size <= 0 or size > max_repo_kb:
                continue
            if not _repo_is_candidate(repo):
                continue
            repositories.append(
                {
                    "full_name": repo.get("full_name"),
                    "html_url": repo.get("html_url"),
                    "clone_url": repo.get("clone_url"),
                    "description": repo.get("description") or "",
                    "size_kb": size,
                    "default_branch": repo.get("default_branch"),
                    "updated_at": repo.get("updated_at"),
                    "license": ((repo.get("license") or {}).get("spdx_id") or ""),
                }
            )
            if len(repositories) >= max_repos:
                break
        if len(data) < 100:
            break
        page += 1
    return repositories


def ingest_github_account(
    store: PlaybookStore,
    account: str,
    *,
    max_repos: int = 10,
    limit_per_repo: int = 10,
    max_repo_kb: int = 50_000,
    category: str = "",
    force_category: str = "",
    mode: str = "auto",
    include: str = "",
    include_scripts: bool = False,
    include_documents: bool = True,
    max_document_mb: int = 50,
    max_document_pages: int = DEFAULT_MAX_PAGES,
    ocr: str = "auto",
    dry_run: bool = False,
    reset: bool = False,
    refresh: bool = False,
    token: str = "",
) -> dict[str, Any]:
    """Discover and ingest the useful write-up repositories of a GitHub account."""
    started = time.time()
    repositories = list_github_account_repositories(
        account,
        max_repos=max_repos,
        max_repo_kb=max_repo_kb,
        token=token,
    )
    reports: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []
    for repo in repositories:
        try:
            source = clone_github_repository(
                repo["clone_url"],
                store.settings.data_dir / "ingestion" / "repos",
                refresh=refresh,
            )
            report = ingest_repository(
                store,
                source,
                limit=max(0, int(limit_per_repo)),
                category=category,
                force_category=force_category,
                mode=mode,
                include=include,
                include_scripts=include_scripts,
                include_documents=include_documents,
                max_document_mb=max_document_mb,
                max_document_pages=max_document_pages,
                ocr=ocr,
                dry_run=dry_run,
                reset=reset,
            )
            report["repository_url"] = repo.get("html_url", "")
            report["repository_size_kb"] = repo.get("size_kb", 0)
            reports.append(report)
        except Exception as exc:  # noqa: BLE001
            errors.append(
                {
                    "repository": repo.get("full_name", ""),
                    "url": repo.get("html_url", ""),
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )
    totals = {
        key: sum(int(report.get(key, 0) or 0) for report in reports)
        for key in (
            "discovered",
            "candidates",
            "previewed",
            "imported",
            "updated",
            "writeups",
            "cached",
            "duplicates",
            "near_duplicates",
            "merged",
            "techniques_created",
            "techniques_updated",
            "unverified",
            "writeups_processed",
            "rejected",
            "static_checked",
            "static_passed",
            "static_failed",
        )
    }
    report = {
        "ok": not errors,
        "account": account,
        "repos_discovered": len(repositories),
        "repos_ingested": len(reports),
        "repos": reports,
        "errors": errors,
        "totals": totals,
        "elapsed_seconds": round(time.time() - started, 2),
        "filters": {
            "max_repos": max_repos,
            "limit_per_repo": limit_per_repo,
            "max_repo_kb": max_repo_kb,
            "mode": mode,
            "refresh": refresh,
        },
    }
    try:
        reports_dir = store.settings.reports_dir
        reports_dir.mkdir(parents=True, exist_ok=True)
        report_path = reports_dir / f"github-ingest-{_slug(account)}-{int(time.time())}.json"
        report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        report["report_path"] = str(report_path)
    except OSError as exc:
        report["report_error"] = str(exc)
    if errors:
        log_path = _append_ingestion_errors(
            store, [{"account": account, **error} for error in errors]
        )
        if log_path:
            report["error_log"] = log_path
    return report


def github_ingestion_status(
    store: PlaybookStore, *, limit: int = 10
) -> dict[str, Any]:
    """Summarize ingestion reports, checkpoints, and recent errors."""
    reports: list[dict[str, Any]] = []
    report_paths = sorted(
        store.settings.reports_dir.glob("github-ingest-*.json"),
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )[: max(1, int(limit))]
    for path in report_paths:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            reports.append({"report": path.name, "error": str(exc)})
            continue
        totals = data.get("totals") or {}
        entry: dict[str, Any] = {
            "report": path.name,
            "generated_at": data.get("generated_at", ""),
            "totals": totals,
        }
        if data.get("account"):
            entry["account"] = data["account"]
            entry["repos"] = data.get("repos_ingested", len(data.get("repos") or []))
        elif isinstance(data.get("reports"), list):
            entry["repositories"] = [
                item.get("repository") or item.get("account")
                for item in data["reports"]
                if isinstance(item, dict)
            ]
            entry["repos"] = len(entry["repositories"])
        reports.append(entry)

    checkpoint_dir = store.settings.data_dir / "ingestion" / "checkpoints"
    checkpoints: list[dict[str, Any]] = []
    status_counts: dict[str, int] = {}
    format_counts: dict[str, int] = {}
    tracked_files = 0
    repositories: set[str] = set()
    for path in sorted(checkpoint_dir.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        files = data.get("files") if isinstance(data.get("files"), dict) else {}
        counts: dict[str, int] = {}
        for file_path, item in files.items():
            item = item or {}
            status = str(item.get("status") or "unknown")
            counts[status] = counts.get(status, 0) + 1
            status_counts[status] = status_counts.get(status, 0) + 1
            item_format = str(item.get("format") or "")
            if not item_format:
                item_format = (
                    "pdf"
                    if file_path.lower().endswith(".pdf")
                    else "html"
                    if file_path.lower().endswith((".html", ".htm"))
                    else "markdown"
                )
            format_counts[item_format] = format_counts.get(item_format, 0) + 1
        tracked_files += len(files)
        repository = str(data.get("repository") or path.stem)
        repositories.add(repository)
        checkpoints.append(
            {
                "repository": repository,
                "commit": data.get("commit", ""),
                "license": data.get("license", ""),
                "files": len(files),
                "statuses": counts,
                "updated_at": data.get("updated_at", ""),
            }
        )

    error_log = store.settings.data_dir / "ingestion" / "errors.jsonl"
    recent_errors: list[dict[str, Any]] = []
    if error_log.is_file():
        try:
            lines = error_log.read_text(encoding="utf-8", errors="replace").splitlines()[-10:]
        except OSError:
            lines = []
        for line in lines:
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                continue
            recent_errors.append(
                {
                    "at": item.get("at", ""),
                    "account": item.get("account", ""),
                    "repository": item.get("repository", ""),
                    "error": str(item.get("error", ""))[:300],
                }
            )
    try:
        with store._connect() as conn:  # noqa: SLF001 - read-only status query
            technique_index_count = int(
                conn.execute("SELECT COUNT(*) FROM technique_index").fetchone()[0]
            )
    except Exception:
        technique_index_count = 0
    return {
        "ok": True,
        "reports": reports,
        "checkpoints": checkpoints,
        "checkpoint_count": len(checkpoints),
        "tracked_files": tracked_files,
        "statuses": status_counts,
        "formats": format_counts,
        "repositories": sorted(repositories),
        "recent_errors": recent_errors,
        "error_log": str(error_log) if error_log.is_file() else "",
        "technique_count": store.count_playbooks(),
        "technique_index_count": technique_index_count,
    }


def clone_github_repository(
    url: str, destination_root: Path, *, refresh: bool = False
) -> Path:
    """Clone or refresh a GitHub repository shallowly; never executes its code."""
    owner, name = _github_slug(url)
    if not owner or not name:
        raise PlaybookError("only https://github.com/owner/repo URLs are supported")
    destination = destination_root / f"{owner}_{name}"
    if destination.is_dir():
        if refresh:
            fetched = subprocess.run(
                ["git", "-C", str(destination), "fetch", "--depth", "1", "origin"],
                capture_output=True,
                text=True,
                timeout=600,
                check=False,
            )
            if fetched.returncode != 0:
                raise PlaybookError(
                    f"could not refresh {owner}/{name}: {fetched.stderr.strip()[:300]}"
                )
            reset = subprocess.run(
                ["git", "-C", str(destination), "reset", "--hard", "FETCH_HEAD"],
                capture_output=True,
                text=True,
                timeout=120,
                check=False,
            )
            if reset.returncode != 0:
                raise PlaybookError(
                    f"could not update {owner}/{name}: {reset.stderr.strip()[:300]}"
                )
        return destination
    destination_root.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(
        ["git", "clone", "--depth", "1", f"https://github.com/{owner}/{name}.git", str(destination)],
        capture_output=True,
        text=True,
        timeout=600,
        check=False,
    )
    if result.returncode != 0:
        shutil.rmtree(destination, ignore_errors=True)
        raise PlaybookError(f"could not clone {owner}/{name}: {result.stderr.strip()[:300]}")
    return destination


def repository_summary(root: Path) -> dict[str, Any]:
    repo = repo_info(root)
    files = list(_iter_markdown(root))
    return {
        "repository": repo.repository,
        "path": str(root),
        "commit": repo.commit,
        "license": repo.license,
        "markdown_files": len(files),
        "writeup_candidates": sum(
            1 for path in files if _WRITEUP_MARKERS.search(path.read_text(encoding="utf-8", errors="replace")[:20000])
        ),
    }
