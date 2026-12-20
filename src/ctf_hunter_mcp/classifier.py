"""Evidence-based challenge category classification."""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path
from typing import Iterable

from .models import Category

CATEGORY_KEYWORDS: dict[str, dict[str, int]] = {
    "crypto": {
        "rsa": 4, "aes": 4, "cipher": 4, "encrypt": 3, "decrypt": 3, "xor": 4,
        "base64": 3, "base32": 3, "hex": 2, "modulus": 4, "prime": 4, "nonce": 3,
        "hash": 3, "md5": 3, "sha256": 3, "vigenere": 5, "caesar": 5, "otp": 4,
        "one-time pad": 6, "elliptic": 4, "signature": 2, "key exchange": 4,
        "frequency analysis": 5, "padding oracle": 6, "lattice": 5, "dh": 3,
    },
    "forensics": {
        "pcap": 6, "pcapng": 6, "wireshark": 5, "memory dump": 6, "volatility": 6,
        "disk image": 6, "filesystem": 4, "deleted file": 5, "carve": 4, "autopsy": 5,
        "exif": 4, "metadata": 3, "registry": 5, "evtx": 5, "log analysis": 6,
        "event log": 5, "forensic": 5, "dd image": 5,
        "seized": 4, "laptop": 3,
        "sleuthkit": 5, "timeline": 4,
        "bitlocker": 5, "ntfs": 5, "usb": 3, "network capture": 6, "traffic": 4,
    },
    "stego": {
        "stego": 8, "steganography": 8, "lsb": 8, "least significant": 7,
        "hidden": 4, "steghide": 7, "zsteg": 7, "spectrogram": 7, "audio": 4,
        "image": 2, "pixel": 4, "png": 4, "wav": 5, "exif": 3, "metadata": 3,
        "morse": 4, "whitespace": 4, "invisible": 5, "alpha channel": 6,
    },
    "web": {
        "http": 4, "https": 3, "web": 6, "website": 6, "sql injection": 8,
        "sqli": 8, "xss": 8, "ssrf": 8, "lfi": 8, "rfi": 8, "csrf": 7,
        "upload": 5, "cookie": 4, "jwt": 5, "api": 4, "login": 3, "admin": 3,
        "php": 4, "flask": 3, "django": 3, "node": 2, "nosql": 6, "graphql": 5,
        "path traversal": 7, "directory traversal": 7, "source code": 4,
        "authentication": 4, "access control": 5, "idor": 7, "ssti": 7,
    },
    "reverse": {
        "reverse engineering": 11, "reverse": 5, "binary": 4, "elf": 4, "pe32": 5,
        "decompile": 7, "disassemble": 7, "ghidra": 8, "ida": 8, "assembly": 6,
        "crackme": 8, "license": 5, "packed": 5, "pyc": 6, "firmware": 5,
        "virtual machine": 5, "bytecode": 6, "obfuscated": 5, "android": 4,
        ".apk": 6, "wasm": 6, "dotnet": 5, "java": 3, "machine code": 6,
    },
    "pwn": {
        "buffer overflow": 9, "stack buffer overflow": 4, "overflow": 6, "rop": 7,
        "ret2": 8, "heap": 7,
        "format string": 8, "canary": 5, "pie": 4, "libc": 5, "seccomp": 6,
        "shellcode": 7, "pwntools": 7, "gdb": 5, "use-after-free": 8, "uaf": 7,
        "tcache": 8, "double free": 8, "race condition": 6, "sandbox escape": 6,
        "remote service": 5, "nc ": 3, "pwn": 8,
    },
    "osint": {
        "osint": 10, "open source intelligence": 10, "username": 5, "social media": 6,
        "whois": 7, "dns": 5, "email": 4, "github": 5, "geolocation": 7,
        "find the person": 8, "company": 3, "public information": 7, "search": 3,
        "metadata": 3, "profile": 5, "subdomain": 4, "certificate transparency": 6,
        "coordinates": 8, "coordinate": 8, "location": 6, "where is this": 9,
        "identify the location": 9, "photo of the place": 8, "where he is waiting": 8,
    },
    "active-directory": {
        "active directory": 8, "adcs": 8, "certificate template": 7,
        "domain controller": 6, "domain admin": 6, "kerberos": 5,
        "ldap": 5, "bloodhound": 5, "esc1": 9, "esc8": 9,
        "dcsync": 8, "ntlm": 4, "spn": 4, "gpo": 5,
        "rubber stamp": 5, "certipy": 7, "rubeus": 7,
    },
    "misc": {
        "programming": 5, "puzzle": 5, "esolang": 8, "brainfuck": 8, "ook": 7,
        "whitespace": 4, "qr": 6, "barcode": 6, "jail": 6, "pyjail": 8, "bash jail": 8,
        "encoding": 4, "logic": 4, "game": 3, "blockchain": 6, "smart contract": 6,
        "machine learning": 4, "ai": 2, "misc": 6, "program": 4, "automation": 3,
    },
}

