"""Flag detection, recursive decoding, evidence extraction, and verification.

A regex hit is a candidate. It only becomes ``verified`` after an official
platform accepts it. ``strong_candidate`` means the value was recovered from
challenge bytes or derived artifacts and matches the declared format.

Upgrades (v0.5):
- configurable extra flag patterns in addition to the challenge regex;
- Unicode/zero-width obfuscation normalization;
- ``\\x``/``\\u``/octal escape, HTML-entity, ROT47, and reversed-string decoders;
- explicit ``transform_history``/provenance on every candidate;
- streaming scan for very large files and bounded archive recursion;
- fragmented/multi-file flag reconstruction (:func:`reconstruct_fragments`).
"""

from __future__ import annotations

import base64
import binascii
import codecs
import gzip
import hashlib
import html
import io
import itertools
import json
import re
import tarfile
import unicodedata
import urllib.parse
import zipfile
import zlib
from pathlib import Path
from typing import Any, Iterable

KNOWN_PREFIXES = {
    "flag", "ctf", "htb", "picoctf", "thm", "ductf", "uiuctf", "corctf",
    "crewctf", "ictf", "nite", "grey", "wctf", "asis", "zer0pts", "idek",
    "buckeye", "irisctf", "maple", "pingctf", "n00bz", "snyk", "kctf", "csc",
    "hacktoday", "securinets", "tfcctf", "sekai", "amateursctf", "lactf",
    "umdctf", "byuctf", "csaw", "pctf", "plaidctf", "defcon", "googlectf",
    "justctf", "m0lecon", "midnight", "sunshine", "b01lers", "broncoctf",
    "swampctf", "knightctf", "vishwactf", "cybersphere", "hackthebox", "tryhackme",
}

FALSE_PREFIXES = {
    "if", "for", "while", "def", "class", "func", "function", "return", "import",
    "from", "struct", "enum", "union", "namespace", "using", "select", "http",
    "https", "json", "html", "body", "script", "style", "div", "span", "table",
    "error", "warning", "debug", "print", "printf", "format", "string", "bytes",
    "list", "dict", "set", "tuple", "true", "false", "null", "none", "void",
    "int", "char", "float", "double", "long", "short", "unsigned", "signed",
}

GENERIC_RE = re.compile(r"(?<![A-Za-z0-9_])([A-Za-z][A-Za-z0-9_]{1,30})\{([^{}\r\n]{4,512})\}")
BASE64_TOKEN_RE = re.compile(r"(?<![A-Za-z0-9+/])[A-Za-z0-9+/]{12,4096}={0,2}(?![A-Za-z0-9+/])")
HEX_TOKEN_RE = re.compile(r"(?<![0-9A-Fa-f])[0-9A-Fa-f]{16,8192}(?![0-9A-Fa-f])")
URL_TOKEN_RE = re.compile(r"%[0-9A-Fa-f]{2}(?:%[0-9A-Fa-f]{2}|[A-Za-z0-9_.~-]){4,}")
URL_RE = re.compile(r"https?://[^\s'\"<>]{4,500}")
IP_RE = re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])")
DOMAIN_RE = re.compile(r"\b(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,24}\b")
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,24}\b")
HASH_RE = re.compile(r"(?<![0-9A-Fa-f])[0-9A-Fa-f]{32,128}(?![0-9A-Fa-f])")
JWT_RE = re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b")
PRINTABLE_RE = re.compile(rb"[\x20-\x7e]{4,}")
UTF16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}")
ESCAPE_RE = re.compile(r"\\x([0-9A-Fa-f]{2})|\\u([0-9A-Fa-f]{4})|\\U([0-9A-Fa-f]{8})|\\([0-7]{1,3})")
HTML_ENTITY_RE = re.compile(r"&#x?[0-9A-Fa-f]+;|&(?:amp|lt|gt|quot|apos|nbsp);")
ZERO_WIDTH_RE = re.compile(r"[\u200b\u200c\u200d\u2060\ufeff\u00ad]")
PART_LABEL_RE = re.compile(
    r"(?i)^\s*(?:part|piece|chunk|frag(?:ment)?|segment|share|slice)\s*[-_#:]?\s*\d*\s*[:=.\-]?\s*"
)
_HEAD_FRAGMENT_RE = re.compile(
    r"(?<![A-Za-z0-9_])([A-Za-z][A-Za-z0-9_]{1,30})\{([^{}\s\r\n]{1,500})"
)
_TAIL_FRAGMENT_RE = re.compile(r"([A-Za-z0-9_!@#$%^&*()\-+=:;,.?/\\\[\]<>|~]{1,500})\}")

