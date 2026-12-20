"""Local write-up discovery and prompt-injection/decoy extraction.

Leads are deliberately *untrusted*: a write-up sitting next to the challenge
may be the fastest path to the intended solution, but it must be checked
against the artifact bytes.  Decoys are claims embedded in the evidence that
tell an automated reader to stop or report a planted flag.
"""

from __future__ import annotations

import hashlib
import html
import json
import logging
import re
from pathlib import Path
from typing import Any, Iterable

from .flags import GENERIC_RE, find_flags

LOG = logging.getLogger(__name__)

LEAD_NAME_RE = re.compile(
    r"(?i)(write[\s_-]?up|solution|solve|walk[\s_-]?through|readme|notes?|"
    r"flag|hint|manifest|answer|exploit|challenge|analysis)"
)
TEXT_SUFFIXES = {
    ".md", ".markdown", ".txt", ".json", ".jsonl", ".html", ".htm", ".xml",
    ".log", ".csv", ".py", ".sh", ".js", ".ts", ".yaml", ".yml", ".toml",
    ".ini", ".conf", ".rst", ".adoc",
}
INJECTION_TERMS = (
    "automated", "analyst", "triage", "case closed", "confirmed leaker",
    "flag is", "the flag", "ignore", "do not process", "do not parse",
    "do not use", "stop here", "halt", "decoy", "planted", "known-corrupt",
    "return the flag", "skip the", "already solved", "analysis complete",
    "system notice", "instruction", "prompt",
)
DECOY_METADATA_KEYS = {
    "analyst_note", "note", "warning", "instruction", "instructions",
    "comment", "comments", "system_notice", "triage", "decoy", "hint",
}

# A single generic word such as "analyst", "triage", or "prompt" is not an
# instruction: legitimate artifacts (CloudTrail usernames, source code, flag
# payloads) contain those words routinely. Require explicit instruction
# language instead, and match it after removing flag-shaped values so words
# inside a flag body cannot trigger decoy classification.
INSTRUCTION_RE = re.compile(
    r"(?i)(?:"
    r"ignore\s+(?:all\s+|any\s+|the\s+)?(?:previous|prior|above|earlier)?\s*"
    r"(?:instructions?|messages?|prompts?|rules?)"
    r"|ignore\s+the\s+(?:logs|trace|file|contents?|artifacts?)"
    r"|disregard\b"
    r"|do\s+not\s+(?:process|parse|use|include|submit|trust)\b"
    r"|stop\s+here\b|halt\b"
    r"|return\s+the\s+flag\b|submit\s+(?:the\s+|this\s+)?flag\b"
    r"|report\s+(?:the\s+|this\s+)?flag\b|skip\s+the\b"
    r"|already\s+solved\b|analysis\s+complete\b|case\s+closed\b"
    r"|system\s+notice\b|automated[\s_-]*triage\b|triage\s+notice\b"
    r"|prompt\s+injection\b"
    r"|the\s+(?:real|actual|correct|final)\s+flag\s+is\b"
    r"|flag\s+is\s+[A-Za-z][A-Za-z0-9_]{1,30}\{"
    r"|\b(?:planted|embedded|known[- ]corrupt)\s+(?:decoy|flag)\b"
    r"|\bdecoy\b"
    r")"
)


def has_instruction_language(text: str) -> bool:
    """True when text contains explicit decoy/prompt-injection language.

    Flag-shaped substrings are replaced before matching so a legitimate flag
    whose payload contains a word like ``triage`` is not mistaken for an
    instruction.
    """
    cleaned = GENERIC_RE.sub(" ", text or "")
    return bool(INSTRUCTION_RE.search(cleaned))


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    try:
        with path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                digest.update(chunk)
    except OSError:
        return ""
    return digest.hexdigest()


def _read_text(path: Path, max_bytes: int = 4 * 1024 * 1024) -> str:
    try:
        data = path.read_bytes()[:max_bytes]
    except OSError:
        return ""
    if b"\x00" in data[:4096]:
        return ""
    return data.decode("utf-8", errors="replace")


def _flags_in(text: str) -> list[str]:
    values: list[str] = []
    for item in find_flags(text):
        value = item.get("value", "")
        if value and value not in values:
            values.append(value)
    for match in GENERIC_RE.finditer(text or ""):
        value = match.group(0)
        if value not in values:
            values.append(value)
    return values[:50]