EXTENSION_HINTS: dict[str, list[str]] = {
    ".pcap": ["forensics"], ".pcapng": ["forensics"], ".cap": ["forensics"],
    ".raw": ["forensics"], ".dd": ["forensics"], ".img": ["forensics"],
    ".mem": ["forensics"], ".dmp": ["forensics"], ".evtx": ["forensics"],
    ".png": ["stego", "forensics"], ".jpg": ["stego", "forensics"],
    ".jpeg": ["stego", "forensics"], ".bmp": ["stego"], ".gif": ["stego"],
    ".wav": ["stego"], ".mp3": ["stego"], ".flac": ["stego"],
    ".elf": ["reverse", "pwn"], ".exe": ["reverse"], ".dll": ["reverse"],
    ".so": ["reverse", "pwn"], ".apk": ["reverse"], ".pyc": ["reverse", "misc"],
    ".wasm": ["reverse"], ".class": ["reverse"], ".jar": ["reverse"],
    ".py": ["misc", "reverse"], ".js": ["web"], ".php": ["web"],
    ".zip": ["misc", "forensics"], ".tar": ["misc"], ".gz": ["misc"],
    ".7z": ["misc"], ".rar": ["misc"], ".txt": ["crypto", "misc"],
    ".json": ["web", "misc"], ".sql": ["web", "forensics"], ".db": ["forensics"],
}

COMPLEXITY_HINTS = {
    "expert": ["kernel", "hypervisor", "browser exploit", "vm escape", "lattice", "zero day"],
    "hard": ["heap", "rop", "adcs", "kerberos", "custom vm", "obfuscated", "multi-stage"],
    "medium": ["rsa", "sql injection", "ghidra", "pcap", "stego"],
}


def score_text(text: str) -> tuple[dict[str, int], list[str]]:
    """Public keyword scorer used for lightweight text classification."""
    return _score_text(text)