MAX_CANDIDATE = 512
MAX_DECODE_DEPTH = 2
MAX_DECODE_NODES = 80
MAX_EXTRA_PATTERNS = 16
STREAM_THRESHOLD_BYTES = 48 * 1024 * 1024
STREAM_CHUNK_BYTES = 32 * 1024 * 1024
STREAM_OVERLAP_BYTES = 1024 * 1024


class FlagError(ValueError):
    pass


def compile_flag_regex(flag_regex: str = "") -> re.Pattern:
    """Compile a user-supplied regex, rejecting invalid or absurd patterns."""
    text = (flag_regex or "").strip()
    if not text:
        return GENERIC_RE
    if len(text) > 1000:
        raise FlagError("flag_regex is too long")
    try:
        return re.compile(text)
    except re.error as exc:
        raise FlagError(f"invalid flag_regex: {exc}") from exc


def flag_prefix_from_regex(flag_regex: str = "") -> str:
    """Best-effort extraction of a literal ``PREFIX`` before ``\\{`` in a regex."""
    text = str(flag_regex or "").strip()
    if not text:
        return ""
    match = re.search(r"([A-Za-z][A-Za-z0-9_]{1,30})\\\{", text)
    return match.group(1) if match else ""


def compile_flag_regexes(
    flag_regex: str = "", extra_patterns: Iterable[str] | None = None
) -> list[re.Pattern]:
    """Return the challenge pattern plus any configured extra flag patterns.

    When no concrete pattern is supplied the generic built-in pattern is
    returned. Extra patterns are validated with the same limits as the
    challenge regex; an invalid extra pattern is rejected rather than silently
    ignored.
    """
    texts: list[str] = []
    primary = (flag_regex or "").strip()
    if primary:
        texts.append(primary)
    for raw in extra_patterns or []:
        value = str(raw or "").strip()
        if value and value not in texts:
            texts.append(value)
    if len(texts) > MAX_EXTRA_PATTERNS + 1:
        raise FlagError(f"too many flag patterns (max {MAX_EXTRA_PATTERNS + 1})")
    if not texts:
        return [GENERIC_RE]
    patterns: list[re.Pattern] = []
    for text in texts:
        if len(text) > 1000:
            raise FlagError("flag pattern is too long")
        try:
            patterns.append(re.compile(text))
        except re.error as exc:
            raise FlagError(f"invalid flag pattern: {exc}") from exc
    return patterns


def _printable_content(content: str) -> bool:
    return bool(content) and all(32 <= ord(char) <= 126 for char in content)


def _prefix_ok(prefix: str, content: str = "") -> bool:
    lowered = prefix.lower()
    if not _printable_content(content):
        return False
    if lowered in FALSE_PREFIXES:
        return False
    if lowered in KNOWN_PREFIXES or any(term in lowered for term in ("flag", "ctf", "htb", "pico")):
        return True
    # Unknown competition prefixes are accepted only for flag-looking payloads.
    return len(content) >= 8 and bool(re.search(r"[_0-9]", content))


def _candidate_confidence(prefix: str, content: str, source: str) -> float:
    score = 0.45
    if prefix.lower() in KNOWN_PREFIXES or any(
        name in prefix.lower() for name in ("flag", "ctf", "htb", "pico")
    ):
        score += 0.2
    if len(content) >= 8:
        score += 0.05
    if any(char.isupper() for char in content) and any(char.isdigit() for char in content):
        score += 0.05
    if source.startswith(("attachment:", "derived:", "technique:", "artifact:")):
        score += 0.15
    if source == "description":
        score -= 0.2
    return max(0.05, min(0.98, score))


def _normalize(value: str) -> str:
    return unicodedata.normalize("NFKC", value).strip()


def strip_obfuscation(text: str) -> str:
    """Remove zero-width characters and fold compatibility forms.

    Flags embedded with zero-width separators or full-width characters are
    normalized before matching. Returns the input unchanged when there is
    nothing to normalize.
    """
    if not text:
        return text
    cleaned = ZERO_WIDTH_RE.sub("", text)
    if not cleaned.isascii():
        cleaned = unicodedata.normalize("NFKC", cleaned)
    return cleaned


def _iter_matches(
    text: str,
    pattern: re.Pattern,
    *,
    custom: bool,
    source: str,
    origin: str,
) -> Iterable[tuple[str, float, int]]:
    for match in pattern.finditer(text):
        value = _normalize(match.group(0))
        if not value or len(value) > MAX_CANDIDATE:
            continue
        if custom:
            yield value, 0.8, match.start()
            continue
        groups = match.groups()
        if len(groups) >= 2:
            prefix, content = groups[0], groups[1]
            if not _prefix_ok(prefix, content):
                continue
            if not content.strip() or len(content) < 4:
                continue
            confidence = _candidate_confidence(prefix, content, source)
        else:
            confidence = 0.55
        yield value, confidence, match.start()