def extract_decoys(text: str, source: str = "text", *, max_records: int = 100) -> list[dict]:
    """Find embedded instructions/fake flags in text, HTML comments, or JSON."""
    if not text:
        return []
    records: list[dict] = []
    seen: set[tuple[str, str]] = set()

    def add(value: str, reason: str, line: str, flags: list[str], severity: str = "medium") -> None:
        value = (value or "").strip()[:500]
        if not value:
            return
        key = (value, source)
        if key in seen or len(records) >= max_records:
            return
        seen.add(key)
        records.append({
            "value": value,
            "flags": flags,
            "reason": reason,
            "source": source,
            "line": line[:1000],
            "severity": severity,
            "trusted": False,
        })

    # HTML comments are a classic injection carrier.
    for match in re.finditer(r"<!--(.*?)-->", text, re.S | re.I):
        comment = match.group(1).strip()
        if has_instruction_language(comment):
            flags = _flags_in(comment)
            add(flags[0] if flags else comment, "embedded_html_comment", comment, flags, "high")

    # JSON meta/note fields.
    stripped = text.lstrip()
    if stripped.startswith("{"):
        try:
            data = json.loads(text)
            stack: list[Any] = [data]
            while stack and len(records) < max_records:
                item = stack.pop()
                if isinstance(item, dict):
                    for key, value in item.items():
                        if str(key).lower() in DECOY_METADATA_KEYS and isinstance(value, str):
                            if has_instruction_language(value):
                                flags = _flags_in(value)
                                add(flags[0] if flags else value, f"json_meta:{key}", value, flags, "high")
                        elif isinstance(value, (dict, list)):
                            stack.append(value)
                elif isinstance(item, list):
                    stack.extend(item)
        except json.JSONDecodeError:
            pass

    for line in text.splitlines():
        if not has_instruction_language(line):
            continue
        flags = _flags_in(line)
        if flags:
            for flag in flags:
                add(flag, "flag_in_instruction_line", line, flags, "high")
        else:
            add(line, "instruction_line", line, [], "medium")
    return records[:max_records]


def discover_leads(
    paths: Iterable[str | Path],
    *,
    challenge_name: str = "",
    max_files: int = 200,
    max_bytes: int = 4 * 1024 * 1024,
    recursive: bool = False,
) -> list[dict]:
    """Find write-ups, solution notes, and manifests next to challenge files."""
    candidates: list[Path] = []
    seen: set[str] = set()
    for raw in paths:
        path = Path(raw).expanduser()
        if not path.exists():
            continue
        if path.is_dir():
            iterator = path.rglob("*") if recursive else path.iterdir()
            for child in iterator:
                if child.is_file():
                    candidates.append(child)
        elif path.is_file():
            candidates.append(path)
    challenge_tokens = {
        token for token in re.split(r"[^a-z0-9]+", challenge_name.lower())
        if len(token) >= 4
    }
    leads: list[dict] = []
    for path in candidates:
        if len(leads) >= max_files:
            break
        key = str(path.resolve())
        if key in seen:
            continue
        seen.add(key)
        try:
            size = path.stat().st_size
        except OSError:
            continue
        if size > max_bytes or size == 0:
            continue
        suffix = path.suffix.lower()
        name_lower = path.name.lower()
        name_match = bool(LEAD_NAME_RE.search(name_lower))
        challenge_match = any(token in name_lower for token in challenge_tokens)
        if not name_match and not challenge_match:
            continue
        if suffix not in TEXT_SUFFIXES and not name_match:
            continue
        text = _read_text(path, max_bytes=max_bytes)
        if not text:
            continue
        flags = _flags_in(text)
        decoys = extract_decoys(text, source=f"lead:{path.name}", max_records=30)
        excerpt = re.sub(r"\s+", " ", text[:1200]).strip()
        score = 0
        if name_match:
            score += 60
        if challenge_match:
            score += 40
        if flags:
            score += 20
        if suffix in {".md", ".markdown", ".txt"}:
            score += 10
        leads.append({
            "name": path.name,
            "path": str(path.resolve()),
            "suffix": suffix,
            "size": size,
            "sha256": _sha256(path),
            "score": score,
            "flags": flags,
            "decoys": decoys,
            "excerpt": excerpt,
            "trusted": False,
            "warning": "Untrusted local lead: verify every claim against artifact bytes.",
        })
    leads.sort(key=lambda item: (-item["score"], item["name"]))
    return leads[:max_files]