# Curated high-signal terms for write-up categorization. Generic words that
# appear in nearly every write-up (http, github, image, metadata, binary, ...)
# are deliberately excluded so "auto" falls back to misc instead of guessing.
WRITEUP_CATEGORY_KEYWORDS: dict[str, tuple[str, ...]] = {
    "web": (
        "sql injection", "sqli", "xss", "ssrf", "lfi", "rfi", "csrf", "ssti",
        "idor", "jwt", "path traversal", "directory traversal", "upload",
        "access control", "authentication", "flask", "django", "nosql",
        "graphql", "cookie", "php", "source code", "admin",
    ),
    "crypto": (
        "rsa", "aes", "cipher", "decrypt", "encrypt", "modulus", "prime",
        "nonce", "xor", "elliptic", "signature", "lattice", "one-time pad",
        "padding oracle", "vigenere", "caesar", "diffie", "dh", "hash crack",
        "md5", "sha1",
    ),
    "pwn": (
        "buffer overflow", "overflow", "rop", "ret2", "heap", "format string",
        "canary", "seccomp", "shellcode", "pwntools", "use-after-free", "uaf",
        "tcache", "double free", "race condition", "sandbox escape", "libc", "pwn",
    ),
    "reverse": (
        "reverse engineering", "decompile", "disassemble", "ghidra", "ida",
        "crackme", "pyc", "virtual machine", "bytecode", "obfuscated",
        "android", ".apk", "wasm", "dotnet", "firmware", "machine code", "packed",
    ),
    "forensics": (
        "pcap", "pcapng", "wireshark", "memory dump", "volatility", "disk image",
        "filesystem", "deleted file", "carve", "autopsy", "registry", "evtx",
        "log analysis", "event log", "sleuthkit", "bitlocker", "ntfs",
        "network capture", "forensic",
    ),
    "stego": (
        "stego", "steganography", "lsb", "least significant", "steghide",
        "zsteg", "spectrogram", "alpha channel", "invisible", "morse", "whitespace",
    ),
    "osint": (
        "osint", "open source intelligence", "whois", "geolocation", "username",
        "social media", "where is this", "identify the location", "coordinates",
        "coordinate", "photo of the place", "certificate transparency",
        "find the person", "subdomain", "profile",
    ),
    "active-directory": (
        "active directory", "adcs", "dcsync", "kerberos", "bloodhound",
        "domain controller", "certipy", "rubeus",
    ),
    "misc": (
        "esolang", "brainfuck", "pyjail", "bash jail", "jail", "blockchain",
        "smart contract", "puzzle", "programming", "qr", "barcode", "automation",
    ),
}
WRITEUP_CATEGORY_THRESHOLD = 10
WRITEUP_CATEGORY_MARGIN = 1.5
WRITEUP_KEYWORD_OVERRIDE = 14


def score_writeup_text(text: str) -> tuple[dict[str, int], list[str]]:
    """Score text with only the high-signal write-up keywords."""
    lowered = (text or "").lower()
    scores = {category: 0 for category in WRITEUP_CATEGORY_KEYWORDS}
    signals: list[str] = []
    for category, keywords in WRITEUP_CATEGORY_KEYWORDS.items():
        weights = CATEGORY_KEYWORDS.get(category, {})
        for keyword in keywords:
            weight = weights.get(keyword)
            if weight is None:
                continue
            if re.search(r"(?<![a-z0-9])" + re.escape(keyword) + r"(?![a-z0-9])", lowered):
                scores[category] += weight
                signals.append(f"{category}:{keyword}")
    return scores, signals


_WRITEUP_MODEL_FILE = Path(__file__).with_name("writeup_category_model.json")


@lru_cache(maxsize=1)
def _writeup_model() -> dict | None:
    """Load the compact TF-IDF + logistic-regression write-up model once."""
    try:
        data = json.loads(_WRITEUP_MODEL_FILE.read_text(encoding="utf-8"))
        classes = [str(item) for item in data["classes"]]
        intercept = [float(value) for value in data["intercept"]]
        tokens = {
            str(token): [float(value) for value in weights]
            for token, weights in data["tokens"].items()
        }
        if len(classes) != len(intercept) or not tokens:
            return None
        return {
            "classes": classes,
            "intercept": intercept,
            "tokens": tokens,
            "stopwords": frozenset(str(word) for word in data.get("stopwords", [])),
            "pattern": str(data.get("token_pattern") or r"(?u)\b[a-z][a-z0-9_]{2,}\b"),
        }
    except (OSError, ValueError, KeyError, TypeError):
        return None


def model_available() -> bool:
    return _writeup_model() is not None