def find_flags(
    text: str,
    flag_regex: str = "",
    source: str = "text",
    *,
    extra_patterns: Iterable[str] | None = None,
) -> list[dict]:
    """Find flag-shaped strings in text, including generic competition prefixes."""
    if not text:
        return []
    patterns = compile_flag_regexes(flag_regex, extra_patterns)
    found: dict[str, dict] = {}

    def add(value: str, confidence: float, offset: int, pattern_index: int, history: list[str]) -> None:
        existing = found.get(value)
        if existing is None:
            found[value] = {
                "value": value,
                "source": source,
                "confidence": round(confidence, 3),
                "offset": offset,
                "method": "regex",
                "transform_history": history,
                "pattern_index": pattern_index,
            }
            return
        existing["confidence"] = max(existing["confidence"], confidence)
        for step in history:
            if step not in existing["transform_history"]:
                existing["transform_history"].append(step)

    for index, pattern in enumerate(patterns):
        custom = pattern is not GENERIC_RE
        for value, confidence, offset in _iter_matches(
            text, pattern, custom=custom, source=source, origin="raw"
        ):
            add(
                value,
                confidence,
                offset,
                index,
                ["regex" if custom else "generic_regex"],
            )

    # Obfuscated text pass (zero-width separators, full-width / compatibility chars).
    cleaned = strip_obfuscation(text)
    if cleaned != text and len(cleaned) <= 4_000_000:
        for index, pattern in enumerate(patterns):
            custom = pattern is not GENERIC_RE
            for value, confidence, offset in _iter_matches(
                cleaned, pattern, custom=custom, source=source, origin="normalized"
            ):
                add(
                    value,
                    max(0.05, confidence - 0.02),
                    offset,
                    index,
                    ["normalize_obfuscation", "regex" if custom else "generic_regex"],
                )
    return list(found.values())


def _try_b64(token: str) -> str | None:
    compact = token.strip()
    padded = compact + "=" * ((4 - len(compact) % 4) % 4)
    try:
        data = base64.b64decode(padded, validate=True)
    except (binascii.Error, ValueError):
        return None
    return _best_text(data)


def _try_b32(token: str) -> str | None:
    padded = token.strip().upper() + "=" * ((8 - len(token.strip()) % 8) % 8)
    try:
        data = base64.b32decode(padded)
    except (binascii.Error, ValueError):
        return None
    return _best_text(data)


def _try_hex(token: str) -> str | None:
    compact = re.sub(r"\s+", "", token)
    if len(compact) % 2:
        return None
    try:
        return _best_text(bytes.fromhex(compact))
    except ValueError:
        return None


def _try_escapes(text: str) -> str | None:
    if not ESCAPE_RE.search(text):
        return None

    def replace(match: re.Match) -> str:
        try:
            if match.group(1):
                return chr(int(match.group(1), 16))
            if match.group(2):
                return chr(int(match.group(2), 16))
            if match.group(3):
                return chr(int(match.group(3), 16))
            if match.group(4):
                return chr(int(match.group(4), 8))
        except (ValueError, OverflowError):
            return match.group(0)
        return match.group(0)

    decoded = ESCAPE_RE.sub(replace, text)
    return decoded if decoded != text else None


def _try_rot47(text: str) -> str | None:
    if not text or len(text) > 4096:
        return None
    out = []
    for char in text:
        code = ord(char)
        if 33 <= code <= 126:
            out.append(chr(33 + ((code - 33 + 47) % 94)))
        else:
            out.append(char)
    rotated = "".join(out)
    return rotated if rotated != text else None


def _try_reverse(text: str) -> str | None:
    if not text or len(text) > 4096 or "{" not in text and "}" not in text:
        return None
    reversed_text = text[::-1]
    return reversed_text if reversed_text != text else None


def _best_text(data: bytes) -> str | None:
    if not data:
        return None
    for encoding in ("utf-8", "latin-1"):
        try:
            text = data.decode(encoding)
        except UnicodeDecodeError:
            continue
        if text and sum(char.isprintable() or char in "\r\n\t" for char in text) / len(text) > 0.8:
            return text
    return None


def decode_text(
    text: str,
    *,
    depth: int = MAX_DECODE_DEPTH,
    flag_regex: str = "",
    extra_patterns: Iterable[str] | None = None,
) -> list[dict]:
    """Apply common reversible decodings and return useful outputs with a chain."""
    outputs: list[dict] = []
    queue: list[tuple[str, str, int]] = [(text, "input", 0)]
    seen = {text}
    while queue and len(outputs) < MAX_DECODE_NODES:
        current, chain, level = queue.pop(0)
        candidates: list[tuple[str, str | None]] = []
        compact = "".join(current.split())
        if 12 <= len(compact) <= 65536 and BASE64_TOKEN_RE.fullmatch(compact):
            candidates.append(("base64", _try_b64(compact)))
        if 16 <= len(compact) <= 65536 and re.fullmatch(r"[A-Z2-7=]+", compact.upper()):
            candidates.append(("base32", _try_b32(compact)))
        if 16 <= len(compact) <= 65536 and HEX_TOKEN_RE.fullmatch(compact):
            candidates.append(("hex", _try_hex(compact)))
        if URL_TOKEN_RE.search(current):
            candidates.append(("url", urllib.parse.unquote(current)))
        if ESCAPE_RE.search(current):
            candidates.append(("escapes", _try_escapes(current)))
        if HTML_ENTITY_RE.search(current):
            candidates.append(("html", html.unescape(current)))
        if len(current) <= 4096:
            rotated = codecs.decode(current, "rot_13")
            if rotated != current:
                candidates.append(("rot13", rotated))
            candidates.append(("rot47", _try_rot47(current)))
            candidates.append(("reverse", _try_reverse(current)))
        if re.fullmatch(r"[01\s]{8,}", current):
            bits = re.sub(r"\s+", "", current)
            if len(bits) % 8 == 0:
                try:
                    candidates.append(
                        ("binary", _best_text(bytes(int(bits[i : i + 8], 2) for i in range(0, len(bits), 8))))
                    )
                except ValueError:
                    pass
        if 8 <= len(compact) <= 65536 and re.fullmatch(r"[1-9A-HJ-NP-Za-km-z]+", compact):
            candidates.append(("base58", _decode_base58(compact)))

        for method, decoded in candidates:
            if not decoded or decoded in seen:
                continue
            seen.add(decoded)
            chain_parts = [part for part in chain.split("->") if part and part != "input"]
            history = [*chain_parts, method]
            item = {
                "chain": f"{chain}->{method}",
                "value": decoded[:20000],
                "transform_history": history,
                "flags": find_flags(
                    decoded,
                    flag_regex,
                    source=f"decoded:{method}",
                    extra_patterns=extra_patterns,
                ),
            }
            for flag in item["flags"]:
                flag["transform_history"] = [*history, *flag.get("transform_history", [])]
            outputs.append(item)
            if level + 1 < depth and len(decoded) < 100_000:
                queue.append((decoded, item["chain"], level + 1))
    return outputs