def _score_model_text(text: str) -> dict | None:
    model = _writeup_model()
    if not model:
        return None
    tokens = model["tokens"]
    counts = Counter(
        token
        for token in re.findall(model["pattern"], (text or "").lower())
        if token not in model["stopwords"] and token in tokens
    )
    if not counts:
        return None
    weighted: list[tuple[float, list[float]]] = []
    norm_sq = 0.0
    for token, count in counts.items():
        entry = tokens[token]
        value = (1.0 + math.log(count)) * entry[0]
        norm_sq += value * value
        weighted.append((value, entry[1:]))
    norm = math.sqrt(norm_sq) or 1.0
    scores = []
    for index, base in enumerate(model["intercept"]):
        total = base
        for value, weights in weighted:
            total += (value / norm) * weights[index]
        scores.append(total)
    ranked = sorted(enumerate(scores), key=lambda item: item[1], reverse=True)
    top_index, top_score = ranked[0]
    second_score = ranked[1][1] if len(ranked) > 1 else top_score
    # Softmax probability of the top class for a comparable confidence.
    probabilities = [math.exp(min(50.0, score - top_score)) for score in scores]
    denominator = sum(probabilities) or 1.0
    confidence = probabilities[top_index] / denominator
    return {
        "primary": model["classes"][top_index],
        "confidence": round(confidence, 3),
        "margin": round(top_score - second_score, 3),
        "scores": {model["classes"][i]: round(scores[i], 3) for i in range(len(scores))},
    }


def classify_writeup_text(text: str) -> dict:
    """Suggest a category for a write-up body.

    Combines high-signal keywords with the compact local logistic-regression
    model. Strong keyword evidence (>=30, or a category the model was never
    trained on such as active-directory) wins; otherwise the model decides,
    and weak text stays ``misc``.
    """
    scores, signals = score_writeup_text(text)
    ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    kw_top, kw_score = ranked[0]
    kw_second = ranked[1][1] if len(ranked) > 1 else 0
    keyword_primary = "misc"
    if (
        kw_top != "misc"
        and kw_score >= WRITEUP_CATEGORY_THRESHOLD
        and kw_score >= kw_second * WRITEUP_CATEGORY_MARGIN
    ):
        keyword_primary = kw_top
    keyword_confidence = 0.3
    if keyword_primary != "misc":
        total = sum(scores.values()) or 1
        keyword_confidence = round(min(0.95, 0.4 + (kw_score / total) * 0.5), 3)

    model = _score_model_text(text)
    if model is None:
        if keyword_primary == "misc":
            return {
                "primary": "misc", "score": kw_score,
                "runner_up": ranked[1][0] if len(ranked) > 1 else "",
                "runner_up_score": kw_second, "confidence": keyword_confidence,
                "signals": signals[:60], "scores": scores, "model": "keywords",
            }
        return {
            "primary": keyword_primary, "score": kw_score,
            "runner_up": ranked[1][0] if len(ranked) > 1 else "",
            "runner_up_score": kw_second, "confidence": keyword_confidence,
            "signals": signals[:60], "scores": scores, "model": "keywords",
        }

    model_primary = model["primary"]
    # Strong keyword evidence (score >= 14) wins; otherwise the model decides.
    # Categories the model never saw (active-directory) also use keywords.
    override = (
        keyword_primary != "misc"
        and (kw_score >= WRITEUP_KEYWORD_OVERRIDE or keyword_primary not in model["scores"])
    )
    primary = keyword_primary if override else model_primary
    if override:
        confidence = keyword_confidence
        source = "keywords+model" if model_primary == primary else "keywords"
    elif primary == "misc":
        confidence = 0.3 if keyword_primary == "misc" else 0.4
        source = "model"
    else:
        confidence = model["confidence"]
        source = "model"
    combined_signals = list(signals[:40]) + [f"model:{model_primary}:{model['confidence']}"]
    return {
        "primary": primary,
        "score": kw_score,
        "runner_up": ranked[1][0] if len(ranked) > 1 else "",
        "runner_up_score": kw_second,
        "confidence": confidence,
        "signals": combined_signals,
        "scores": scores,
        "model": source,
        "model_primary": model_primary,
        "model_confidence": model["confidence"],
        "model_scores": model["scores"],
    }


def _score_text(text: str) -> tuple[dict[str, int], list[str]]:
    lowered = text.lower()
    scores = {category: 0 for category in CATEGORY_KEYWORDS}
    signals: list[str] = []
    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword, weight in keywords.items():
            # Accept a simple plural form unless the plural is itself a
            # separate keyword (e.g. http/https), avoiding double counting.
            forms = [keyword]
            if not keyword.endswith("s") and f"{keyword}s" not in keywords:
                forms.append(f"{keyword}s")
            pattern = (
                r"(?<![a-z0-9])(?:"
                + "|".join(re.escape(form) for form in forms)
                + r")(?![a-z0-9])"
            )
            if re.search(pattern, lowered):
                scores[category] += weight
                signals.append(f"{category}:{keyword}")
    return scores, signals