def _decode_base58(value: str) -> str | None:
    alphabet = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    number = 0
    for char in value:
        index = alphabet.find(char)
        if index < 0:
            return None
        number = number * 58 + index
    raw = number.to_bytes((number.bit_length() + 7) // 8, "big")
    return _best_text(raw)


def scan_bytes(
    data: bytes,
    *,
    flag_regex: str = "",
    source: str = "attachment",
    decode: bool = True,
    max_bytes: int = 256 * 1024 * 1024,
    extra_patterns: Iterable[str] | None = None,
) -> list[dict]:
    """Scan raw bytes, UTF-16 strings, and encoded blobs for flag candidates."""
    if len(data) > max_bytes:
        data = data[:max_bytes]
    found: dict[str, dict] = {}

    def add(items: Iterable[dict], *, extra_history: list[str] | None = None) -> None:
        for item in items:
            value = item["value"]
            if extra_history:
                history = item.setdefault("transform_history", [])
                item["transform_history"] = [
                    *extra_history,
                    *[step for step in history if step not in extra_history],
                ]
            if value not in found or item["confidence"] > found[value]["confidence"]:
                found[value] = item

    raw_items = find_flags(
        data.decode("latin-1", errors="ignore"),
        flag_regex,
        source,
        extra_patterns=extra_patterns,
    )
    for item in raw_items:
        item.setdefault("transform_history", []).insert(0, "raw_bytes")
    add(raw_items)
    if not data.isascii():
        try:
            utf8_text = data.decode("utf-8")
        except UnicodeDecodeError:
            utf8_text = ""
        if utf8_text:
            utf8_items = find_flags(
                utf8_text, flag_regex, source, extra_patterns=extra_patterns
            )
            for item in utf8_items:
                item.setdefault("transform_history", []).insert(0, "utf8_text")
            add(utf8_items)
    try:
        utf16_items = find_flags(
            data.decode("utf-16le", errors="ignore"),
            flag_regex,
            source + ":utf16",
            extra_patterns=extra_patterns,
        )
        for item in utf16_items:
            item.setdefault("transform_history", []).insert(0, "utf16le")
        add(utf16_items)
    except (UnicodeDecodeError, ValueError):
        pass

    if decode:
        text = data.decode("latin-1", errors="ignore")
        tokens = BASE64_TOKEN_RE.findall(text)[:300] + HEX_TOKEN_RE.findall(text)[:100]
        for token in tokens:
            decoded = _try_b64(token)
            method = "base64"
            if not decoded:
                decoded = _try_hex(token)
                method = "hex"
            if not decoded or len(decoded) > 100_000:
                continue
            items = find_flags(
                decoded, flag_regex, f"{source}:decoded",
                extra_patterns=extra_patterns,
            )
            for item in items:
                item["transform_history"] = [method, *item.get("transform_history", [])]
            add(items)
        for output in decode_text(
            text[:40_000],
            depth=1,
            flag_regex=flag_regex,
            extra_patterns=extra_patterns,
        )[:20]:
            items = find_flags(
                output["value"],
                flag_regex,
                f"{source}:{output['chain']}",
                extra_patterns=extra_patterns,
            )
            for item in items:
                item["transform_history"] = [
                    *output.get("transform_history", []),
                    *item.get("transform_history", []),
                ]
            add(items)
            for flag in output.get("flags", []):
                flag["source"] = f"{source}:{output['chain']}"
                add([flag])

    return sorted(found.values(), key=lambda item: -item["confidence"])


def scan_text(
    text: str,
    *,
    flag_regex: str = "",
    source: str = "text",
    extra_patterns: Iterable[str] | None = None,
) -> list[dict]:
    found = {
        item["value"]: item
        for item in find_flags(
            text, flag_regex, source, extra_patterns=extra_patterns
        )
    }
    for output in decode_text(
        text, flag_regex=flag_regex, extra_patterns=extra_patterns
    )[:20]:
        history = output.get("transform_history", [])
        for item in output.get("flags", []):
            item["source"] = f"{source}:{output['chain']}"
            if not item.get("transform_history"):
                item["transform_history"] = list(history)
            found.setdefault(item["value"], item)
        for item in find_flags(
            output["value"],
            flag_regex,
            f"{source}:{output['chain']}",
            extra_patterns=extra_patterns,
        ):
            item["transform_history"] = [
                *history,
                *item.get("transform_history", []),
            ]
            found.setdefault(item["value"], item)
    return list(found.values())


# ---------------------------------------------------------------- fragments
def extract_fragments(parts: Iterable[dict], *, max_part_chars: int = 200_000) -> dict:
    """Collect partial flag fragments and part-like tokens from text parts.

    ``parts`` is an iterable of ``{"source": str, "text": str}`` records. The
    result separates:
    - ``heads``: ``PREFIX{content`` fragments with no closing brace;
    - ``tails``: ``content}`` fragments with no opening brace;
    - ``tokens``: short standalone tokens/part lines (labels like ``part1:``
      are stripped).
    """
    heads: list[dict] = []
    tails: list[dict] = []
    tokens: list[dict] = []
    seen_parts: set[str] = set()
    for part in parts:
        if not isinstance(part, dict):
            continue
        source = str(part.get("source") or "part")
        text = str(part.get("text") or "")[:max_part_chars]
        key = f"{source}:{hashlib.sha256(text.encode('utf-8', 'replace')).hexdigest()[:12]}"
        if not text or key in seen_parts:
            continue
        seen_parts.add(key)
        # Binary/archive text decoded as latin-1 is mostly control bytes; it
        # produces accidental brace fragments and would starve the real ones.
        sample = text[:20000]
        control = sum(
            1 for char in sample
            if (ord(char) < 32 and char not in "\r\n\t") or 127 <= ord(char) <= 159
        )
        if sample and control / len(sample) > 0.15:
            continue
        for match in _HEAD_FRAGMENT_RE.finditer(text):
            end = match.end()
            if end < len(text) and text[end] == "}":
                continue
            prefix, raw_content = match.group(1), match.group(2)
            if prefix.lower() in FALSE_PREFIXES:
                continue
            # Comment/HTML/JS delimiters frequently follow partial flags in
            # source files (``FLAG{part-->``); do not fold them into the
            # fragment content.
            content = re.split(r"-->|</|[<>\"']", raw_content, 1)[0].rstrip("-")
            if not content:
                continue
            heads.append({
                "kind": "head",
                "prefix": prefix,
                "content": content,
                "source": source,
                "text": f"{prefix}{{{content}",
                "offset": match.start(),
            })
        for match in _TAIL_FRAGMENT_RE.finditer(text):
            content = match.group(1)
            start = match.start()
            if not content or "{" in content:
                continue
            if start > 0 and text[start - 1] == "{":
                continue
            if len(content) < 3 or not re.search(r"[A-Za-z]", content):
                continue
            # Require a plausible fragment boundary; suffix slices of JSON/CSS
            # attributes such as ``"spa":2}`` are not split flag tails.
            if start > 0 and text[start - 1] not in " \t\r\n\"'`([{=:,;":
                continue
            tails.append({
                "kind": "tail",
                "content": content,
                "source": source,
                "text": f"{content}}}",
                "offset": start,
            })
        for line in text.splitlines():
            stripped = line.strip().strip("`'\"")
            token = PART_LABEL_RE.sub("", stripped).strip().strip("`'\"")
            if not token or len(token) > 500 or any(char.isspace() for char in token):
                continue
            if token not in {"{", "}"}:
                tokens.append({
                    "kind": "token",
                    "token": token,
                    "source": source,
                    "text": line[:500],
                })
    return {"heads": heads, "tails": tails, "tokens": tokens}


def _matches_any_pattern(value: str, patterns: list[re.Pattern]) -> bool:
    return any(pattern.fullmatch(value) for pattern in patterns)


def _natural_source_key(source: str) -> tuple:
    parts = re.split(r"(\d+)", source)
    return tuple(int(item) if item.isdigit() else item.lower() for item in parts)


def _is_part_source(source: str) -> bool:
    """True when a source name looks like an explicitly numbered split part."""
    name = Path(str(source or "")).name.lower()
    return bool(re.search(r"(?:^|[^a-z])(?:part|piece|chunk|frag|fragment|segment|share|slice)[-_ ]?\d+", name))


def reconstruct_fragments(
    parts: Iterable[dict],
    *,
    flag_regex: str = "",
    extra_patterns: Iterable[str] | None = None,
    max_candidates: int = 50,
    max_parts: int = 24,
) -> list[dict]:
    """Reassemble flags split across files/text fragments.

    Deterministic and bounded: uses parsed ``PREFIX{content`` heads,
    ``content}`` tails, and part tokens; tries original, natural-sorted,
    reversed, and (for small sets) permuted part orders. Every returned value
    fully matches the challenge/extra flag pattern.
    """
    patterns = compile_flag_regexes(flag_regex, extra_patterns)
    part_list = [item for item in parts if isinstance(item, dict) and str(item.get("text") or "")][:max_parts]
    if not part_list:
        return []
    parsed = extract_fragments(part_list)
    heads = parsed["heads"][:24]
    tails = parsed["tails"][:24]
    tokens_by_source: dict[str, list[dict]] = {}
    for token in parsed["tokens"]:
        tokens_by_source.setdefault(token["source"], []).append(token)
    sources = list(dict.fromkeys(str(item.get("source") or "part") for item in part_list))
    token_sources = [source for source in sources if tokens_by_source.get(source)]

    found: dict[str, dict] = {}
    attempts = 0
    max_attempts = 800

    def try_candidate(value: str, history: list[str], sources_used: list[str]) -> None:
        nonlocal attempts
        if attempts >= max_attempts:
            return
        attempts += 1
        value = _normalize(value)
        if not value or len(value) > MAX_CANDIDATE:
            return
        if not _matches_any_pattern(value, patterns):
            return
        existing = found.get(value)
        if existing is None:
            found[value] = {
                "value": value,
                "source": "fragments:" + "+".join(sources_used[:8]),
                "confidence": 0.72,
                "offset": 0,
                "method": "fragment_reconstruction",
                "transform_history": ["fragment_split", *history, "fragment_join"],
                "parts": sources_used[:16],
            }
        elif existing["confidence"] < 0.72:
            existing["confidence"] = 0.72

    def middle_sequences(head_source: str, tail_source: str) -> list[tuple[str, list[str]]]:
        candidates_sources = [
            source for source in token_sources
            if source not in {head_source, tail_source}
        ][:8]
        if not candidates_sources:
            return [("", [])]
        first_tokens = {source: tokens_by_source[source][0]["token"] for source in candidates_sources}
        orders: list[tuple[str, list[str]]] = []
        seen_orders: set[tuple[str, ...]] = set()

        def push(order: list[str], label: str) -> None:
            key = tuple(order)
            if key in seen_orders:
                return
            seen_orders.add(key)
            orders.append(("".join(first_tokens[source] for source in order), [label, *order]))

        # Numbered part sources are treated as required fragments: a join that
        # silently drops an explicitly named part is lower quality and creates
        # spurious candidates when a shorter suffix also matches the pattern.
        required = [source for source in candidates_sources if _is_part_source(source)]
        optional = [source for source in candidates_sources if source not in required]
        if required:
            natural_required = sorted(required, key=_natural_source_key)
            for variant in (list(required), natural_required):
                push(variant, "parts:required")
            if len(required) <= 3:
                for perm in itertools.permutations(natural_required):
                    push(list(perm), "parts:permuted")
                    if len(orders) >= 8:
                        break
            for size in range(1, min(2, len(optional)) + 1):
                for combo in itertools.combinations(optional, size):
                    for variant in (list(required) + list(combo),
                                    sorted([*required, *combo], key=_natural_source_key)):
                        push(variant, "parts:optional")
            return orders[:32]
        # Prefer smaller subsets first so unrelated token sources (for example
        # archive member strings) do not crowd out the real fragment chain.
        push([], "order:none")
        ordered_sources = list(candidates_sources)
        natural_sources = sorted(candidates_sources, key=_natural_source_key)
        for size in range(1, min(3, len(candidates_sources)) + 1):
            for combo in itertools.combinations(ordered_sources, size):
                push(list(combo), "subset:given")
            for combo in itertools.combinations(natural_sources, size):
                push(list(combo), "subset:natural")
            if len(orders) >= 24:
                break
        if len(candidates_sources) <= 3:
            for perm in itertools.permutations(natural_sources):
                push(list(perm), "order:permuted")
                if len(orders) >= 32:
                    break
        return orders[:32]

    # 1. Head + optional middle parts + tail.
    for head in heads:
        for tail in tails:
            mid_sequences = middle_sequences(head["source"], tail["source"])
            for middle, history in mid_sequences:
                candidate = f"{head['text']}{middle}{tail['text']}"
                try_candidate(
                    candidate,
                    [f"head:{head['source']}", *history, f"tail:{tail['source']}"],
                    [head["source"], *history[1:], tail["source"]],
                )
                if attempts >= max_attempts:
                    break
            if attempts >= max_attempts:
                break
        if attempts >= max_attempts:
            break

    # 2. Tokens only (e.g. parts of a base64/hex blob or split body).
    if token_sources:
        per_source = {source: tokens_by_source[source][0]["token"] for source in token_sources[:12]}
        orders: list[tuple[list[str], str]] = [
            (list(token_sources[:12]), "order:given"),
            (sorted(token_sources[:12], key=_natural_source_key), "order:natural"),
            (list(reversed(sorted(token_sources[:12], key=_natural_source_key))), "order:reversed"),
        ]
        for order_sources, label in orders:
            combined = "".join(per_source[source] for source in order_sources)
            try_candidate(combined, ["tokens", label], order_sources)
            # Also try per-source concatenation when each source holds multiple tokens.
            multi = "".join(
                "".join(item["token"] for item in tokens_by_source[source])
                for source in order_sources
            )
            if multi != combined:
                try_candidate(multi, ["tokens:multi", label], order_sources)

    return sorted(found.values(), key=lambda item: -item["confidence"])[:max_candidates]


def _archive_members(data: bytes, name: str, depth: int) -> list[tuple[str, bytes]]:
    if depth > 3:
        return []
    members: list[tuple[str, bytes]] = []
    try:
        if zipfile.is_zipfile(io.BytesIO(data)):
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                total = 0
                for info in archive.infolist()[:100]:
                    if info.is_dir() or info.file_size > 64 * 1024 * 1024:
                        continue
                    total += info.file_size
                    if total > 128 * 1024 * 1024:
                        break
                    try:
                        members.append((f"{name}!{info.filename}", archive.read(info)))
                    except (KeyError, RuntimeError, zipfile.BadZipFile):
                        continue
            return members
    except (OSError, ValueError, zipfile.BadZipFile):
        pass
    try:
        if data[:2] == b"\x1f\x8b":
            unpacked = gzip.decompress(data[:64 * 1024 * 1024])
            members.append((f"{name}!gzip", unpacked))
            return members
    except (OSError, EOFError, zlib.error):
        pass
    try:
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:*") as archive:
            total = 0
            for member in archive.getmembers()[:100]:
                if not member.isfile() or member.size > 64 * 1024 * 1024:
                    continue
                total += member.size
                if total > 128 * 1024 * 1024:
                    break
                handle = archive.extractfile(member)
                if handle:
                    members.append((f"{name}!{member.name}", handle.read()))
    except (tarfile.TarError, OSError, ValueError):
        pass
    return members


def scan_archive(
    data: bytes,
    *,
    name: str,
    flag_regex: str = "",
    source: str = "archive",
    extra_patterns: Iterable[str] | None = None,
) -> list[dict]:
    found: dict[str, dict] = {}
    for member_name, member_data in _archive_members(data, name, 0):
        for item in scan_bytes(
            member_data,
            flag_regex=flag_regex,
            source=f"{source}:{member_name}",
            max_bytes=64 * 1024 * 1024,
            extra_patterns=extra_patterns,
        ):
            found.setdefault(item["value"], item)
    return list(found.values())


def _scan_large_file(
    path: Path,
    *,
    flag_regex: str,
    extra_patterns: Iterable[str] | None,
    max_bytes: int,
    chunk_bytes: int,
    overlap_bytes: int,
    label: str,
) -> list[dict]:
    """Stream a very large file in overlapping chunks to bound memory."""
    found: dict[str, dict] = {}
    with path.open("rb") as handle:
        offset = 0
        while offset < max_bytes:
            handle.seek(offset)
            chunk = handle.read(min(chunk_bytes + overlap_bytes, max_bytes - offset))
            if not chunk:
                break
            for item in scan_bytes(
                chunk,
                flag_regex=flag_regex,
                source=label,
                decode=False,
                max_bytes=len(chunk),
                extra_patterns=extra_patterns,
            ):
                item["source"] = label
                if "stream_chunk" not in item.setdefault("transform_history", []):
                    item["transform_history"].insert(0, "stream_chunk")
                if item.get("offset", 0) >= 0:
                    item["offset"] = offset + int(item.get("offset", 0))
                existing = found.get(item["value"])
                if existing is None or item["confidence"] > existing["confidence"]:
                    found[item["value"]] = item
            if len(chunk) <= overlap_bytes:
                break
            offset += chunk_bytes
    return sorted(found.values(), key=lambda item: -item["confidence"])


def scan_file(
    path: Path,
    *,
    flag_regex: str = "",
    source: str = "",
    max_bytes: int = 256 * 1024 * 1024,
    extra_patterns: Iterable[str] | None = None,
    stream_threshold_bytes: int = STREAM_THRESHOLD_BYTES,
    stream_chunk_bytes: int = STREAM_CHUNK_BYTES,
) -> list[dict]:
    label = source or str(path)
    try:
        size = path.stat().st_size
    except OSError:
        return []
    if size > stream_threshold_bytes and max_bytes > stream_chunk_bytes:
        return _scan_large_file(
            path,
            flag_regex=flag_regex,
            extra_patterns=extra_patterns,
            max_bytes=max_bytes,
            chunk_bytes=max(stream_chunk_bytes, 1024),
            overlap_bytes=min(STREAM_OVERLAP_BYTES, max(1024, stream_chunk_bytes // 8)),
            label=label,
        )
    try:
        data = path.read_bytes()[:max_bytes]
    except OSError:
        return []
    found = {
        item["value"]: item
        for item in scan_bytes(
            data,
            flag_regex=flag_regex,
            source=label,
            extra_patterns=extra_patterns,
        )
    }
    for item in scan_archive(
        data, name=path.name, flag_regex=flag_regex, source=label,
        extra_patterns=extra_patterns,
    ):
        found.setdefault(item["value"], item)
    return list(found.values())


def extract_clues(text: str, *, max_items: int = 30) -> dict[str, list[str]]:
    """Extract investigation leads without treating them as findings."""
    def uniq(values: Iterable[str]) -> list[str]:
        return list(dict.fromkeys(values))[:max_items]

    return {
        "urls": uniq(URL_RE.findall(text)),
        "ips": uniq(IP_RE.findall(text)),
        "domains": uniq(d.lower() for d in DOMAIN_RE.findall(text)),
        "emails": uniq(EMAIL_RE.findall(text)),
        "hashes": uniq(HASH_RE.findall(text)),
        "jwts": uniq(JWT_RE.findall(text)),
        "base64": uniq(BASE64_TOKEN_RE.findall(text))[:10],
        "hex": uniq(HEX_TOKEN_RE.findall(text))[:10],
        "passwords": uniq(
            re.findall(r"(?i)(?:password|passwd|pass|secret|token|key)\s*[:=]\s*['\"]?([^\s'\";,]{3,100})", text)
        ),
        "usernames": uniq(
            re.findall(r"(?i)(?:user(?:name)?|login|author)\s*[:=]\s*['\"]?([A-Za-z0-9_.@-]{3,80})", text)
        ),
    }


def strings_from_bytes(data: bytes, *, min_length: int = 5, limit: int = 400) -> list[str]:
    values: list[str] = []
    for match in PRINTABLE_RE.finditer(data):
        try:
            text = match.group().decode("ascii")
        except UnicodeDecodeError:
            continue
        if len(text) >= min_length:
            values.append(text)
        if len(values) >= limit:
            return values
    for match in UTF16_RE.finditer(data):
        if len(values) >= limit:
            break
        try:
            text = match.group().decode("utf-16le")
        except UnicodeDecodeError:
            continue
        if len(text) >= min_length:
            values.append(text)
    return values[:limit]


def snapshot_hash(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def file_entropy(data: bytes) -> float:
    if not data:
        return 0.0
    import math

    counts = [0] * 256
    for byte in data[:4 * 1024 * 1024]:
        counts[byte] += 1
    length = min(len(data), 4 * 1024 * 1024)
    return round(-sum((count / length) * math.log2(count / length) for count in counts if count), 4)


def safe_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, default=str)