def classify(
    *,
    description: str,
    hints: Iterable[str] = (),
    attachments: Iterable[dict] = (),
    requested: str = "auto",
) -> dict:
    text = description + "\n" + "\n".join(hints)
    scores, signals = _score_text(text)
    attachment_list = list(attachments)
    for attachment in attachment_list:
        name = str(attachment.get("name") or attachment.get("stored_path") or "")
        suffix = Path(name).suffix.lower()
        name_low = Path(name).stem.lower()
        for category in EXTENSION_HINTS.get(suffix, []):
            scores[category] += 4
            signals.append(f"file:{suffix}->{category}")
        if any(word in name_low for word in ("pwn", "ret2", "heap", "shellcode", "exploit", "rop")):
            scores["pwn"] += 4
            signals.append(f"filename:{name}->pwn")
        kind = str(attachment.get("kind", "")).lower()
        if "pcap" in kind:
            scores["forensics"] += 5
        if "image" in kind:
            scores["stego"] += 3
        if "elf" in kind or "executable" in kind:
            scores["reverse"] += 3
            scores["pwn"] += 2
        if "zip" in kind or "archive" in kind:
            scores["misc"] += 2
        if int(attachment.get("size") or 0) > 100 * 1024 * 1024:
            scores["forensics"] += 2

    requested = (requested or "auto").strip().lower()
    if requested in CATEGORY_KEYWORDS:
        scores[requested] += 12
        signals.append(f"requested:{requested}")

    ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    top_category, top_score = ranked[0]
    if top_score == 0:
        top_category = "misc"
        top_score = 1
        signals.append("no-strong-signals")
    total = sum(score for _, score in ranked) or 1
    secondary = [name for name, score in ranked[1:4] if score >= max(4, top_score * 0.33)]
    confidence = min(0.97, 0.35 + (top_score / max(total, 1)) * 0.55)
    if requested in CATEGORY_KEYWORDS:
        confidence = max(confidence, 0.9)

    lowered = text.lower()
    complexity = "easy"
    complexity_score = 15
    if any(word in lowered for word in COMPLEXITY_HINTS["medium"]):
        complexity, complexity_score = "medium", 45
    if any(word in lowered for word in COMPLEXITY_HINTS["hard"]):
        complexity, complexity_score = "hard", 70
    if any(word in lowered for word in COMPLEXITY_HINTS["expert"]):
        complexity, complexity_score = "expert", 90
    if len(attachment_list) >= 4:
        complexity_score = min(100, complexity_score + 10)
    if any(int(item.get("size") or 0) > 64 * 1024 * 1024 for item in attachment_list):
        complexity_score = min(100, complexity_score + 15)

    rationale = (
        f"Top category {top_category} scored {top_score}; "
        f"secondary={secondary or 'none'}; signals={len(signals)}."
    )
    return {
        "primary": top_category,
        "secondary": secondary,
        "confidence": round(confidence, 3),
        "complexity": complexity,
        "complexity_score": complexity_score,
        "signals": signals[:80],
        "rationale": rationale,
        "scores": scores,
    }


def ensure_category(value: str) -> Category:
    normalized = (value or "").strip().lower()
    aliases = {
        "cryptography": "crypto", "crypt": "crypto", "forensic": "forensics",
        "steganography": "stego", "re": "reverse", "rev": "reverse",
        "binary": "pwn", "binexp": "pwn", "exploitation": "pwn",
        "miscellaneous": "misc", "web exploitation": "web",
        "active directory": "active-directory", "ad": "active-directory",
        "adcs": "active-directory", "windows ad": "active-directory",
    }
    normalized = aliases.get(normalized, normalized)
    if normalized not in CATEGORY_KEYWORDS:
        raise ValueError(f"unknown category: {value}")
    return normalized  # type: ignore[return-value]
