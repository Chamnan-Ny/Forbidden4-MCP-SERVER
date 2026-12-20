"""Playbook and write-up knowledge base with local full-text retrieval.

This is the retrieval layer for RAG: structured playbooks and prose write-ups
are indexed in SQLite FTS5 (with a LIKE fallback) and searched before planning.
The model still does the reasoning; this module supplies relevant experience.
"""

from __future__ import annotations

import copy
import difflib
import getpass
import hashlib
import html as html_lib
import json
import logging
import os
import re
import socket
import sqlite3
import threading
import time
import uuid
from collections import OrderedDict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from .config import Settings

LOG = logging.getLogger(__name__)

# Process-level knowledge-DB init cache and bounded search result cache.
_INITIALIZED_DBS: dict[str, tuple[bool, tuple]] = {}
_INIT_LOCK = threading.Lock()
_SEARCH_CACHE: "OrderedDict[tuple, list[dict[str, Any]]]" = OrderedDict()
_SEARCH_CACHE_LOCK = threading.Lock()
_SEARCH_CACHE_MAX = 256
_SEARCH_CACHE_TTL_SECONDS = 300.0


def _db_stamp(path: Path) -> tuple:
    parts: list[Any] = []
    for candidate in (path, Path(str(path) + "-wal")):
        try:
            stat = candidate.stat()
            parts.extend([stat.st_mtime_ns, stat.st_size])
        except OSError:
            parts.extend([0, 0])
    return tuple(parts)

_SLUG_RE = re.compile(r"[^a-z0-9]+")
_TERM_RE = re.compile(r"[A-Za-z0-9_]+")
_FLAG_RE = re.compile(
    # Public write-ups use many prefixes (UTFLAG, HTB, picoCTF, ...). A flag is
    # an identifier immediately followed by a brace and a short payload.
    r'(?i)\b(?!PREFIX\{|EXAMPLE\{|PLACEHOLDER\{)[A-Za-z0-9][A-Za-z0-9_]{1,24}\{[^}\n"\',]{4,300}\}'
)
# Word-wrapped flags and flags embedded in hex dumps often span newlines. Keep
# this list focused on CTF-style prefixes so code structs and regexes survive.
_FLAG_PREFIX_PATTERN = (
    r"(?:[a-z0-9_]{0,24}ctf|[a-z0-9_]{0,24}flag|hitcon|hxp|mcl|asis|dctf|"
    r"nflag|tmctf|twctf|midnight|ooo|eko|sctf|whitehat|meepwnctf|hackover18|"
    r"actf|thm|cstechnion|cf|y5f|ph0wn|ses|wn|bhflagy|htb|sekai)"
)
_FLAG_MULTILINE_RE = re.compile(
    rf"(?is)\b{_FLAG_PREFIX_PATTERN}\{{[^{{}}]{{4,500}}\}}"
)
_FLAG_TRUNCATED_RE = re.compile(
    r"(?is)\b" + _FLAG_PREFIX_PATTERN + r"\{[^\n\"']{0,300}(?=[\"']|\n|$)"
)
_GENERIC_BRACE_RE = re.compile(
    r"\b(?!PREFIX\{|EXAMPLE\{|PLACEHOLDER\{)"
    r"[A-Za-z][A-Za-z0-9_]{1,30}\{[^{}]{4,300}\}",
    re.S | re.I,
)
_ELLIPSIS_PLACEHOLDER_RE = re.compile(r"\b[A-Za-z0-9_]{1,30}\{\.\.\.\}")
_SUSPICIOUS_FLAG_RE = re.compile(
    r"\b([A-Za-z][A-Za-z0-9_]{2,29})\{([^{}]{8,300})\}",
    re.S,
)
_HEX32_RE = re.compile(r"\b[a-f0-9]{32}\b", re.IGNORECASE)
CATEGORIES = {
    "crypto",
    "forensics",
    "stego",
    "web",
    "reverse",
    "pwn",
    "osint",
    "misc",
    # Write-up collections that do not fit the eight Jeopardy categories.
    "active-directory",
    "prolabs",
    "labs",
}

# The public ingestion schema uses descriptive category names. The retrieval
# layer keeps the short names used by the classifier and technique registry.
CATEGORY_ALIASES = {
    "crypto": "crypto",
    "cryptography": "crypto",
    "forensics": "forensics",
    "digital_forensics": "forensics",
    "stego": "stego",
    "steganography": "stego",
    "web": "web",
    "web_exploitation": "web",
    "web-exploitation": "web",
    "reverse": "reverse",
    "reversing": "reverse",
    "reverse_engineering": "reverse",
    "reverse-engineering": "reverse",
    "pwn": "pwn",
    "binary": "pwn",
    "binary_exploitation": "pwn",
    "binary-exploitation": "pwn",
    "osint": "osint",
    "misc": "misc",
    "miscellaneous": "misc",
    "active-directory": "active-directory",
    "prolabs": "prolabs",
    "labs": "labs",
}

EXTERNAL_CATEGORIES = {
    "crypto",
    "forensics",
    "steganography",
    "web_exploitation",
    "reverse_engineering",
    "binary_exploitation",
    "osint",
    "miscellaneous",
}

VERIFICATION_STATUSES = {
    "imported",
    "unverified",
    "tested",
    "verified",
    "failed",
    "disputed",
    "needs_review",
}
VALIDATION_STATUSES = {"disputed", "unverified", "partially_verified", "verified"}
TECHNIQUE_ID_RE = re.compile(r"^TECH-[A-F0-9]{16}$")

# Schema v2 is additive. Records without v2 fields keep schema_version=1.0.
PLAYBOOK_SCHEMA_VERSION = "2.0"
V2_FIELDS = {
    "schema_version",
    "record_scope",
    "search_visibility",
    "aliases",
    "related_techniques",
    "required_evidence",
    "prerequisite_checks",
    "tool_details",
    "expected_results",
    "failure_modes",
    "difficulty_rationale",
    "estimated_time",
    "secrets_policy",
    "challenge_context",
    "quality_flags",
}
RECORD_SCOPES = {"technique", "challenge", "tool"}
SEARCH_VISIBILITIES = {"technique", "evidence", "tool"}


def normalize_category(value: Any) -> str:
    """Map an external category name to the internal retrieval category."""
    raw = str(value or "misc").strip().lower().replace(" ", "_")
    return CATEGORY_ALIASES.get(raw, raw if raw in CATEGORIES else "misc")


class PlaybookError(ValueError):
    """Raised for invalid playbooks or write-up paths."""


# --------------------------------------------------------------- write-up registry
_TRACKING_PARAMS = re.compile(
    r"^(utm_.*|ref|ref_src|ref_url|source|fbclid|gclid|mc_cid|mc_eid|igshid|si)$",
    re.IGNORECASE,
)
_FRONT_MATTER_SPLIT = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.S)
_H1_RE = re.compile(r"^\s*#\s+(.+?)\s*#*\s*$", re.M)
_GENERIC_REGISTRY_TITLES = {
    "overview", "source", "readme", "writeup", "write-up", "write up",
    "solution", "index", "home", "introduction", "summary", "table of contents",
}


def process_owner() -> str:
    """Identify the process/thread writing to the knowledge base."""
    try:
        user = getpass.getuser()
    except Exception:  # noqa: BLE001 - containers may not have a passwd entry
        user = os.environ.get("USER") or os.environ.get("LOGNAME") or "unknown"
    return f"{user}@{socket.gethostname()}:{os.getpid()}/{threading.current_thread().name}"


def canonical_writeup_url(value: str) -> str:
    """Normalize a write-up URL so anchors and tracking params do not fork it."""
    raw = html_lib.unescape(str(value or "").strip())
    if not raw or not re.match(r"^https?://", raw, re.I):
        return ""
    parts = urlsplit(raw)
    host = (parts.hostname or "").lower()
    if not host:
        return ""
    if parts.port and parts.port not in (80, 443):
        host = f"{host}:{parts.port}"
    query = [
        (key, val)
        for key, val in parse_qsl(parts.query, keep_blank_values=True)
        if not _TRACKING_PARAMS.match(key)
    ]
    path = re.sub(r"/{2,}", "/", parts.path or "/")
    if len(path) > 1:
        path = path.rstrip("/")
    return urlunsplit(("https" if parts.scheme.lower() == "https" else "http", host, path,
                       urlencode(query), ""))


def writeup_content_hash(text: str) -> str:
    """Stable hash of the meaningful text, ignoring whitespace and front matter."""
    normalized = re.sub(r"\s+", " ", str(text or "")).strip()
    return hashlib.sha256(normalized.encode("utf-8", "replace")).hexdigest()


def writeup_title_key(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(title or "").lower())[:200]


def split_front_matter(text: str) -> tuple[dict[str, str], str]:
    """Parse the small YAML front matter used by exported write-ups.

    Only scalar ``key: value`` pairs are supported; that is all the ingestion
    exporter and hand-written notes use. The body is returned without matter.
    """
    raw = str(text or "")
    match = _FRONT_MATTER_SPLIT.match(raw)
    if not match:
        return {}, raw
    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        key, value = line.split(":", 1)
        key = key.strip().lower()
        if not re.fullmatch(r"[a-z0-9_]+", key):
            continue
        parsed = value.strip().strip("\"'")
        meta[key] = parsed
    return meta, raw[match.end():]


def _first_heading(text: str) -> str:
    match = _H1_RE.search(text or "")
    return match.group(1).strip() if match else ""


def infer_writeup_category(text: str, *, path: str | Path | None = None, title: str = "") -> str:
    """Best-effort category for ``category="auto"`` using the shared classifier.

    Path segments win because exported trees (``writeups/crypto/...``) carry a
    human label. Otherwise keyword scores on the body/title decide, and weak
    evidence falls back to ``misc`` instead of guessing.
    """
    if path:
        for part in reversed(Path(path).parts[:-1]):
            key = part.strip().lower().replace(" ", "_").replace("-", "_")
            if key in CATEGORY_ALIASES:
                return normalize_category(key)
            if key in CATEGORIES:
                return key
    from .classifier import classify_writeup_text

    result = classify_writeup_text(str(text or "")[:20000])
    primary = result.get("primary", "misc")
    return primary if primary in CATEGORIES else normalize_category(primary)


def _registry_title(title: str, meta: dict[str, str], body: str, source: Path) -> str:
    candidate = (
        meta.get("title")
        or (title or "").strip()
        or _first_heading(body).strip()
        or source.stem
    )
    candidate = re.sub(r"\s+", " ", candidate).strip()
    return candidate[:300]


_SECRET_RE = re.compile(
    r"(?i)\b(password|passwd|pwd|secret|token|api[_-]?key|private[_-]?key)"
    r"(\s*[:=]\s*)([\"']?)([^\s\"'`,;]{5,})"
)
_TOKEN_RE = re.compile(
    r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|"
    r"xox[baprs]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9]{20,})\b"
)
_PRIVATE_KEY_RE = re.compile(
    r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----.*?"
    r"-----END (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",
    re.DOTALL,
)


def redact_sensitive(text: str) -> str:
    """Redact flags, credentials, tokens, and private keys from stored notes."""
    value = text or ""
    value = _PRIVATE_KEY_RE.sub("<REDACTED_PRIVATE_KEY>", value)
    value = _TOKEN_RE.sub("<REDACTED_TOKEN>", value)
    value = _SECRET_RE.sub(
        lambda match: f"{match.group(1)}{match.group(2)}<REDACTED_SECRET>", value
    )
    return redact_flags(value)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _slug(value: str) -> str:
    slug = _SLUG_RE.sub("-", (value or "").strip().lower()).strip("-")
    return slug[:80] or "playbook"


def _as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, (list, tuple)):
        return [str(item) for item in value if str(item).strip()]
    return [str(value)]


_CONCEPT_STOPWORDS = {
    "the", "and", "for", "with", "from", "that", "this", "into", "when",
    "where", "which", "while", "then", "than", "using", "use", "used", "can",
    "will", "your", "you", "are", "was", "were", "has", "have", "had", "not",
    "but", "its", "our", "their", "them", "they", "all", "any", "one", "two",
    "step", "phase", "challenge", "writeup", "write", "up", "flag", "ctf",
}


def make_technique_id(seed: str) -> str:
    """Create a permanent, opaque technique ID from a stable seed."""
    digest = hashlib.sha1((seed or "playbook").encode("utf-8")).hexdigest()[:16].upper()
    return f"TECH-{digest}"


def concept_tokens(playbook: dict[str, Any]) -> set[str]:
    """Distinctive terms used for near-duplicate technique matching."""
    parts = [
        str(playbook.get("name") or ""),
        str(playbook.get("subcategory") or ""),
        str(playbook.get("concept") or ""),
        str(playbook.get("description") or "")[:900],
        " ".join(_as_list(playbook.get("indicators"))),
        " ".join(_as_list(playbook.get("aliases"))),
        " ".join(_as_list(playbook.get("tools"))),
        " ".join(_as_list(playbook.get("technologies"))),
        " ".join(
            str(item.get("description") or "")
            for item in (playbook.get("required_evidence") or [])
            if isinstance(item, dict)
        ),
        " ".join(
            str(item.get("name") or "")
            for item in (playbook.get("tool_details") or [])
            if isinstance(item, dict)
        ),
        " ".join(
            " ".join(str(item.get(key) or "") for key in ("symptom", "alternative"))
            for item in (playbook.get("failure_modes") or [])
            if isinstance(item, dict)
        ),
        " ".join(
            _as_list((playbook.get("expected_results") or {}).get("success_criteria"))
        ),
    ]
    for step in playbook.get("steps") or playbook.get("phases") or []:
        if not isinstance(step, dict):
            continue
        parts.append(str(step.get("action") or "")[:600])
        parts.append(str(step.get("command") or "")[:600])
        parts.append(str(step.get("code") or "")[:600])
        parts.append(str(step.get("expected") or "")[:300])
    tokens = {
        token
        for token in _TERM_RE.findall(" ".join(parts).lower())
        if len(token) > 2 and token not in _CONCEPT_STOPWORDS
    }
    return tokens


def concept_signature(playbook: dict[str, Any]) -> str:
    return " ".join(sorted(concept_tokens(playbook)))[:4000]


def _validation_status(verification: dict[str, Any]) -> str:
    status = str(verification.get("status") or "imported").lower()
    if status == "verified":
        return "verified"
    if status == "tested":
        return "partially_verified"
    if status in {"disputed", "failed"}:
        return "disputed"
    return "unverified"


def _normalize_verification(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict):
        value = {"status": value} if value else {}
    status = str(value.get("status") or "imported").strip().lower()
    if status not in VERIFICATION_STATUSES:
        status = "needs_review"
    return {
        "status": status,
        "tested": bool(value.get("tested", False)),
        "notes": str(value.get("notes") or ""),
        "evidence": str(value.get("evidence") or ""),
        "method": str(value.get("method") or ""),
        "independent": bool(value.get("independent", False)),
        "reproduced_at": str(value.get("reproduced_at") or ""),
        "evidence_level": str(value.get("evidence_level") or ""),
        "reviewer": str(value.get("reviewer") or ""),
        "updated_at": str(value.get("updated_at") or _now()),
    }


def _normalize_source(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict):
        value = {"url": str(value)} if value else {}
    keys = (
        "repository",
        "url",
        "author",
        "license",
        "path",
        "commit",
        "retrieved_at",
        "content_sha256",
        "original_url",
        "usage_note",
        "external_writeups",
        "playbook_sha256",
        "static_validation",
        "extractor_version",
        "challenge_id",
        "source_urls",
        "validation_evidence",
        "validation_runs",
        "format",
        "mime_type",
        "document_title",
        "page_count",
        "document_sha256",
        "extraction_confidence",
        "extraction_warnings",
        "extractor",
        "ocr",
        "document",
        "page_refs",
        "section_refs",
        "section_anchors",
        "location",
        "links",
        "images",
    )
    return {key: value.get(key) for key in keys if value.get(key) not in (None, "", [])}


def _normalize_required_evidence(value: Any) -> list[dict[str, Any]]:
    items = value if isinstance(value, list) else ([value] if value else [])
    result: list[dict[str, Any]] = []
    for item in items:
        if isinstance(item, str):
            result.append(
                {"kind": "artifact", "description": item.strip(), "required": True, "source": ""}
            )
        elif isinstance(item, dict):
            description = str(item.get("description") or item.get("value") or "").strip()
            if not description:
                continue
            result.append(
                {
                    "kind": str(item.get("kind") or "artifact").strip().lower(),
                    "description": description,
                    "required": bool(item.get("required", True)),
                    "source": str(item.get("source") or "").strip(),
                }
            )
    return result


def _normalize_prerequisite_checks(value: Any) -> list[dict[str, Any]]:
    items = value if isinstance(value, list) else ([value] if value else [])
    result: list[dict[str, Any]] = []
    for item in items:
        if isinstance(item, str):
            result.append(
                {"kind": "note", "description": item.strip(), "command": "", "expected": ""}
            )
        elif isinstance(item, dict):
            description = str(item.get("description") or item.get("value") or "").strip()
            command = str(item.get("command") or "").strip()
            if not description and not command:
                continue
            result.append(
                {
                    "kind": str(item.get("kind") or "note").strip().lower(),
                    "description": description,
                    "command": command,
                    "expected": str(item.get("expected") or "").strip(),
                }
            )
    return result


def _normalize_tool_details(value: Any) -> list[dict[str, Any]]:
    items = value if isinstance(value, list) else ([value] if value else [])
    result: list[dict[str, Any]] = []
    for item in items:
        if isinstance(item, str):
            name = item.strip()
            if name:
                result.append(
                    {"name": name, "version": "", "install": "", "docs": "", "required": True}
                )
        elif isinstance(item, dict):
            name = str(item.get("name") or item.get("tool") or "").strip()
            if not name:
                continue
            result.append(
                {
                    "name": name,
                    "version": str(item.get("version") or "").strip(),
                    "install": str(item.get("install") or "").strip(),
                    "docs": str(item.get("docs") or "").strip(),
                    "required": bool(item.get("required", True)),
                }
            )
    return result


def _normalize_expected_results(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        criteria = _as_list(value.get("success_criteria") or value.get("criteria"))
        artifacts = _as_list(value.get("artifacts"))
        confidence = str(value.get("confidence") or "")
    elif isinstance(value, list):
        criteria, artifacts, confidence = _as_list(value), [], ""
    elif value:
        criteria, artifacts, confidence = [str(value)], [], ""
    else:
        criteria, artifacts, confidence = [], [], ""
    return {"success_criteria": criteria, "artifacts": artifacts, "confidence": confidence}


def _normalize_failure_modes(value: Any) -> list[dict[str, Any]]:
    items = value if isinstance(value, list) else ([value] if value else [])
    result: list[dict[str, Any]] = []
    for item in items:
        if isinstance(item, str):
            result.append(
                {
                    "symptom": item.strip(),
                    "likely_cause": "",
                    "alternative": "",
                    "next_technique": "",
                }
            )
        elif isinstance(item, dict):
            symptom = str(item.get("symptom") or item.get("description") or "").strip()
            if not symptom:
                continue
            result.append(
                {
                    "symptom": symptom,
                    "likely_cause": str(item.get("likely_cause") or item.get("cause") or "").strip(),
                    "alternative": str(item.get("alternative") or "").strip(),
                    "next_technique": str(item.get("next_technique") or "").strip(),
                }
            )
    return result


def _normalize_estimated_time(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        try:
            low = int(value.get("min_minutes") or value.get("min") or 0)
        except (TypeError, ValueError):
            low = 0
        try:
            high = int(value.get("max_minutes") or value.get("max") or low)
        except (TypeError, ValueError):
            high = low
        return {
            "min_minutes": max(0, low),
            "max_minutes": max(low, high),
            "notes": str(value.get("notes") or value.get("assumptions") or ""),
        }
    if isinstance(value, (int, float)):
        minutes = max(0, int(value))
        return {"min_minutes": minutes, "max_minutes": minutes, "notes": ""}
    if value:
        return {"min_minutes": 0, "max_minutes": 0, "notes": str(value)}
    return {"min_minutes": 0, "max_minutes": 0, "notes": ""}


def _normalize_step_commands(raw: dict[str, Any], command: str, expected: str) -> list[dict[str, Any]]:
    value = raw.get("commands")
    result: list[dict[str, Any]] = []
    if isinstance(value, list):
        for item in value:
            if isinstance(item, str):
                if item.strip():
                    result.append({"shell": item.strip(), "description": "", "expected": ""})
            elif isinstance(item, dict):
                shell = str(item.get("shell") or item.get("command") or "").strip()
                if shell:
                    result.append(
                        {
                            "shell": shell,
                            "description": str(item.get("description") or "").strip(),
                            "expected": str(item.get("expected") or "").strip(),
                        }
                    )
    elif command:
        result.append({"shell": command, "description": "", "expected": expected})
    return result


def _secret_fields_in_playbook(
    name: str,
    description: str,
    concept: str,
    objective: str,
    steps: list[dict[str, Any]],
    lessons: list[str],
) -> list[str]:
    fields: list[str] = []

    def check(label: str, text: Any) -> None:
        value = str(text or "")
        if not value:
            return
        if (
            _PRIVATE_KEY_RE.search(value)
            or _TOKEN_RE.search(value)
            or _SECRET_RE.search(value)
            or _FLAG_RE.search(value)
        ):
            fields.append(label)

    check("name", name)
    check("description", description)
    check("concept", concept)
    check("objective", objective)
    for index, step in enumerate(steps, start=1):
        for key in ("action", "command", "code", "expected", "fallback"):
            check(f"steps[{index}].{key}", step.get(key))
    for index, lesson in enumerate(lessons, start=1):
        check(f"lessons_learned[{index}]", lesson)
    return sorted(set(fields))


def normalize_playbook(data: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise PlaybookError("playbook must be a JSON object")
    name = str(data.get("name") or data.get("title") or "").strip()
    if not name:
        raise PlaybookError("playbook requires a name")
    steps_raw = data.get("steps") if data.get("steps") is not None else data.get("phases")
    if not isinstance(steps_raw, list) or not steps_raw:
        raise PlaybookError("playbook requires a non-empty steps or phases list")

    when = data.get("when") or data.get("signals") or {}
    if isinstance(when, (list, tuple, str)):
        when = {"signals": _as_list(when)}
    if not isinstance(when, dict):
        when = {}
    when.setdefault("signals", _as_list(when.get("signals")))
    when.setdefault("not_for", _as_list(when.get("not_for")))
    when.setdefault("services", _as_list(when.get("services")))
    when.setdefault("os", str(when.get("os") or data.get("os") or ""))

    steps: list[dict[str, Any]] = []
    used_ids: set[str] = set()
    used_orders: set[int] = set()
    for index, raw in enumerate(steps_raw, start=1):
        if isinstance(raw, str):
            raw = {"action": raw}
        if not isinstance(raw, dict):
            raise PlaybookError(f"step {index} must be an object or string")
        command = str(raw.get("command") or "").strip()
        code = str(raw.get("code") or "").strip()
        action = str(
            raw.get("action")
            or raw.get("purpose")
            or command
            or code
            or raw.get("title")
            or ""
        ).strip()
        title = str(raw.get("title") or raw.get("name") or raw.get("phase") or f"Step {index}").strip()
        if not action:
            raise PlaybookError(f"step {index} requires action, command, or code")
        base_id = _slug(str(raw.get("id") or title)) or f"step-{index}"
        step_id = base_id
        suffix = 2
        while step_id in used_ids:
            step_id = f"{base_id}-{suffix}"
            suffix += 1
        used_ids.add(step_id)
        try:
            order = int(raw.get("order"))
        except (TypeError, ValueError):
            order = index
        if order < 1 or order in used_orders:
            order = index
        used_orders.add(order)
        expected = str(raw.get("expected") or raw.get("expect") or "")
        step = {
            "id": step_id,
            "order": order,
            "phase": _slug(str(raw.get("phase") or "test")).replace("-", "_") or "test",
            "title": title,
            "action": action,
            "purpose": str(raw.get("purpose") or ""),
            "precondition": str(raw.get("precondition") or ""),
            "tools": _as_list(raw.get("tools") or raw.get("tool")),
            "command": command,
            "commands": _normalize_step_commands(raw, command, expected),
            "code": code,
            "language": str(raw.get("language") or ("bash" if command else "python")),
            "tool": str(raw.get("tool") or ""),
            "expected": expected,
            "evidence": (
                raw.get("evidence")
                if isinstance(raw.get("evidence"), (str, list, tuple, dict))
                else ""
            ),
            "success_criteria": _as_list(raw.get("success_criteria")),
            "next_step": str(raw.get("next_step") or ""),
            "fallback": str(raw.get("fallback") or ""),
            "failure_alternatives": _as_list(raw.get("failure_alternatives")),
            "timeout_seconds": int(raw.get("timeout_seconds") or 0),
            "risk": str(raw.get("risk") or "low"),
        }
        if raw.get("source_page") not in (None, ""):
            try:
                step["source_page"] = int(raw["source_page"])
            except (TypeError, ValueError):
                pass
        for location_key in ("source_section", "source_anchor"):
            if raw.get(location_key) not in (None, ""):
                step[location_key] = str(raw[location_key])[:300]
        steps.append(step)

    playbook_id = _slug(str(data.get("id") or name))
    raw_category = str(data.get("category") or "misc").strip().lower().replace(" ", "_")
    category = normalize_category(raw_category)
    schema_category = raw_category if raw_category in EXTERNAL_CATEGORIES else None
    source = _normalize_source(data.get("source"))
    verification = _normalize_verification(data.get("verification"))
    canonical_validation = _validation_status(verification)
    requested_validation = str(data.get("validation_status") or "").strip().lower()
    if requested_validation in VALIDATION_STATUSES:
        rank = {"disputed": 0, "unverified": 1, "partially_verified": 2, "verified": 3}
        if rank[requested_validation] <= rank[canonical_validation]:
            canonical_validation = requested_validation
    technique_id = str(data.get("technique_id") or "")
    if not TECHNIQUE_ID_RE.fullmatch(technique_id):
        technique_id = make_technique_id(f"playbook:{playbook_id}")
    source_urls = _as_list(data.get("source_urls"))
    for url in (
        source.get("url"),
        source.get("original_url"),
        source.get("external_writeups"),
    ):
        for item in _as_list(url):
            if item and item not in source_urls:
                source_urls.append(item)
    prerequisites = _as_list(data.get("prerequisites"))
    for step in steps:
        precondition = str(step.get("precondition") or "").strip()
        if precondition and precondition not in prerequisites:
            prerequisites.append(precondition)
    concept = str(
        data.get("concept")
        or data.get("underlying_concept")
        or data.get("objective")
        or data.get("description")
        or ""
    ).strip()[:900]
    validation_notes = str(data.get("validation_notes") or "").strip()
    if not validation_notes:
        validation_notes = " ".join(
            item
            for item in (verification.get("notes"), verification.get("evidence"))
            if item
        ).strip()
    if source_urls:
        source["source_urls"] = source_urls
    if data.get("challenge_id"):
        source["challenge_id"] = str(data["challenge_id"])

    playbook_type = str(data.get("playbook_type") or "challenge").strip().lower()
    default_scope = {"technique": "technique", "challenge": "challenge", "script": "tool"}.get(
        playbook_type, "challenge"
    )
    record_scope = str(data.get("record_scope") or default_scope).strip().lower()
    if record_scope not in RECORD_SCOPES:
        record_scope = default_scope
    default_visibility = {
        "technique": "technique",
        "challenge": "evidence",
        "tool": "tool",
    }[record_scope]
    search_visibility = str(data.get("search_visibility") or default_visibility).strip().lower()
    if search_visibility not in SEARCH_VISIBILITIES:
        search_visibility = default_visibility
    schema_version = str(
        data.get("schema_version")
        or ("2.0" if any(key in data for key in V2_FIELDS) else "1.0")
    )
    aliases = _as_list(data.get("aliases"))
    related_techniques = _as_list(data.get("related_techniques"))
    required_evidence = _normalize_required_evidence(data.get("required_evidence"))
    prerequisite_checks = _normalize_prerequisite_checks(data.get("prerequisite_checks"))
    tool_details = _normalize_tool_details(data.get("tool_details"))
    expected_results = _normalize_expected_results(data.get("expected_results"))
    failure_modes = _normalize_failure_modes(data.get("failure_modes"))
    estimated_time = _normalize_estimated_time(data.get("estimated_time"))
    difficulty_rationale = str(data.get("difficulty_rationale") or "").strip()
    quality_flags = [
        flag for flag in _as_list(data.get("quality_flags"))
        if flag not in ("missing_required_evidence", "missing_estimated_time")
    ]
    secret_fields = _secret_fields_in_playbook(
        name,
        str(data.get("description") or ""),
        concept,
        str(data.get("objective") or ""),
        steps,
        _as_list(data.get("lessons_learned")),
    )
    secrets_policy = (
        dict(data.get("secrets_policy")) if isinstance(data.get("secrets_policy"), dict) else {}
    )
    secrets_policy = {
        "scope": record_scope,
        "contains_live_secrets": bool(secrets_policy.get("contains_live_secrets", False)),
        "redaction": str(
            secrets_policy.get("redaction") or "flags,credentials,tokens,private_keys"
        ),
        "challenge_context_ref": str(secrets_policy.get("challenge_context_ref") or ""),
    }
    challenge_context = (
        dict(data.get("challenge_context"))
        if record_scope == "challenge" and isinstance(data.get("challenge_context"), dict)
        else {}
    )
    challenge_secret = False
    if challenge_context:
        context_blob = json.dumps(challenge_context, ensure_ascii=False)
        challenge_secret = bool(
            _PRIVATE_KEY_RE.search(context_blob)
            or _TOKEN_RE.search(context_blob)
            or _SECRET_RE.search(context_blob)
            or _FLAG_RE.search(context_blob)
        )
    if secret_fields or challenge_secret:
        if record_scope == "challenge":
            secrets_policy["contains_live_secrets"] = True
            if "challenge_secret_present" not in quality_flags:
                quality_flags.append("challenge_secret_present")
        else:
            if "possible_secret" not in quality_flags:
                quality_flags.append("possible_secret")
    if playbook_type == "technique" and not required_evidence:
        if "missing_required_evidence" not in quality_flags:
            quality_flags.append("missing_required_evidence")
    if playbook_type == "technique" and not (
        estimated_time.get("min_minutes") or estimated_time.get("max_minutes")
    ):
        if "missing_estimated_time" not in quality_flags:
            quality_flags.append("missing_estimated_time")
    pending_review = [
        item for item in (data.get("pending_review") or []) if isinstance(item, dict)
    ]
    if secret_fields and record_scope != "challenge":
        if not any(item.get("kind") == "secret_redaction" for item in pending_review):
            pending_review.append(
                {
                    "kind": "secret_redaction",
                    "fields": secret_fields,
                    "action": "review_and_move_to_challenge_context",
                    "at": _now(),
                }
            )
    return {
        "schema_version": schema_version,
        "record_scope": record_scope,
        "search_visibility": search_visibility,
        "aliases": aliases,
        "related_techniques": related_techniques,
        "required_evidence": required_evidence,
        "prerequisite_checks": prerequisite_checks,
        "tool_details": tool_details,
        "expected_results": expected_results,
        "failure_modes": failure_modes,
        "difficulty_rationale": difficulty_rationale,
        "estimated_time": estimated_time,
        "secrets_policy": secrets_policy,
        "challenge_context": challenge_context,
        "quality_flags": quality_flags,
        "id": playbook_id,
        "technique_id": technique_id,
        "name": name,
        "category": category,
        "schema_category": schema_category or data.get("schema_category") or "",
        "subcategory": str(data.get("subcategory") or "").strip().lower().replace(" ", "_"),
        "platform": str(data.get("platform") or ""),
        "difficulty": str(data.get("difficulty") or "").strip().lower(),
        "os": str(data.get("os") or ""),
        "services": _as_list(data.get("services")),
        "technologies": _as_list(data.get("technologies")),
        "description": str(data.get("description") or ""),
        "concept": concept,
        "objective": str(data.get("objective") or ""),
        "prerequisites": prerequisites,
        "indicators": _as_list(data.get("indicators")),
        "flag_method": data.get("flag_method") if isinstance(data.get("flag_method"), dict) else {},
        "lessons_learned": _as_list(data.get("lessons_learned")),
        "negative_results": _as_list(data.get("negative_results")),
        "source": source,
        "source_urls": source_urls,
        "source_repository": str(data.get("source_repository") or source.get("repository") or ""),
        "author": str(data.get("author") or source.get("author") or ""),
        "license": str(data.get("license") or source.get("license") or ""),
        "verification": verification,
        "validation_status": canonical_validation,
        "validation_notes": validation_notes,
        "when": when,
        "steps": steps,
        "phases": [dict(step) for step in steps],
        "tools": _as_list(data.get("tools") or data.get("tool")),
        # Structured retrieval metadata (filters: technique/difficulty/
        # architecture/protections/required_tools/source_type/verified/tags).
        "technique": str(data.get("technique") or data.get("subcategory") or ""),
        "architecture": str(data.get("architecture") or data.get("arch") or ""),
        "protections": _as_list(data.get("protections") or data.get("mitigations")),
        "required_tools": _as_list(
            data.get("required_tools") or data.get("tools") or data.get("tool")
        ),
        "source_type": str(
            data.get("source_type")
            or (source.get("type") if isinstance(source, dict) else "")
            or ""
        ),
        "verified": bool(data.get("verified"))
        or canonical_validation in {"verified", "partially_verified"},
        "tags": _as_list(data.get("tags")),
        "playbook_type": playbook_type,
        "success_count": int(data.get("success_count") or 0),
        "failure_count": int(data.get("failure_count") or 0),
        "pending_review": pending_review,
        "created_at": str(data.get("created_at") or _now()),
        "updated_at": str(data.get("updated_at") or _now()),
    }


def playbook_text(playbook: dict[str, Any]) -> str:
    lines = [playbook["name"]]
    if playbook.get("technique_id"):
        lines.append(f"technique_id: {playbook['technique_id']}")
    category = playbook.get("schema_category") or playbook["category"]
    category_line = f"category: {category}"
    if playbook.get("subcategory"):
        category_line += f" / {playbook['subcategory']}"
    lines.append(category_line)
    for label, key in (
        ("platform", "platform"),
        ("difficulty", "difficulty"),
        ("os", "os"),
        ("objective", "objective"),
        ("concept", "concept"),
        ("description", "description"),
    ):
        if playbook.get(key):
            lines.append(f"{label}: {playbook[key]}")
    for alias in _as_list(playbook.get("aliases")):
        lines.append(f"alias: {alias}")
    for related in _as_list(playbook.get("related_techniques")):
        lines.append(f"related technique: {related}")
    if playbook.get("prerequisites"):
        lines.append("prerequisites: " + "; ".join(_as_list(playbook["prerequisites"])))
    for check in playbook.get("prerequisite_checks") or []:
        if isinstance(check, dict):
            detail = check.get("description") or check.get("command") or ""
            if detail:
                lines.append(f"prerequisite check: {detail}")
    if playbook.get("technologies"):
        lines.append("technologies: " + ", ".join(_as_list(playbook["technologies"])))
    if playbook.get("tools"):
        lines.append("tools: " + ", ".join(_as_list(playbook["tools"])))
    for tool in playbook.get("tool_details") or []:
        if isinstance(tool, dict) and tool.get("name"):
            detail = " ".join(
                str(tool.get(key) or "") for key in ("name", "version", "install")
            ).strip()
            if detail:
                lines.append(f"tool detail: {detail}")
    if playbook.get("indicators"):
        lines.append("indicators: " + "; ".join(_as_list(playbook["indicators"])))
    when = playbook.get("when") or {}
    signals = _as_list(when.get("signals"))
    if signals:
        lines.append("when: " + ", ".join(signals))
    for signal in _as_list(when.get("not_for")):
        lines.append(f"not for: {signal}")
    if when.get("services"):
        lines.append("services: " + ", ".join(_as_list(when.get("services"))))
    if when.get("os"):
        lines.append("os: " + str(when["os"]))
    for evidence in playbook.get("required_evidence") or []:
        if isinstance(evidence, dict) and evidence.get("description"):
            lines.append(f"required evidence: {evidence['description']}")
    for criterion in _as_list((playbook.get("expected_results") or {}).get("success_criteria")):
        lines.append(f"expected result: {criterion}")
    for mode in playbook.get("failure_modes") or []:
        if isinstance(mode, dict) and mode.get("symptom"):
            lines.append(
                "failure mode: "
                + " | ".join(
                    str(mode.get(key) or "")
                    for key in ("symptom", "likely_cause", "alternative")
                    if mode.get(key)
                )
            )
    estimated = playbook.get("estimated_time") or {}
    if estimated.get("min_minutes") or estimated.get("max_minutes"):
        lines.append(
            f"estimated time: {estimated.get('min_minutes', 0)}-{estimated.get('max_minutes', 0)} minutes"
        )
    if playbook.get("difficulty_rationale"):
        lines.append(f"difficulty rationale: {playbook['difficulty_rationale']}")
    for step in playbook.get("steps", []):
        commands = [
            str(item.get("shell") or "")
            for item in (step.get("commands") or [])
            if isinstance(item, dict) and item.get("shell")
        ]
        evidence = step.get("evidence")
        if isinstance(evidence, (list, tuple)):
            evidence = " ; ".join(str(item) for item in evidence)
        elif isinstance(evidence, dict):
            evidence = " ; ".join(str(value) for value in evidence.values() if value)
        lines.append(
            " | ".join(
                item
                for item in (
                    f"step {step.get('order', '')} {step['id']}",
                    step.get("phase", ""),
                    step.get("title", ""),
                    step.get("action", ""),
                    ", ".join(_as_list(step.get("tools"))),
                    " ; ".join(commands) or step.get("command", ""),
                    step.get("code", ""),
                    step.get("expected", ""),
                    str(evidence or ""),
                    step.get("fallback", ""),
                    ", ".join(_as_list(step.get("failure_alternatives"))),
                )
                if item
            )
        )
    for lesson in _as_list(playbook.get("lessons_learned")):
        lines.append(f"lesson: {lesson}")
    for negative in _as_list(playbook.get("negative_results")):
        lines.append(f"negative result: {negative}")
    source = playbook.get("source") or {}
    if source.get("repository"):
        lines.append(f"source repository: {source['repository']}")
    for url in _as_list(playbook.get("source_urls")) or _as_list(source.get("url")):
        lines.append(f"source url: {url}")
    verification = playbook.get("verification") or {}
    if playbook.get("validation_status"):
        lines.append(f"validation: {playbook['validation_status']}")
    if playbook.get("validation_notes"):
        lines.append(f"validation notes: {playbook['validation_notes']}")
    if verification.get("status"):
        lines.append(f"verification: {verification['status']}")
    return "\n".join(line for line in lines if line)


def redact_flag_tokens(text: str) -> str:
    """Redact every brace-shaped token from flag-specific fields."""
    return _GENERIC_BRACE_RE.sub("<REDACTED_FLAG>", text or "")


def _redact_suspicious(match: re.Match[str]) -> str:
    prefix, payload = match.group(1), match.group(2)
    if not (any(character.isupper() for character in prefix) and any(character.islower() for character in prefix)):
        return match.group(0)
    if not ("_" in payload or "'" in payload):
        return match.group(0)
    if any(character in payload for character in ";(){}:"):
        return match.group(0)
    return "<REDACTED_FLAG>"


def redact_flags(text: str) -> str:
    """Remove old flags from retrieved snippets so RAG teaches technique, not answers."""
    text = text or ""
    placeholders: dict[str, str] = {}

    def protect(match: re.Match[str]) -> str:
        key = f"\x00PLACEHOLDER{len(placeholders)}\x00"
        placeholders[key] = match.group(0)
        return key

    text = _ELLIPSIS_PLACEHOLDER_RE.sub(protect, text)
    text = _FLAG_MULTILINE_RE.sub("<REDACTED_FLAG>", text)
    text = _FLAG_TRUNCATED_RE.sub("<REDACTED_FLAG>", text)
    text = _SUSPICIOUS_FLAG_RE.sub(_redact_suspicious, text)
    text = _FLAG_RE.sub("<REDACTED_FLAG>", text)
    for key, value in placeholders.items():
        text = text.replace(key, value)
    lines: list[str] = []
    for line in text.splitlines():
        if re.search(r"(?i)\b(?:flag|user\.txt|root\.txt|key-\d)\b", line):
            line = _HEX32_RE.sub("<REDACTED_HASH>", line)
        lines.append(line)
    return "\n".join(lines)


def _as_filter_values(value: Any) -> list[str]:
    if isinstance(value, (list, tuple, set)):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, bool):
        return ["true" if value else "false"]
    if value is None:
        return []
    text = str(value).strip()
    return [text] if text else []


VALIDATION_RANK = {
    "disputed": 0, "unverified": 0, "imported": 1, "candidate": 1,
    "partially_verified": 2, "tested": 2, "verified": 3,
}


def metadata_matches_filters(doc: dict[str, Any], filters: dict[str, Any] | None) -> bool:
    """Match a document's structured metadata against retrieval filters.

    Supported keys (all case-insensitive):
    technique, difficulty, architecture/arch, protections (all required),
    required_tools/tools (all required), source_type, verified (bool),
    validation_status/min_validation, tags, category-agnostic generic metadata
    keys. Unknown keys match ``metadata[key]`` (any expected value / substring).
    """
    if not filters:
        return True
    metadata = doc.get("metadata") or {}
    if not isinstance(metadata, dict):
        metadata = {}
    kind = str(doc.get("kind") or "").lower()
    tools_raw = []
    for field in ("required_tools", "tools", "tool_details"):
        value = metadata.get(field)
        if isinstance(value, list):
            for item in value:
                if isinstance(item, dict):
                    tools_raw.append(str(item.get("name") or item.get("tool") or ""))
                else:
                    tools_raw.append(str(item))
        elif isinstance(value, str):
            tools_raw.extend(part.strip() for part in value.split(",") if part.strip())
    tool_lookup = {item.lower() for item in tools_raw if item}
    validation = str(
        metadata.get("validation_status")
        or (metadata.get("verification") or {}).get("status")
        or metadata.get("validation")
        or ""
    ).lower()

    for raw_key, raw_expected in filters.items():
        key = str(raw_key or "").strip().lower().replace("-", "_")
        if not key or raw_expected is None or raw_expected == "" or raw_expected == []:
            continue
        expected_values = _as_filter_values(raw_expected)
        expected_lower = [item.lower() for item in expected_values]
        if key == "verified":
            wanted = str(raw_expected).strip().lower() in {"1", "true", "yes", "on"}
            is_verified = bool(metadata.get("verified")) or validation in {"verified", "partially_verified"}
            if wanted != is_verified:
                return False
        elif key == "min_validation":
            wanted_rank = VALIDATION_RANK.get(expected_lower[0], 0) if expected_lower else 0
            if VALIDATION_RANK.get(validation, 0) < wanted_rank:
                return False
        elif key in {"validation_status", "validation"}:
            if validation not in expected_lower:
                return False
        elif key in {"required_tools", "tools"}:
            if not all(item in tool_lookup for item in expected_lower):
                return False
        elif key in {"protections", "protections_all"}:
            present = {
                str(item).lower() for item in (metadata.get("protections") or [])
            }
            if not all(item in present for item in expected_lower):
                return False
        elif key in {"technique", "technique_id", "subcategory"}:
            haystack = " ".join([
                str(metadata.get("technique") or ""),
                str(metadata.get("technique_id") or ""),
                str(metadata.get("subcategory") or ""),
                str(doc.get("title") or ""),
            ]).lower()
            if not any(item in haystack for item in expected_lower):
                return False
        elif key in {"difficulty", "level", "complexity"}:
            haystack = " ".join([
                str(metadata.get("difficulty") or ""),
                str(metadata.get("level") or ""),
                str(metadata.get("complexity") or ""),
            ]).lower().strip()
            if haystack and not any(item in haystack for item in expected_lower):
                return False
            if not haystack:
                # Playbook/technique tags may carry difficulty text.
                haystack = " ".join(str(item) for item in metadata.get("tags") or []).lower()
                if not any(item in haystack for item in expected_lower):
                    return False
        elif key in {"architecture", "arch"}:
            value = str(metadata.get("architecture") or metadata.get("arch") or "").lower()
            if not value or not any(item == value for item in expected_lower):
                return False
        elif key == "source_type":
            actual = str(metadata.get("source_type") or kind or "").lower()
            if not any(item == actual or item in actual for item in expected_lower):
                return False
        else:
            actual = metadata.get(raw_key if raw_key in metadata else key)
            if isinstance(actual, list):
                actual_lower = [str(item).lower() for item in actual]
                if not any(item in actual_lower for item in expected_lower):
                    return False
            elif isinstance(actual, dict):
                actual_text = json.dumps(actual, ensure_ascii=False).lower()
                if not any(item in actual_text for item in expected_lower):
                    return False
            elif actual is not None:
                actual_text = str(actual).lower()
                if not any(item in actual_text for item in expected_lower):
                    return False
            else:
                return False
    return True


def retrieve_for_challenge(
    settings: Settings,
    challenge: dict,
    classification: dict | None = None,
    *,
    attachments: list[dict] | None = None,
    findings: list[dict] | None = None,
    limit: int = 3,
    filters: dict[str, Any] | None = None,
    fast: bool = True,
) -> dict[str, Any]:
    """Retrieve relevant playbooks/write-up sections for a challenge."""
    classification = classification or {}
    parts = [
        challenge.get("name", ""),
        challenge.get("description", ""),
        challenge.get("category", ""),
        str(classification.get("primary_category", "") or classification.get("primary", "")),
        " ".join(str(item) for item in classification.get("signals", []) or []),
    ]
    # Attachment names are often the strongest signal (e.g. pcap, png, elf).
    for item in (attachments or challenge.get("attachments") or []):
        parts.append(str(item.get("name", "")))
    # Prior findings and clues are useful for resumed/replanned solves. Never
    # put a flag candidate into the retrieval query; the knowledge base is for
    # technique, not answer lookup.
    for item in (findings or [])[:20]:
        kind = str(item.get("kind", "")).lower()
        if any(token in kind for token in ("flag", "candidate")):
            continue
        parts.append(kind)
        parts.append(str(item.get("value", ""))[:300])
    query = " ".join(part for part in parts if part)[:2000]
    store = PlaybookStore(settings)
    category = str(
        classification.get("primary_category", "") or classification.get("primary", "")
    )
    # Prefer executable playbooks in the matching category, then fill with
    # relevant write-ups. Only fall back to cross-category playbooks when the
    # category itself has no usable material.
    variants = [
        " ".join(str(item) for item in classification.get("signals", [])[:10]),
        " ".join(
            str(item.get("name", ""))
            for item in (attachments or [])
            if item.get("name")
        ),
        " ".join(str(item.get("kind", "")) for item in (findings or [])[:10] if item.get("kind")),
    ]
    docs = store.search_multi(
        query,
        category=category,
        kind="playbook",
        limit=min(limit, 2),
        variants=variants,
        include_related=True,
        filters=filters,
        fast=fast,
    )
    if not docs:
        docs = store.search_multi(
            query, category=category, kind="writeup", limit=limit,
            variants=variants, include_related=False, filters=filters, fast=fast,
        )
    if not docs:
        docs = store.search_multi(
            query, category=category, limit=limit, variants=variants,
            filters=filters, fast=fast,
        )
    if not docs:
        docs = store.search_multi(
            query, kind="playbook", limit=min(limit, 2), variants=variants,
            filters=filters, fast=fast,
        )
    if not docs:
        docs = store.search_multi(
            query, limit=limit, variants=variants, filters=filters, fast=fast
        )
    seen = {doc["doc_id"] for doc in docs}
    for doc in store.search_multi(
        query, category=category, kind="writeup", limit=limit,
        variants=variants, include_related=False, filters=filters, fast=fast,
    ):
        if doc["doc_id"] not in seen:
            docs.append(doc)
            seen.add(doc["doc_id"])
        if len(docs) >= limit:
            break
    docs = [
        doc
        for doc in docs
        if doc.get("kind") == "playbook"
        or len((doc.get("body") or "").strip()) >= 120
    ][:limit]
    results = []
    for doc in docs:
        results.append(
            {
                "doc_id": doc["doc_id"],
                "title": doc["title"],
                "category": doc["category"],
                "kind": doc["kind"],
                "source": doc["source"],
                "body": redact_flags(doc.get("body", "")[:4000]),
                "metadata": doc.get("metadata", {}),
                "match_reasons": doc.get("match_reasons")
                or [doc.get("match_explanation", "")],
                "match_explanation": doc.get("match_explanation", ""),
                "relevance_score": doc.get("relevance_score", 0.0),
                "rrf_score": doc.get("rrf_score", 0.0),
            }
        )
    dead_ends: dict[str, Any] = {
        "dead_end": False,
        "matches": [],
        "warnings": [],
    }
    challenge_id = str(challenge.get("id") or "")
    if challenge_id:
        try:
            dead_ends = store.check_dead_ends(
                challenge_id,
                category=category,
                include_other_challenges=False,
                limit=3,
            )
        except Exception:  # noqa: BLE001 - retrieval must not break planning
            LOG.exception("failure-record lookup failed during retrieval")
    return {
        "query": query,
        "count": len(results),
        "playbooks": results,
        "known_dead_ends": dead_ends.get("matches", []),
        "dead_end_warnings": dead_ends.get("warnings", []),
        "dead_end": bool(dead_ends.get("dead_end")),
    }


def playbook_fingerprint(playbook: dict[str, Any]) -> str:
    """Stable identity for deduplicating the same technique across paths/repos."""
    payload = {
        "name": str(playbook.get("name") or "").strip().lower(),
        "category": str(playbook.get("category") or "").strip().lower(),
        "subcategory": str(playbook.get("subcategory") or "").strip().lower(),
        "steps": [
            {
                "phase": str(step.get("phase") or ""),
                "action": str(step.get("action") or "")[:1500],
                "command": str(step.get("command") or "")[:3000],
                "code": str(step.get("code") or "")[:3000],
                "expected": str(step.get("expected") or "")[:800],
                "precondition": str(step.get("precondition") or "")[:600],
            }
            for step in (playbook.get("steps") or playbook.get("phases") or [])
        ],
    }
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()


def _step_identity(step: dict[str, Any]) -> str:
    payload = "|".join(
        str(step.get(key) or "").strip().lower()
        for key in ("phase", "action", "command", "code")
    )
    return hashlib.sha1(payload.encode("utf-8")).hexdigest()


def _unique_more(base: list[str], extra: Iterable[str], limit: int = 100) -> list[str]:
    result = list(base)
    for item in extra:
        value = str(item or "").strip()
        if value and value not in result:
            result.append(value)
        if len(result) >= limit:
            break
    return result


def merge_playbook_data(
    existing: dict[str, Any],
    incoming: dict[str, Any],
    *,
    source_url: str = "",
    replace_steps: bool = False,
) -> dict[str, Any]:
    """Merge a near-duplicate or updated source without losing provenance.

    Validated records keep their phases; new source material is queued in
    ``pending_review`` instead of silently replacing verified information.
    """
    base = normalize_playbook(existing)
    inc = normalize_playbook(incoming)
    base["technique_id"] = str(existing.get("technique_id") or base["technique_id"])
    base["created_at"] = str(existing.get("created_at") or base["created_at"])
    if (
        replace_steps
        and base.get("validation_status") != "verified"
        and inc.get("name")
    ):
        base["name"] = inc["name"]
    urls = _unique_more(_as_list(base.get("source_urls")), [
        *_as_list(inc.get("source_urls")),
        source_url,
        (inc.get("source") or {}).get("url", ""),
    ])
    base["source_urls"] = urls
    base.setdefault("source", {})["source_urls"] = urls
    external = _unique_more(
        _as_list((base.get("source") or {}).get("external_writeups")),
        [
            (inc.get("source") or {}).get("url", ""),
            *(inc.get("source_urls") or []),
        ],
    )
    if external:
        base["source"]["external_writeups"] = external
    inc_source = inc.get("source") or {}
    if (
        inc_source.get("repository") == (base.get("source") or {}).get("repository")
        and inc_source.get("path") == (base.get("source") or {}).get("path")
    ):
        if inc_source.get("extractor_version"):
            base["source"]["extractor_version"] = inc_source["extractor_version"]
        if inc_source.get("content_sha256"):
            base["source"]["content_sha256"] = inc_source["content_sha256"]
        for key in (
            "format",
            "mime_type",
            "document_title",
            "page_count",
            "document_sha256",
            "extraction_confidence",
            "extraction_warnings",
            "extractor",
            "ocr",
            "document",
            "page_refs",
            "section_refs",
            "section_anchors",
            "location",
            "links",
            "images",
        ):
            if inc_source.get(key) not in (None, "", []):
                base["source"][key] = inc_source[key]
    for key in (
        "tools",
        "technologies",
        "services",
        "indicators",
        "lessons_learned",
        "negative_results",
        "prerequisites",
        "aliases",
        "related_techniques",
        "quality_flags",
    ):
        base[key] = _unique_more(_as_list(base.get(key)), _as_list(inc.get(key)))
    for key in ("required_evidence", "prerequisite_checks", "tool_details", "failure_modes"):
        existing_items = [
            item for item in (base.get(key) or []) if isinstance(item, dict)
        ]
        seen = {
            json.dumps(item, sort_keys=True, ensure_ascii=False) for item in existing_items
        }
        for item in inc.get(key) or []:
            if not isinstance(item, dict):
                continue
            marker = json.dumps(item, sort_keys=True, ensure_ascii=False)
            if marker not in seen:
                existing_items.append(item)
                seen.add(marker)
        base[key] = existing_items
    for key in ("expected_results", "estimated_time", "secrets_policy", "challenge_context"):
        if not base.get(key) and inc.get(key):
            base[key] = inc[key]
    for key in ("difficulty_rationale",):
        if not base.get(key) and inc.get(key):
            base[key] = inc[key]
    if inc.get("schema_version") == PLAYBOOK_SCHEMA_VERSION:
        base["schema_version"] = PLAYBOOK_SCHEMA_VERSION
    if base.get("validation_status") == "verified" and inc.get("schema_version") == PLAYBOOK_SCHEMA_VERSION:
        changed = [
            key
            for key in V2_FIELDS
            if inc.get(key) and inc.get(key) != base.get(key)
        ]
        if changed:
            pending = list(base.get("pending_review") or [])
            if not any(item.get("kind") == "schema_upgrade" for item in pending):
                pending.append(
                    {
                        "kind": "schema_upgrade",
                        "fields": sorted(changed),
                        "from_version": str(base.get("schema_version") or "1.0"),
                        "to_version": PLAYBOOK_SCHEMA_VERSION,
                        "action": "review_schema_upgrade",
                        "at": _now(),
                    }
                )
                base["pending_review"] = pending[-20:]
    if base.get("validation_status") != "verified":
        if len(str(inc.get("description") or "")) > len(str(base.get("description") or "")):
            base["description"] = inc.get("description", base.get("description", ""))
        if len(str(inc.get("concept") or "")) > len(str(base.get("concept") or "")):
            base["concept"] = inc.get("concept", base.get("concept", ""))
        if len(str(inc.get("objective") or "")) > len(str(base.get("objective") or "")):
            base["objective"] = inc.get("objective", base.get("objective", ""))
    added_steps = 0
    verified = base.get("validation_status") == "verified"
    if (
        replace_steps
        and not verified
        and inc.get("steps")
        and len(inc["steps"]) >= max(1, len(base.get("steps", [])) // 2)
    ):
        base["steps"] = [dict(step) for step in inc["steps"]]
    else:
        base_keys = {_step_identity(step) for step in base.get("steps", [])}
        used_ids = {str(step.get("id") or "") for step in base.get("steps", [])}
        for step in inc.get("steps", []):
            key = _step_identity(step)
            if key in base_keys:
                continue
            base_keys.add(key)
            if verified:
                added_steps += 1
                continue
            candidate = dict(step)
            base_id = str(candidate.get("id") or "step")
            step_id = base_id
            suffix = 2
            while step_id in used_ids:
                step_id = f"{base_id}-{suffix}"
                suffix += 1
            candidate["id"] = step_id
            used_ids.add(step_id)
            base.setdefault("steps", []).append(candidate)
            added_steps += 1
    if verified and (
        added_steps or set(urls) != set(_as_list(existing.get("source_urls")))
    ):
        pending = list(base.get("pending_review") or [])
        pending.append(
            {
                "source_url": source_url
                or (inc.get("source") or {}).get("url", ""),
                "name": inc.get("name", ""),
                "validation_status": inc.get("validation_status", "unverified"),
                "added_steps": added_steps,
                "diff_fingerprint": playbook_fingerprint(inc),
                "incoming_steps": (inc.get("steps") or [])[:20],
                "incoming_source": {
                    **(inc.get("source") or {}),
                    "source_urls": inc.get("source_urls") or [],
                },
                "incoming_description": str(inc.get("description") or "")[:1000],
                "at": _now(),
            }
        )
        base["pending_review"] = pending[-20:]
        note = (
            "Additional source material was queued for review; validated phases "
            "were preserved."
        )
        if note not in str(base.get("validation_notes") or ""):
            base["validation_notes"] = (
                f"{base.get('validation_notes', '')} {note}".strip()
            )
    base["steps"] = base.get("steps", [])
    base["phases"] = [dict(step) for step in base["steps"]]
    base["updated_at"] = _now()
    return base


_QUERY_SYNONYMS = {
    "sqli": ["sql injection"],
    "xss": ["cross site scripting"],
    "rce": ["remote code execution"],
    "lfi": ["local file inclusion"],
    "rfi": ["remote file inclusion"],
    "ssrf": ["server side request forgery"],
    "ssti": ["server side template injection"],
    "xxe": ["xml external entity"],
    "csrf": ["cross site request forgery"],
    "privesc": ["privilege escalation"],
    "uaf": ["use after free"],
    "rop": ["return oriented programming"],
    "jwt": ["json web token"],
    "deser": ["deserialization"],
    "idor": ["insecure direct object reference"],
}


# Phrase-level expansions are conservative: they add domain vocabulary, not
# arbitrary words. Keys are matched as substrings of the normalized query.
_SEMANTIC_EXPANSIONS = {
    "hidden in the pixels": ["lsb", "steganography", "image"],
    "png height": ["png", "ihdr", "chunk"],
    "invisible characters": ["zero width", "unicode", "text steganography"],
    "blocks open": ["seccomp", "sandbox"],
    "allowed syscalls": ["seccomp", "bpf"],
    "high frequency": ["spectrogram", "audio"],
    "frequency spectrum": ["spectrogram", "audio"],
    "text drawn": ["spectrogram"],
    "service ticket": ["kerberos", "kerberoast"],
    "smb admin shares": ["smb", "kerberos"],
    "commit history": ["github", "git", "dork"],
    "same object": ["cloud", "aws", "gcp", "azure"],
    "hash encodings": ["etag", "md5", "content-md5"],
    "icmp echo": ["icmp", "exfiltration"],
    "client_random": ["tls", "pcap"],
    "auth logs": ["auth.log", "timeline"],
    "backdated": ["timeline", "mtime"],
    "cache modification": ["timeline", "mtime"],
    "firmware volumes": ["uefi", "firmware"],
    "dxe modules": ["uefi", "dxe"],
    "secure boot": ["uefi", "secure boot"],
    "zero width": ["zero width", "unicode"],
    "spectrogram": ["spectrogram", "audio"],
    "kerberoasting": ["kerberos", "spn"],
    "as-rep": ["kerberos", "asrep"],
    "pass-the-key": ["kerberos", "overpass"],
    "pass the key": ["kerberos", "overpass"],
    "ssti": ["template injection"],
    "prototype pollution": ["prototype pollution", "javascript"],
    "request smuggling": ["request smuggling", "http"],
    "xs-leak": ["xs leak", "browser"],
    "f5": ["jpeg", "dct"],
    "outguess": ["jpeg", "dct"],
    "jsteg": ["jpeg", "dct"],
    "zsteg": ["lsb", "image"],
    "volatility": ["memory forensics"],
    "plaso": ["timeline"],
    "timesketch": ["timeline"],
    "cloudtrail": ["cloud forensics"],
    "bitlocker": ["disk forensics"],
    "apfs": ["disk forensics"],
    "usn": ["mft", "windows artifacts"],
    "srch": ["windows search"],
    "srum": ["windows artifacts"],
    "jumplist": ["windows artifacts"],
    "prefetch": ["windows artifacts"],
    "seccomp": ["seccomp", "sandbox"],
    "suid": ["setuid", "linux", "privilege escalation"],
    "setuid": ["suid", "linux"],
    "heap": ["heap exploitation"],
    "fastbin": ["heap exploitation", "fastbin"],
    "tcache": ["heap exploitation", "tcache"],
    "ollvm": ["obfuscation", "control flow flattening"],
    "wasm": ["webassembly"],
    "il2cpp": ["unity", "il2cpp"],
    "solana": ["solana", "anchor"],
    "move": ["aptos", "sui", "move"],
    "reentrancy": ["solidity", "evm", "reentrancy"],
    "flash loan": ["solidity", "evm", "flash loan"],
    "oracle manipulation": ["solidity", "evm", "oracle"],
    "merkle": ["merkle", "proof"],
    "signature replay": ["signature", "replay"],
}

_ARTIFACT_HINTS = {
    ".pcap": ["pcap", "network"],
    ".pcapng": ["pcap", "network"],
    ".png": ["png", "image"],
    ".jpg": ["jpeg", "image"],
    ".jpeg": ["jpeg", "image"],
    ".wav": ["audio", "wav"],
    ".mp3": ["audio", "mp3"],
    ".elf": ["elf", "binary"],
    ".exe": ["pe", "windows"],
    ".apk": ["android", "apk"],
    ".evtx": ["evtx", "windows"],
    ".dmp": ["memory", "dump"],
    ".vmem": ["memory", "dump"],
    ".e01": ["disk", "image"],
    ".vmdk": ["disk", "vm"],
    ".img": ["disk", "image"],
    ".pdf": ["pdf"],
    ".zip": ["zip", "archive"],
    ".pyc": ["python", "bytecode"],
    ".wasm": ["wasm"],
    ".sol": ["solidity", "evm"],
    ".sv": ["verilog", "hardware"],
}


def _normalized_text(value: str) -> str:
    return " ".join((value or "").lower().split())


_GENERIC_TOC_TITLES = {
    "table of contents",
    "contents",
    "toc",
    "index",
    "navigation",
    "目录",
    "目录树",
    "目录导航",
}

_GENERIC_SECTION_TITLES = {
    "overview",
    "description",
    "indicators",
    "source",
    "objective",
    "concept",
    "phases",
    "validation notes",
    "prerequisites",
    "when to use",
    "references",
    "credits",
    "attribution",
    "license",
    "introduction",
    "summary",
    "about",
    "output format",
}


def _word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9_]{2,}", text or ""))


def _body_is_link_heavy(text: str) -> bool:
    lines = [line.strip() for line in (text or "").splitlines() if line.strip()]
    if len(lines) < 3:
        return False
    link_lines = sum(
        1
        for line in lines
        if re.search(r"\]\([^)]+\)", line) or line.startswith(("- [", "* ["))
    )
    return (link_lines / len(lines)) >= 0.6 and _word_count(text) < 160


def _is_low_value_chunk(title: str, chunk: str) -> bool:
    normalized = _normalized_text(title)
    if normalized in _GENERIC_TOC_TITLES:
        return _body_is_link_heavy(chunk) or _word_count(chunk) < 40
    return False


def _display_chunk_title(title: str, source: Path) -> str:
    cleaned = (title or "").strip()
    if not cleaned:
        return source.stem
    normalized = _normalized_text(cleaned)
    if (
        normalized in _GENERIC_SECTION_TITLES
        and source.name.lower() == "skill.md"
        and source.parent.name
    ):
        return f"{source.parent.name} — {cleaned}"
    return cleaned


def _query_profile(query: str) -> dict[str, Any]:
    text = _normalized_text(query)
    tokens = {
        token for token in _query_terms(query) if token not in _QUERY_STOPWORDS
    }
    aliases: set[str] = set()
    behaviors: set[str] = set()
    for phrase, expansions in _SEMANTIC_EXPANSIONS.items():
        if phrase in text:
            aliases.add(phrase)
            aliases.update(expansions)
            behaviors.add(phrase)
    artifacts: set[str] = set()
    for extension, hints in _ARTIFACT_HINTS.items():
        if extension in text:
            artifacts.add(extension)
            artifacts.update(hints)
    for word in (
        "png", "jpeg", "jpg", "pcap", "pcapng", "wav", "mp3", "elf", "exe",
        "apk", "evtx", "dmp", "vmem", "e01", "vmdk", "img", "pdf", "zip",
        "pyc", "wasm", "sol",
    ):
        if re.search(rf"\b{re.escape(word)}\b", text):
            artifacts.add(word)
            artifacts.update(_ARTIFACT_HINTS.get(f".{word}", []))
    words = [term for term in text.split() if term]
    phrases = {
        " ".join(words[index : index + 2])
        for index in range(max(0, len(words) - 1))
    }
    return {
        "text": text,
        "tokens": tokens,
        "aliases": aliases,
        "artifacts": artifacts,
        "behaviors": behaviors,
        "phrases": phrases,
    }


def _doc_profile(doc: dict[str, Any]) -> dict[str, Any]:
    metadata = doc.get("metadata") or {}
    fields = [
        str(doc.get("title") or ""),
        str(doc.get("body") or "")[:12000],
        str(metadata.get("concept") or ""),
        " ".join(str(item) for item in (metadata.get("aliases") or [])),
        " ".join(str(item) for item in (metadata.get("indicators") or [])),
        " ".join(str(item) for item in (metadata.get("tools") or [])),
        " ".join(
            str(item)
            for item in ((metadata.get("when") or {}).get("signals") or [])
        ),
        " ".join(
            str(item.get("description") or "")
            for item in (metadata.get("required_evidence") or [])
            if isinstance(item, dict)
        ),
        " ".join(
            str(item.get("name") or "")
            for item in (metadata.get("tool_details") or [])
            if isinstance(item, dict)
        ),
        " ".join(
            str(item.get("symptom") or "")
            for item in (metadata.get("failure_modes") or [])
            if isinstance(item, dict)
        ),
    ]
    source = str(doc.get("source") or "").replace("\\", "/")
    if source:
        ignored = {
            "root", "home", "knowledge", "playbooks", "imported", "skills",
            "skill.md", "repos", "ingestion", "src",
        }
        origin_parts = [
            part for part in source.split("/")
            if part and part.lower() not in ignored
        ]
        if origin_parts:
            fields.append(" ".join(origin_parts[-3:]))
    text = _normalized_text(" ".join(fields))
    tokens = {
        token for token in _TERM_RE.findall(text) if len(token) > 1
    }
    aliases: set[str] = set()
    behaviors: set[str] = set()
    for phrase, expansions in _SEMANTIC_EXPANSIONS.items():
        if phrase in text:
            aliases.add(phrase)
            aliases.update(expansions)
            behaviors.add(phrase)
    artifacts: set[str] = set()
    for extension, hints in _ARTIFACT_HINTS.items():
        if extension in text:
            artifacts.add(extension)
            artifacts.update(hints)
    for word in (
        "png", "jpeg", "jpg", "pcap", "pcapng", "wav", "mp3", "elf", "exe",
        "apk", "evtx", "dmp", "vmem", "e01", "vmdk", "img", "pdf", "zip",
        "pyc", "wasm", "sol",
    ):
        if re.search(rf"\b{re.escape(word)}\b", text):
            artifacts.add(word)
            artifacts.update(_ARTIFACT_HINTS.get(f".{word}", []))
    words = text.split()
    phrases = {
        " ".join(words[index : index + 2])
        for index in range(max(0, len(words) - 1))
    }
    return {
        "text": text,
        "tokens": tokens,
        "aliases": aliases,
        "artifacts": artifacts,
        "behaviors": behaviors,
        "phrases": phrases,
    }


def _overlap(left: set[str], right: set[str]) -> float:
    return len(left & right) / max(1, len(left))


_FAILURE_STATUSES = {"dead_end", "superseded", "reopened"}
_FAILURE_SCOPE_NOTE = (
    "Failure records are challenge-scoped. A matching failure from another "
    "challenge is advisory only and must not be treated as a universal rule."
)


def _failure_terms(*parts: str) -> set[str]:
    """Distinctive terms used to match a failed approach to a new attempt."""
    tokens: set[str] = set()
    for part in parts:
        for token in _TERM_RE.findall(str(part or "").lower()):
            if len(token) > 2 and token not in _CONCEPT_STOPWORDS:
                tokens.add(token)
    return tokens


def _failure_id(challenge_id: str, technique: str, evidence: str) -> str:
    seed = "|".join(
        _normalized_text(value) for value in (challenge_id, technique, evidence)
    )
    return "FAIL-" + hashlib.sha256(seed.encode("utf-8")).hexdigest()[:16].upper()


def _failure_signature(
    *,
    technique: str,
    why_relevant: str,
    evidence_ruled_out: str,
    challenge_name: str,
    challenge_description: str,
    category: str,
    tools: Iterable[str],
) -> str:
    terms = _failure_terms(
        technique,
        why_relevant,
        evidence_ruled_out,
        challenge_name,
        challenge_description,
        category,
        " ".join(tools),
    )
    return " ".join(sorted(terms))[:8000]


def challenge_conditions_hash(
    challenge: dict[str, Any],
    attachments: Iterable[dict[str, Any]] | None = None,
) -> str:
    """Fingerprint the challenge inputs that make a dead end applicable.

    Only challenge inputs are included: description, category, target, hints,
    and attachment hashes. Solver-produced findings are intentionally excluded;
    otherwise every re-run would look like "new evidence" and no dead end could
    ever be skipped. A changed description, target, hint, or attachment changes
    the fingerprint and permits a retry.
    """
    raw_hints = challenge.get("hints_json") or challenge.get("hints") or []
    if isinstance(raw_hints, str):
        try:
            parsed_hints = json.loads(raw_hints)
        except json.JSONDecodeError:
            parsed_hints = [raw_hints]
    else:
        parsed_hints = raw_hints
    hints = sorted(
        _normalized_text(str(item))
        for item in (parsed_hints if isinstance(parsed_hints, list) else [])
        if str(item).strip()
    )
    attachment_items = sorted(
        json.dumps(
            {
                "name": str(item.get("name") or ""),
                "sha256": str(item.get("sha256") or ""),
                "size": int(item.get("size") or 0),
                "kind": str(item.get("kind") or ""),
            },
            sort_keys=True,
            ensure_ascii=False,
        )
        for item in (attachments or [])
        if isinstance(item, dict)
    )
    payload = {
        "description": _normalized_text(str(challenge.get("description") or "")),
        "category": _normalized_text(str(challenge.get("category") or "")),
        "target": str(challenge.get("target") or "").strip().lower(),
        "hints": hints,
        "attachments": attachment_items,
    }
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()


def _semantic_scores(
    query: dict[str, Any], doc: dict[str, Any]
) -> dict[str, float]:
    return {
        "token": _overlap(query["tokens"], doc["tokens"]),
        "alias": _overlap(query["aliases"], doc["aliases"]),
        "artifact": _overlap(query["artifacts"], doc["artifacts"]),
        "behavior": _overlap(query["behaviors"], doc["behaviors"]),
        "phrase": _overlap(query["phrases"], doc["phrases"]),
    }


def _match_reasons(
    query: dict[str, Any],
    doc: dict[str, Any],
    scores: dict[str, float],
    *,
    category: str = "",
) -> list[str]:
    reasons: list[str] = []
    matched_aliases = sorted(query["aliases"] & doc["aliases"])[:4]
    matched_artifacts = sorted(query["artifacts"] & doc["artifacts"])[:4]
    matched_behaviors = sorted(query["behaviors"] & doc["behaviors"])[:3]
    matched_tokens = sorted(
        (query["tokens"] & doc["tokens"]),
        key=lambda token: (len(token), token),
        reverse=True,
    )[:5]
    matched_tokens = [token for token in matched_tokens if token not in _QUERY_STOPWORDS]
    if matched_artifacts:
        reasons.append("artifact: " + ", ".join(matched_artifacts))
    if matched_behaviors:
        reasons.append("behavior: " + ", ".join(matched_behaviors))
    if matched_aliases:
        reasons.append("alias/concept: " + ", ".join(matched_aliases))
    if matched_tokens:
        reasons.append("terms: " + ", ".join(matched_tokens))
    if category and str(doc.get("category") or "") == category:
        reasons.append(f"category: {category}")
    return reasons


def _query_terms(query: str) -> set[str]:
    return {
        term
        for term in _TERM_RE.findall((query or "").lower())
        if len(term) > 1
    }


def _expanded_fts_query(query: str, *, semantic: bool = False) -> str:
    """FTS query with conservative synonyms and optional semantic expansions."""
    terms = list(_query_terms(query))
    phrases: list[str] = []
    for term in terms[:20]:
        phrases.append(f'"{term}"')
        for synonym in _QUERY_SYNONYMS.get(term, [])[:2]:
            quoted = f'"{synonym}"'
            if quoted not in phrases:
                phrases.append(quoted)
    if semantic:
        profile = _query_profile(query)
        expansions = [
            term
            for term in sorted(
                profile["aliases"] | profile["artifacts"] | profile["behaviors"],
                key=len,
                reverse=True,
            )
            if len(term) > 2
        ]
        for expansion in expansions[:10]:
            quoted = f'"{expansion}"'
            if quoted not in phrases:
                phrases.append(quoted)
    return " OR ".join(phrases)


def _doc_search_tokens(doc: dict[str, Any]) -> set[str]:
    metadata = doc.get("metadata") or {}
    parts = [
        str(doc.get("title") or ""),
        str(doc.get("body") or "")[:12000],
        str(metadata.get("concept") or ""),
        " ".join(str(item) for item in (metadata.get("indicators") or [])),
        " ".join(str(item) for item in (metadata.get("tools") or [])),
        " ".join(str(item) for item in ((metadata.get("when") or {}).get("signals") or [])),
        " ".join(str(item) for item in (metadata.get("prerequisites") or [])),
    ]
    return {
        token
        for token in _TERM_RE.findall(" ".join(parts).lower())
        if len(token) > 1
    }


_QUERY_STOPWORDS = {
    "ctf", "challenge", "writeup", "write", "up", "the", "and", "for", "with",
    "from", "that", "this", "into", "using", "use", "used", "can", "will",
    "your", "you", "are", "was", "were", "has", "have", "had", "not", "but",
    "its", "our", "their", "them", "they", "all", "any", "one", "two", "flag",
}


def _query_variants(query: str, extra: Iterable[str] | None = None) -> list[str]:
    """Generate a few cheap lexical views of the same challenge description."""
    variants: list[str] = []
    def add(value: str) -> None:
        value = " ".join((value or "").split())
        if value and value.lower() not in {item.lower() for item in variants}:
            variants.append(value[:1200])
    add(query)
    for item in extra or []:
        add(str(item))
    terms = [term for term in _query_terms(query) if term not in _QUERY_STOPWORDS]
    if terms:
        add(" ".join(terms[:10]))
        add(" ".join(terms[:5]))
    profile = _query_profile(query)
    expanded = [
        term
        for term in sorted(
            profile["aliases"] | profile["artifacts"] | profile["behaviors"],
            key=len,
            reverse=True,
        )[:10]
        if len(term) > 2
    ]
    if expanded:
        add(" ".join(expanded))
    return variants[:5]


def _rrf_fuse(
    result_sets: list[tuple[str, list[dict[str, Any]], float]],
    *,
    limit: int,
) -> list[dict[str, Any]]:
    """Weighted Reciprocal Rank Fusion with provenance and deduplication."""
    fused: dict[str, dict[str, Any]] = {}
    for query, docs, weight in result_sets:
        for rank, doc in enumerate(docs, start=1):
            doc_id = str(doc.get("doc_id") or "")
            if not doc_id:
                continue
            entry = fused.setdefault(
                doc_id,
                {
                    **doc,
                    "rrf_score": 0.0,
                    "matched_queries": [],
                    "best_relevance_score": 0.0,
                },
            )
            entry["rrf_score"] += weight / (60.0 + rank)
            entry["best_relevance_score"] = max(
                float(entry.get("best_relevance_score") or 0.0),
                float(doc.get("relevance_score") or 0.0),
            )
            if query not in entry["matched_queries"]:
                entry["matched_queries"].append(query)
    ranked = sorted(
        fused.values(),
        key=lambda item: (
            float(item.get("rrf_score") or 0.0),
            float(item.get("best_relevance_score") or 0.0),
        ),
        reverse=True,
    )[:limit]
    for item in ranked:
        metadata = item.get("metadata") or {}
        reasons = list(item.get("match_reasons") or [])
        if len(item.get("matched_queries") or []) > 1:
            reasons.append("matched multiple query views")
        if metadata.get("validation_status") in {"verified", "partially_verified"}:
            reasons.append(f"validation={metadata.get('validation_status')}")
        if int(item.get("attempt_successes") or 0) > 0:
            reasons.append(f"challenge successes={item.get('attempt_successes')}")
        elif int(metadata.get("success_count") or 0) > 0:
            reasons.append(f"prior successes={metadata.get('success_count')}")
        if not any(reason.startswith("category:") for reason in reasons):
            reasons.append(f"category: {item.get('category') or 'unknown'}")
        item["match_reasons"] = list(dict.fromkeys(reasons))
        item["match_explanation"] = "; ".join(item["match_reasons"])
        item["rrf_score"] = round(float(item.get("rrf_score") or 0.0), 6)
        item.pop("_fts_rank", None)
    return ranked


def _hybrid_rank(
    docs: list[dict[str, Any]],
    query: str,
    *,
    limit: int,
) -> list[dict[str, Any]]:
    """Rerank FTS candidates with lexical, alias, artifact, and quality signals."""
    query_profile = _query_profile(query)
    query_terms = query_profile["tokens"]
    if not query_terms or not docs:
        return docs[:limit]
    phrase = " ".join((query or "").lower().split())
    now = datetime.now(timezone.utc)
    scored: list[tuple[float, dict[str, Any], list[str]]] = []
    denominator = max(1, len(docs) - 1)
    for index, doc in enumerate(docs):
        doc_profile = _doc_profile(doc)
        scores = _semantic_scores(query_profile, doc_profile)
        title_tokens = set(_TERM_RE.findall(str(doc.get("title") or "").lower()))
        title_overlap = (
            len(query_terms & title_tokens) / max(1, len(query_terms))
            if title_tokens
            else 0.0
        )
        body_lower = str(doc.get("body") or "").lower()
        phrase_bonus = 1.0 if phrase and phrase in body_lower else 0.0
        fts_score = 0.5
        if doc.get("_fts_rank") is not None:
            # Preserve the BM25 ordering while allowing semantic/quality boosts
            # to move candidates within the top window.
            fts_score = 1.0 - 0.5 * (index / denominator)
        meta = doc.get("metadata") or {}
        validation = str(meta.get("validation_status") or "unverified")
        validation_bonus = (
            0.12 if validation == "verified"
            else 0.07 if validation == "partially_verified"
            else 0.0
        )
        recency_bonus = 0.0
        updated = str(doc.get("updated_at") or "")
        if updated:
            try:
                age_days = (now - datetime.fromisoformat(updated.replace("Z", "+00:00"))).days
                if age_days <= 90:
                    recency_bonus = 0.02
                elif age_days <= 365:
                    recency_bonus = 0.01
            except ValueError:
                pass
        success_bonus = min(0.03, 0.006 * int(meta.get("success_count") or 0))
        attempt_bonus = float(doc.get("_attempt_bonus") or 0.0)
        title_norm = _normalized_text(str(doc.get("title") or ""))
        kind = str(doc.get("kind") or "")
        kind_bonus = 0.04 if kind in {"playbook", "skill"} else 0.0
        boilerplate_penalty = 0.0
        if title_norm in _GENERIC_TOC_TITLES:
            boilerplate_penalty = 0.30
        elif title_norm in _GENERIC_SECTION_TITLES:
            boilerplate_penalty = 0.04
        if _body_is_link_heavy(str(doc.get("body") or "")):
            boilerplate_penalty = max(boilerplate_penalty, 0.22)
        reasons = _match_reasons(
            query_profile,
            doc_profile,
            scores,
            category=str(doc.get("category") or ""),
        )
        if validation in {"verified", "partially_verified"}:
            reasons.append(f"validation={validation}")
        if int(meta.get("success_count") or 0) > 0:
            reasons.append(f"successes={int(meta.get('success_count') or 0)}")
        if boilerplate_penalty >= 0.15:
            reasons.append("boilerplate_penalty")
        score = (
            0.40 * fts_score
            + 0.20 * scores["token"]
            + 0.15 * scores["alias"]
            + 0.10 * scores["artifact"]
            + 0.05 * scores["behavior"]
            + 0.05 * title_overlap
            + 0.05 * phrase_bonus
            + validation_bonus
            + recency_bonus
            + success_bonus
            + attempt_bonus
            + kind_bonus
            - boilerplate_penalty
        )
        scored.append((score, doc, reasons))
    scored.sort(
        key=lambda item: (item[0], str(item[1].get("updated_at") or "")), reverse=True
    )
    ranked: list[dict[str, Any]] = []
    for score, doc, reasons in scored[:limit]:
        doc = dict(doc)
        doc.pop("_fts_rank", None)
        doc["relevance_score"] = round(score, 4)
        doc["match_reasons"] = reasons
        doc["match_explanation"] = "; ".join(reasons)
        ranked.append(doc)
    return ranked


def _dedupe_search_results(
    docs: list[dict[str, Any]], *, limit: int
) -> list[dict[str, Any]]:
    deduped: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    seen_titles: set[str] = set()
    seen_bodies: set[str] = set()
    for doc in docs:
        doc_id = str(doc.get("doc_id") or "")
        if doc_id in seen_ids:
            continue
        title_key = _normalized_text(str(doc.get("title") or ""))
        generic_title = (
            title_key in _GENERIC_TOC_TITLES
            or title_key in _GENERIC_SECTION_TITLES
        )
        if title_key and not generic_title and title_key in seen_titles:
            continue
        body_key = _normalized_text(str(doc.get("body") or "")[:600])
        if body_key and body_key in seen_bodies:
            continue
        seen_ids.add(doc_id)
        if title_key and not generic_title:
            seen_titles.add(title_key)
        if body_key:
            seen_bodies.add(body_key)
        deduped.append(doc)
        if len(deduped) >= limit:
            break
    return deduped or docs[:limit]


def _version_hash(playbook: dict[str, Any]) -> str:
    payload = dict(playbook)
    payload.pop("updated_at", None)
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()


def _resolve_dead_end_from_records(
    records: Iterable[dict[str, Any]],
    *,
    challenge_id: str,
    technique_id: str,
    technique_title: str = "",
    conditions_hash: str = "",
    description: str = "",
    resume: bool = False,
) -> dict[str, Any]:
    """Apply exact technique and challenge-condition matching to records."""
    challenge_id = str(challenge_id or "").strip()
    technique_id = str(technique_id or "").strip()
    technique_title = str(technique_title or "").strip()
    conditions_hash = str(conditions_hash or "").strip()
    if not challenge_id or not (technique_id or technique_title):
        return {
            "action": "none",
            "reason": "missing challenge or technique identity",
            "matches": [],
        }
    wanted_title = _normalized_text(technique_title)
    exact: list[dict[str, Any]] = []
    for record in records:
        if str(record.get("challenge_id") or "") != challenge_id:
            continue
        if str(record.get("status") or "dead_end") != "dead_end":
            continue
        record_title = _normalized_text(str(record.get("technique") or ""))
        if (
            (technique_id and str(record.get("technique_id") or "") == technique_id)
            or (technique_id and str(record.get("playbook_id") or "") == technique_id)
            or (wanted_title and record_title == wanted_title)
        ):
            exact.append(record)
    if not exact:
        return {
            "action": "none",
            "reason": "no same-challenge dead end for this technique",
            "conditions_hash": conditions_hash,
            "matches": [],
        }
    if resume:
        return {
            "action": "retry",
            "reason": (
                "resume_failed_techniques is enabled; the recorded dead end "
                "is advisory for this run."
            ),
            "conditions_hash": conditions_hash,
            "matches": exact,
        }
    matching = [
        record
        for record in exact
        if conditions_hash
        and str(record.get("conditions_hash") or "")
        and str(record.get("conditions_hash")) == conditions_hash
    ]
    changed = [
        record
        for record in exact
        if conditions_hash
        and str(record.get("conditions_hash") or "")
        and str(record.get("conditions_hash")) != conditions_hash
    ]
    legacy = [
        record
        for record in exact
        if not str(record.get("conditions_hash") or "")
    ]
    unknown = [
        record
        for record in exact
        if not conditions_hash
        and str(record.get("conditions_hash") or "")
    ]
    if matching:
        record = matching[0]
        evidence = str(record.get("evidence_ruled_out") or "").strip()
        reason = (
            "Recorded dead end on this challenge under the same conditions: "
            f"{record.get('technique')} was ruled out. {evidence[:300]}"
        )
        if record.get("next_approach"):
            reason += (
                f" Next approach tried: {str(record['next_approach'])[:200]}"
            )
        return {
            "action": "skip",
            "reason": reason,
            "failure_id": str(record.get("failure_id") or ""),
            "evidence": evidence,
            "conditions_hash": conditions_hash,
            "matches": matching,
        }
    if changed:
        record = changed[0]
        return {
            "action": "retry",
            "reason": (
                "Challenge conditions changed since the recorded dead end; "
                "retry is allowed."
            ),
            "failure_id": str(record.get("failure_id") or ""),
            "evidence": str(record.get("evidence_ruled_out") or ""),
            "conditions_hash": conditions_hash,
            "matches": changed,
        }
    if unknown:
        record = unknown[0]
        return {
            "action": "retry",
            "reason": (
                "Current challenge conditions fingerprint is unavailable; "
                "the recorded dead end is not applied."
            ),
            "failure_id": str(record.get("failure_id") or ""),
            "conditions_hash": conditions_hash,
            "matches": unknown,
        }
    current_desc = _normalized_text(str(description or ""))
    for record in legacy:
        record_desc = _normalized_text(
            str(record.get("challenge_description") or "")
        )
        if not record_desc or (current_desc and record_desc == current_desc):
            evidence = str(record.get("evidence_ruled_out") or "").strip()
            return {
                "action": "skip",
                "reason": (
                    "Legacy dead-end record matches the same challenge "
                    f"description: {record.get('technique')} was ruled out. "
                    f"{evidence[:300]}"
                ),
                "failure_id": str(record.get("failure_id") or ""),
                "evidence": evidence,
                "conditions_hash": conditions_hash,
                "matches": [record],
            }
    if legacy:
        return {
            "action": "retry",
            "reason": (
                "Legacy dead-end record lacks a conditions fingerprint and "
                "the challenge description changed; retry is allowed."
            ),
            "conditions_hash": conditions_hash,
            "matches": legacy,
        }
    return {
        "action": "none",
        "reason": "no applicable same-challenge dead end",
        "conditions_hash": conditions_hash,
        "matches": [],
    }


class PlaybookStore:
    """SQLite-backed playbook/write-up store and FTS5 search."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.db_path = settings.data_dir / "knowledge.db"
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._fts = False
        self._init()

    def _connect(self) -> sqlite3.Connection:
        # The knowledge DB is written from background solve threads and from
        # interactive tool calls at the same time. Mirror the main database's
        # concurrency settings so a busy writer waits instead of raising
        # "database is locked" into a swallowed log line.
        conn = sqlite3.connect(self.db_path, timeout=30)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA busy_timeout = 30000")
        conn.execute("PRAGMA journal_mode = WAL")
        conn.execute("PRAGMA synchronous = NORMAL")
        conn.execute("PRAGMA cache_size = -65536")
        conn.execute("PRAGMA temp_store = MEMORY")
        try:
            conn.execute("PRAGMA mmap_size = 268435456")
        except sqlite3.OperationalError:
            pass
        return conn

    def _init(self) -> None:
        key = str(self.db_path.resolve())
        stamp = _db_stamp(self.db_path)
        with _INIT_LOCK:
            cached = _INITIALIZED_DBS.get(key)
        if cached is not None and self.db_path.is_file() and cached[1] == stamp:
            self._fts = bool(cached[0])
            return
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS documents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    doc_id TEXT UNIQUE NOT NULL,
                    kind TEXT NOT NULL,
                    title TEXT NOT NULL DEFAULT '',
                    category TEXT NOT NULL DEFAULT '',
                    source TEXT NOT NULL DEFAULT '',
                    body TEXT NOT NULL DEFAULT '',
                    metadata_json TEXT NOT NULL DEFAULT '{}',
                    updated_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS outcomes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    playbook_id TEXT NOT NULL,
                    step_id TEXT NOT NULL DEFAULT '',
                    challenge_id TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL,
                    notes TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS technique_index (
                    technique_id TEXT PRIMARY KEY,
                    playbook_id TEXT UNIQUE NOT NULL,
                    name TEXT NOT NULL DEFAULT '',
                    category TEXT NOT NULL DEFAULT '',
                    subcategory TEXT NOT NULL DEFAULT '',
                    fingerprint TEXT NOT NULL DEFAULT '',
                    concept_signature TEXT NOT NULL DEFAULT '',
                    source_repository TEXT NOT NULL DEFAULT '',
                    source_urls TEXT NOT NULL DEFAULT '[]',
                    validation_status TEXT NOT NULL DEFAULT 'unverified',
                    updated_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS technique_fingerprint_idx "
                "ON technique_index(fingerprint)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS technique_category_idx "
                "ON technique_index(category)"
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS technique_relations (
                    source_playbook TEXT NOT NULL,
                    target_playbook TEXT NOT NULL,
                    relation TEXT NOT NULL DEFAULT 'related',
                    reason TEXT NOT NULL DEFAULT '',
                    confidence REAL NOT NULL DEFAULT 0.5,
                    automatic INTEGER NOT NULL DEFAULT 0,
                    created_at TEXT NOT NULL,
                    PRIMARY KEY (source_playbook, target_playbook, relation)
                )
                """
            )
            relation_columns = {
                row[1] for row in conn.execute("PRAGMA table_info(technique_relations)")
            }
            if "automatic" not in relation_columns:
                conn.execute(
                    "ALTER TABLE technique_relations "
                    "ADD COLUMN automatic INTEGER NOT NULL DEFAULT 0"
                )
                conn.execute(
                    "UPDATE technique_relations SET automatic = 1 "
                    "WHERE relation = 'related' AND reason LIKE 'shared terms:%'"
                )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS technique_relation_target_idx "
                "ON technique_relations(target_playbook)"
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS attempt_feedback (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    challenge_id TEXT NOT NULL DEFAULT '',
                    run_id TEXT NOT NULL DEFAULT '',
                    technique_id TEXT NOT NULL DEFAULT '',
                    playbook_id TEXT NOT NULL DEFAULT '',
                    category TEXT NOT NULL DEFAULT '',
                    subcategory TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL DEFAULT 'unknown',
                    success INTEGER NOT NULL DEFAULT 0,
                    flag_verified INTEGER NOT NULL DEFAULT 0,
                    duration_ms INTEGER NOT NULL DEFAULT 0,
                    attempts INTEGER NOT NULL DEFAULT 1,
                    tools_json TEXT NOT NULL DEFAULT '[]',
                    retrieved_json TEXT NOT NULL DEFAULT '[]',
                    evidence TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS attempt_technique_idx "
                "ON attempt_feedback(technique_id)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS attempt_challenge_idx "
                "ON attempt_feedback(challenge_id)"
            )
            # Failed approaches are deliberately stored outside documents and
            # technique_index. They are challenge-scoped evidence of a dead
            # end, never a reusable technique and never a global verdict.
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS failure_records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    failure_id TEXT UNIQUE NOT NULL,
                    challenge_id TEXT NOT NULL,
                    challenge_name TEXT NOT NULL DEFAULT '',
                    challenge_category TEXT NOT NULL DEFAULT '',
                    challenge_description TEXT NOT NULL DEFAULT '',
                    technique TEXT NOT NULL,
                    technique_id TEXT NOT NULL DEFAULT '',
                    playbook_id TEXT NOT NULL DEFAULT '',
                    why_relevant TEXT NOT NULL DEFAULT '',
                    evidence_ruled_out TEXT NOT NULL,
                    tools_json TEXT NOT NULL DEFAULT '[]',
                    next_approach TEXT NOT NULL DEFAULT '',
                    scope TEXT NOT NULL DEFAULT 'challenge',
                    status TEXT NOT NULL DEFAULT 'dead_end',
                    signature TEXT NOT NULL DEFAULT '',
                    conditions_hash TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            failure_columns = {
                row[1]
                for row in conn.execute("PRAGMA table_info(failure_records)")
            }
            if "conditions_hash" not in failure_columns:
                conn.execute(
                    "ALTER TABLE failure_records "
                    "ADD COLUMN conditions_hash TEXT NOT NULL DEFAULT ''"
                )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS failure_challenge_idx "
                "ON failure_records(challenge_id, status)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS failure_technique_idx "
                "ON failure_records(technique_id, status)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS failure_signature_idx "
                "ON failure_records(signature)"
            )
            try:
                conn.execute(
                    "CREATE VIRTUAL TABLE IF NOT EXISTS documents_fts "
                    "USING fts5(title, body, category)"
                )
                self._fts = True
            except sqlite3.OperationalError:
                self._fts = False
            conn.execute(
                "CREATE INDEX IF NOT EXISTS documents_kind_idx ON documents(kind, category)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS documents_source_idx ON documents(source)"
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS writeup_registry (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    url_key TEXT NOT NULL DEFAULT '',
                    url TEXT NOT NULL DEFAULT '',
                    content_hash TEXT NOT NULL,
                    title_key TEXT NOT NULL DEFAULT '',
                    title TEXT NOT NULL DEFAULT '',
                    category TEXT NOT NULL DEFAULT '',
                    source TEXT NOT NULL DEFAULT '',
                    doc_prefix TEXT NOT NULL DEFAULT '',
                    chunks INTEGER NOT NULL DEFAULT 0,
                    event_id TEXT NOT NULL DEFAULT '',
                    job_id TEXT NOT NULL DEFAULT '',
                    duplicate_of TEXT NOT NULL DEFAULT '',
                    metadata_json TEXT NOT NULL DEFAULT '{}',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            registry_columns = {
                row[1] for row in conn.execute("PRAGMA table_info(writeup_registry)")
            }
            if "duplicate_of" not in registry_columns:
                conn.execute(
                    "ALTER TABLE writeup_registry "
                    "ADD COLUMN duplicate_of TEXT NOT NULL DEFAULT ''"
                )
            conn.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS writeup_registry_url_key "
                "ON writeup_registry(url_key) WHERE url_key != ''"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS writeup_registry_hash_idx "
                "ON writeup_registry(content_hash)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS writeup_registry_title_idx "
                "ON writeup_registry(title_key)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS writeup_registry_source_idx "
                "ON writeup_registry(source)"
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS ingest_jobs (
                    job_id TEXT PRIMARY KEY,
                    tool TEXT NOT NULL,
                    kind TEXT NOT NULL DEFAULT '',
                    owner TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL DEFAULT 'running',
                    params_json TEXT NOT NULL DEFAULT '{}',
                    progress_json TEXT NOT NULL DEFAULT '{}',
                    total INTEGER NOT NULL DEFAULT 0,
                    processed INTEGER NOT NULL DEFAULT 0,
                    ingested INTEGER NOT NULL DEFAULT 0,
                    skipped INTEGER NOT NULL DEFAULT 0,
                    failed INTEGER NOT NULL DEFAULT 0,
                    error TEXT NOT NULL DEFAULT '',
                    started_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    finished_at TEXT NOT NULL DEFAULT ''
                )
                """
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS ingest_jobs_status_idx "
                "ON ingest_jobs(status, updated_at)"
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS knowledge_meta (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL DEFAULT ''
                )
                """
            )
            auto_backfill = self._claim_registry_backfill(conn)
        with _INIT_LOCK:
            _INITIALIZED_DBS[key] = (bool(self._fts), _db_stamp(self.db_path))
        if auto_backfill:
            self._launch_registry_backfill()

    def _meta_get(self, key: str, default: str = "") -> str:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT value FROM knowledge_meta WHERE key = ?", (key,)
            ).fetchone()
        return str(row[0]) if row else default

    def _meta_set(self, key: str, value: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO knowledge_meta(key, value) VALUES(?, ?) "
                "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                (key, value),
            )

    @staticmethod
    def _meta_age_seconds(value: str) -> float:
        parts = str(value or "").split("|", 2)
        if len(parts) < 2:
            return float("inf")
        try:
            stamp = datetime.fromisoformat(parts[1])
            if stamp.tzinfo is None:
                stamp = stamp.replace(tzinfo=timezone.utc)
            return (datetime.now(timezone.utc) - stamp).total_seconds()
        except ValueError:
            return float("inf")

    def _claim_registry_backfill(self, conn: sqlite3.Connection) -> bool:
        """Atomically claim the one-time registry backfill for an empty registry."""
        toggle = os.environ.get("CTF_HUNTER_AUTO_REGISTRY_BACKFILL", "1").strip().lower()
        if toggle in {"0", "false", "no", "off"}:
            return False
        try:
            if conn.execute("SELECT COUNT(*) FROM writeup_registry").fetchone()[0]:
                return False
            if not conn.execute(
                "SELECT 1 FROM documents WHERE kind = 'writeup' LIMIT 1"
            ).fetchone():
                return False
        except sqlite3.OperationalError:
            return False
        key = "writeup_registry_backfill"
        claim = f"running|{_now()}|{process_owner()}"
        row = conn.execute("SELECT value FROM knowledge_meta WHERE key = ?", (key,)).fetchone()
        if row is None:
            conn.execute(
                "INSERT OR IGNORE INTO knowledge_meta(key, value) VALUES(?, ?)",
                (key, claim),
            )
            current = conn.execute(
                "SELECT value FROM knowledge_meta WHERE key = ?", (key,)
            ).fetchone()
            return bool(current and current[0] == claim)
        value = str(row[0] or "")
        if value.startswith("done|"):
            return False
        if value.startswith("running|") and self._meta_age_seconds(value) < 7200:
            return False
        if value.startswith("failed|") and self._meta_age_seconds(value) < 3600:
            return False
        cursor = conn.execute(
            "UPDATE knowledge_meta SET value = ? WHERE key = ? AND value = ?",
            (claim, key, value),
        )
        return cursor.rowcount == 1

    def maybe_autobackfill_registry(self) -> bool:
        """Schedule the backfill if the current state allows it; returns claimed."""
        with self._connect() as conn:
            claimed = self._claim_registry_backfill(conn)
        if claimed:
            self._launch_registry_backfill()
        return claimed

    def _launch_registry_backfill(self) -> None:
        thread = threading.Thread(
            target=self._registry_backfill_worker,
            name="ctf-hunter-registry-backfill",
            daemon=True,
        )
        thread.start()

    def _registry_backfill_worker(self) -> None:
        key = "writeup_registry_backfill"
        job_id = ""
        try:
            job_id = self.start_ingest_job(
                "auto_backfill_writeup_registry",
                kind="registry_backfill",
                params={"auto": True},
            )
            result = self.rebuild_writeup_registry()
            self.finish_ingest_job(
                job_id,
                "completed",
                total=int(result.get("sources", 0) or 0),
                processed=int(result.get("documents_scanned", 0) or 0),
                ingested=int(result.get("registered", 0) or 0),
                skipped=int(result.get("updated", 0) or 0),
            )
            self._meta_set(
                key,
                "done|" + _now() + "|" + json.dumps({
                    "sources": result.get("sources", 0),
                    "registered": result.get("registered", 0),
                    "updated": result.get("updated", 0),
                }),
            )
        except Exception as exc:  # noqa: BLE001 - background job must not crash the server
            LOG.warning("auto write-up registry backfill failed: %s", exc)
            try:
                if job_id:
                    self.finish_ingest_job(
                        job_id, "failed", failed=1, error=str(exc)[:500]
                    )
                self._meta_set(key, "failed|" + _now() + "|" + str(exc)[:200])
            except Exception:  # noqa: BLE001
                pass

    # ------------------------------------------------------------- documents
    def _upsert_technique_index(
        self, conn: sqlite3.Connection, metadata: dict[str, Any]
    ) -> None:
        if not isinstance(metadata, dict) or not metadata.get("technique_id"):
            return
        technique_id = str(metadata["technique_id"])
        playbook_id = str(metadata.get("id") or "")
        if not TECHNIQUE_ID_RE.fullmatch(technique_id) or not playbook_id:
            return
        conn.execute(
            "DELETE FROM technique_index WHERE playbook_id = ? OR technique_id = ?",
            (playbook_id, technique_id),
        )
        conn.execute(
            """
            INSERT INTO technique_index
                (technique_id, playbook_id, name, category, subcategory,
                 fingerprint, concept_signature, source_repository, source_urls,
                 validation_status, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                technique_id,
                playbook_id,
                str(metadata.get("name") or ""),
                str(metadata.get("category") or ""),
                str(metadata.get("subcategory") or ""),
                playbook_fingerprint(metadata),
                concept_signature(metadata),
                str(metadata.get("source_repository") or ""),
                json.dumps(_as_list(metadata.get("source_urls")), ensure_ascii=False),
                str(metadata.get("validation_status") or "unverified"),
                str(metadata.get("updated_at") or _now()),
            ),
        )

    def _upsert(
        self,
        *,
        doc_id: str,
        kind: str,
        title: str,
        category: str,
        source: str,
        body: str,
        metadata: dict[str, Any],
    ) -> None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT id FROM documents WHERE doc_id = ?", (doc_id,)
            ).fetchone()
            if row:
                row_id = row["id"]
                conn.execute(
                    """
                    UPDATE documents
                    SET kind = ?, title = ?, category = ?, source = ?, body = ?,
                        metadata_json = ?, updated_at = ?
                    WHERE id = ?
                    """,
                    (
                        kind,
                        title,
                        category,
                        source,
                        body,
                        json.dumps(metadata, ensure_ascii=False),
                        _now(),
                        row_id,
                    ),
                )
                if self._fts:
                    conn.execute("DELETE FROM documents_fts WHERE rowid = ?", (row_id,))
            else:
                cursor = conn.execute(
                    """
                    INSERT INTO documents
                        (doc_id, kind, title, category, source, body, metadata_json, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        doc_id,
                        kind,
                        title,
                        category,
                        source,
                        body,
                        json.dumps(metadata, ensure_ascii=False),
                        _now(),
                    ),
                )
                row_id = int(cursor.lastrowid)
            if self._fts:
                conn.execute(
                    "INSERT INTO documents_fts(rowid, title, body, category) VALUES (?, ?, ?, ?)",
                    (row_id, title, body, category),
                )
            if kind == "playbook":
                self._upsert_technique_index(conn, metadata)

    def _row_to_doc(self, row: sqlite3.Row, include_body: bool = True) -> dict[str, Any]:
        try:
            metadata = json.loads(row["metadata_json"])
        except (TypeError, json.JSONDecodeError):
            metadata = {}
        doc = {
            "doc_id": row["doc_id"],
            "kind": row["kind"],
            "title": row["title"],
            "category": row["category"],
            "source": row["source"],
            "updated_at": row["updated_at"],
            "metadata": metadata,
        }
        if include_body:
            doc["body"] = row["body"]
        return doc

    # ------------------------------------------------------------- playbooks
    def _stored_playbook_path(self, playbook_id: str) -> Path | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT source FROM documents WHERE doc_id = ?",
                (f"playbook:{playbook_id}",),
            ).fetchone()
        if row and row["source"]:
            candidate = Path(row["source"])
            if candidate.is_file():
                return candidate
        directory = self.settings.knowledge_dir / "playbooks"
        if directory.is_dir():
            for candidate in directory.rglob(f"{playbook_id}.json"):
                return candidate
        return None

    def _history_dir(self, playbook_id: str) -> Path:
        return self.settings.data_dir / "history" / "playbooks" / playbook_id

    def _snapshot_playbook(self, playbook: dict[str, Any]) -> Path | None:
        """Keep a bounded JSON revision history outside the indexed tree."""
        playbook_id = str(playbook.get("id") or "")
        if not playbook_id:
            return None
        directory = self._history_dir(playbook_id)
        directory.mkdir(parents=True, exist_ok=True)
        digest = _version_hash(playbook)
        if any(path.name.endswith(f"-{digest[:12]}.json") for path in directory.glob("*.json")):
            return None
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        destination = directory / f"{stamp}-{digest[:12]}.json"
        destination.write_text(
            json.dumps(playbook, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        versions = sorted(directory.glob("*.json"))
        for old in versions[:-20]:
            old.unlink(missing_ok=True)
        return destination

    def list_playbook_versions(
        self, playbook_id: str, *, limit: int = 20
    ) -> list[dict[str, Any]]:
        directory = self._history_dir(playbook_id)
        if not directory.is_dir():
            return []
        versions: list[dict[str, Any]] = []
        for path in sorted(directory.glob("*.json"), reverse=True)[: max(1, min(limit, 100))]:
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            versions.append(
                {
                    "version": path.name,
                    "name": data.get("name", ""),
                    "validation_status": data.get("validation_status", "unverified"),
                    "steps": len(data.get("steps") or data.get("phases") or []),
                    "created_at": data.get("created_at", ""),
                    "updated_at": data.get("updated_at", ""),
                    "path": str(path),
                }
            )
        return versions

    def restore_playbook_version(
        self,
        playbook_id: str,
        version: str,
        *,
        confirm: bool = False,
    ) -> dict[str, Any]:
        if not confirm:
            raise PlaybookError("confirm=true is required to restore a playbook version")
        directory = self._history_dir(playbook_id)
        matches = [
            path
            for path in directory.glob("*.json")
            if path.name == version or path.stem.startswith(version)
        ] if directory.is_dir() else []
        if not matches:
            raise PlaybookError(f"playbook version not found: {version}")
        source = sorted(matches)[-1]
        data = json.loads(source.read_text(encoding="utf-8"))
        data["id"] = playbook_id
        current_path = self._stored_playbook_path(playbook_id)
        restored = self.save_playbook(data, path=current_path)
        return {
            "ok": True,
            "playbook_id": playbook_id,
            "restored_from": source.name,
            "playbook": restored,
        }

    def list_pending_reviews(self, *, limit: int = 50) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT doc_id, title, metadata_json FROM documents WHERE kind = 'playbook'"
            ).fetchall()
        reviews: list[dict[str, Any]] = []
        for row in rows:
            try:
                playbook = json.loads(row["metadata_json"])
            except (TypeError, json.JSONDecodeError):
                continue
            pending = playbook.get("pending_review") or []
            if not pending:
                continue
            reviews.append(
                {
                    "playbook_id": playbook.get("id", ""),
                    "technique_id": playbook.get("technique_id", ""),
                    "name": playbook.get("name", row["title"]),
                    "validation_status": playbook.get("validation_status", "unverified"),
                    "pending": pending,
                }
            )
            if len(reviews) >= max(1, min(limit, 200)):
                break
        return reviews

    def resolve_pending_review(
        self,
        playbook_id: str,
        *,
        index: int = 0,
        action: str = "acknowledge",
        notes: str = "",
    ) -> dict[str, Any]:
        playbook = self.get_playbook(playbook_id)
        if not playbook:
            raise PlaybookError(f"playbook not found: {playbook_id}")
        pending = list(playbook.get("pending_review") or [])
        if index < 0 or index >= len(pending):
            raise PlaybookError(f"pending review index out of range: {index}")
        entry = pending[index]
        action = (action or "acknowledge").strip().lower()
        if action not in {"acknowledge", "dismiss", "apply"}:
            raise PlaybookError("action must be acknowledge, dismiss, or apply")
        if action == "apply":
            incoming_steps = entry.get("incoming_steps") or []
            if not incoming_steps:
                raise PlaybookError("pending review has no incoming steps to apply")
            steps = list(playbook.get("steps") or [])
            seen = {_step_identity(step) for step in steps}
            used_ids = {str(step.get("id") or "") for step in steps}
            for raw in incoming_steps:
                if not isinstance(raw, dict):
                    continue
                key = _step_identity(raw)
                if key in seen:
                    continue
                step = dict(raw)
                base_id = _slug(str(step.get("id") or step.get("title") or "step"))
                step_id = base_id
                suffix = 2
                while step_id in used_ids:
                    step_id = f"{base_id}-{suffix}"
                    suffix += 1
                step["id"] = step_id
                used_ids.add(step_id)
                seen.add(key)
                steps.append(step)
            playbook["steps"] = steps
            urls = list(playbook.get("source_urls") or [])
            for url in (entry.get("incoming_source") or {}).get("source_urls") or []:
                if url and url not in urls:
                    urls.append(url)
            playbook["source_urls"] = urls
            playbook.setdefault("source", {})["source_urls"] = urls
        pending.pop(index)
        playbook["pending_review"] = pending
        note = f"Pending review {action}: {notes.strip()}".strip()
        playbook["validation_notes"] = (
            f"{playbook.get('validation_notes', '')} {note}".strip()
        )
        saved = self.save_playbook(playbook)
        return {
            "ok": True,
            "playbook_id": saved["id"],
            "action": action,
            "remaining": len(saved.get("pending_review") or []),
            "validation_notes": saved.get("validation_notes", ""),
        }

    def save_playbook(
        self, data: dict[str, Any], *, path: str | Path | None = None
    ) -> dict[str, Any]:
        playbook = normalize_playbook(data)
        existing = self.get_playbook(playbook["id"])
        if existing:
            playbook["created_at"] = str(existing.get("created_at") or playbook["created_at"])
            playbook["technique_id"] = str(
                existing.get("technique_id") or playbook["technique_id"]
            )
            if (
                str(existing.get("validation_status") or "") == "verified"
                and playbook.get("validation_status") != "verified"
            ):
                playbook["validation_status"] = "verified"
                playbook["verification"] = existing.get("verification") or playbook["verification"]
                playbook["validation_notes"] = str(
                    existing.get("validation_notes") or playbook["validation_notes"]
                )
                # Never replace independently validated phases with an
                # unverified update; use the review queue instead.
                playbook["steps"] = [dict(step) for step in existing.get("steps", [])]
                playbook["phases"] = [dict(step) for step in playbook["steps"]]
            playbook["updated_at"] = _now()
            playbook["phases"] = [dict(step) for step in playbook["steps"]]
        with self._connect() as conn:
            collision = conn.execute(
                "SELECT playbook_id FROM technique_index "
                "WHERE technique_id = ? AND playbook_id != ?",
                (playbook["technique_id"], playbook["id"]),
            ).fetchone()
        if collision:
            playbook["technique_id"] = make_technique_id(f"playbook:{playbook['id']}")
        if existing and _version_hash(existing) != _version_hash(playbook):
            self._snapshot_playbook(existing)
        directory = self.settings.knowledge_dir / "playbooks"
        directory.mkdir(parents=True, exist_ok=True)
        if path:
            destination = Path(path).expanduser()
        elif existing:
            destination = self._stored_playbook_path(playbook["id"]) or (
                directory / f"{playbook['id']}.json"
            )
        else:
            destination = directory / f"{playbook['id']}.json"
        destination = destination.resolve()
        try:
            destination.relative_to(self.settings.knowledge_dir.resolve())
        except ValueError as exc:
            raise PlaybookError("playbook path must be inside the knowledge directory") from exc
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(
            json.dumps(playbook, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        self._upsert(
            doc_id=f"playbook:{playbook['id']}",
            kind="playbook",
            title=playbook["name"],
            category=playbook["category"],
            source=str(destination),
            body=playbook_text(playbook),
            metadata=playbook,
        )
        return playbook

    def ingest_playbook(self, path: str | Path) -> dict[str, Any]:
        source = Path(path).expanduser().resolve()
        if not source.is_file():
            raise PlaybookError(f"playbook not found: {source}")
        try:
            data = json.loads(source.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise PlaybookError(f"invalid JSON in {source}: {exc}") from exc
        return self.save_playbook(data, path=source)

    def get_playbook(self, playbook_id: str) -> dict[str, Any] | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM documents WHERE doc_id = ?", (f"playbook:{playbook_id}",)
            ).fetchone()
        if not row:
            return None
        doc = self._row_to_doc(row)
        return doc["metadata"]

    def count_playbooks(self, category: str = "") -> int:
        sql = "SELECT COUNT(*) FROM documents WHERE kind = 'playbook'"
        params: list[Any] = []
        if category:
            sql += " AND category = ?"
            params.append(normalize_category(category))
        with self._connect() as conn:
            return int(conn.execute(sql, params).fetchone()[0])

    def list_playbooks(self, category: str = "", limit: int = 50) -> list[dict[str, Any]]:
        sql = "SELECT * FROM documents WHERE kind = 'playbook'"
        params: list[Any] = []
        if category:
            sql += " AND category = ?"
            params.append(normalize_category(category))
        sql += " ORDER BY updated_at DESC LIMIT ?"
        params.append(max(1, min(int(limit), 5000)))
        with self._connect() as conn:
            rows = conn.execute(sql, params).fetchall()
        return [self._row_to_doc(row, include_body=False) for row in rows]

    def list_documents(
        self, *, kind: str = "", category: str = "", limit: int = 50
    ) -> list[dict[str, Any]]:
        sql = "SELECT * FROM documents WHERE 1 = 1"
        params: list[Any] = []
        if kind:
            sql += " AND kind = ?"
            params.append(kind)
        if category:
            sql += " AND category = ?"
            params.append(normalize_category(category))
        sql += " ORDER BY updated_at DESC LIMIT ?"
        params.append(max(1, min(int(limit), 1000)))
        with self._connect() as conn:
            rows = conn.execute(sql, params).fetchall()
        return [self._row_to_doc(row, include_body=False) for row in rows]

    def stats(self) -> dict[str, Any]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT kind, category, COUNT(*) AS count FROM documents "
                "GROUP BY kind, category ORDER BY count DESC"
            ).fetchall()
            total = conn.execute("SELECT COUNT(*) AS count FROM documents").fetchone()["count"]
            playbook_rows = conn.execute(
                "SELECT metadata_json FROM documents WHERE kind = 'playbook'"
            ).fetchall()
            technique_index_count = int(
                conn.execute("SELECT COUNT(*) AS count FROM technique_index").fetchone()["count"]
            )
        by_kind: dict[str, int] = {}
        by_category: dict[str, int] = {}
        by_status: dict[str, int] = {}
        by_type: dict[str, int] = {}
        by_validation: dict[str, int] = {}
        for row in rows:
            by_kind[row["kind"]] = by_kind.get(row["kind"], 0) + int(row["count"])
            by_category[row["category"] or "unknown"] = (
                by_category.get(row["category"] or "unknown", 0) + int(row["count"])
            )
        for row in playbook_rows:
            try:
                playbook = json.loads(row["metadata_json"])
            except (TypeError, json.JSONDecodeError):
                continue
            status = str((playbook.get("verification") or {}).get("status") or "unknown")
            by_status[status] = by_status.get(status, 0) + 1
            playbook_type = str(playbook.get("playbook_type") or "challenge")
            by_type[playbook_type] = by_type.get(playbook_type, 0) + 1
            validation = str(playbook.get("validation_status") or "unverified")
            by_validation[validation] = by_validation.get(validation, 0) + 1
        return {
            "total_documents": int(total),
            "by_kind": by_kind,
            "by_category": by_category,
            "playbook_status": by_status,
            "playbook_validation": by_validation,
            "playbook_type": by_type,
            "technique_index": technique_index_count,
        }

    def find_playbook_by_fingerprint(self, fingerprint: str) -> dict[str, Any] | None:
        """Find a playbook with the same technique fingerprint."""
        if not fingerprint:
            return None
        with self._connect() as conn:
            row = conn.execute(
                "SELECT playbook_id FROM technique_index WHERE fingerprint = ? LIMIT 1",
                (fingerprint,),
            ).fetchone()
        if row:
            playbook = self.get_playbook(row["playbook_id"])
            if playbook:
                return playbook
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT metadata_json FROM documents WHERE kind = 'playbook'"
            ).fetchall()
        for row in rows:
            try:
                playbook = json.loads(row["metadata_json"])
            except (TypeError, json.JSONDecodeError):
                continue
            source = playbook.get("source") or {}
            stored = source.get("playbook_sha256") or playbook_fingerprint(playbook)
            if stored == fingerprint:
                return playbook
        return None

    def find_playbook_by_technique_id(
        self, technique_id: str
    ) -> dict[str, Any] | None:
        if not technique_id:
            return None
        with self._connect() as conn:
            row = conn.execute(
                "SELECT playbook_id FROM technique_index WHERE technique_id = ?",
                (technique_id,),
            ).fetchone()
        return self.get_playbook(row["playbook_id"]) if row else None

    def find_playbook_by_source(
        self, *, repository: str = "", path: str = "", url: str = ""
    ) -> dict[str, Any] | None:
        """Find an already imported playbook with the same provenance."""
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT metadata_json FROM documents WHERE kind = 'playbook'"
            ).fetchall()
        for row in rows:
            try:
                playbook = json.loads(row["metadata_json"])
            except (TypeError, json.JSONDecodeError):
                continue
            source = playbook.get("source") or {}
            if url and source.get("url") == url:
                return playbook
            if repository and path:
                if source.get("repository") == repository and source.get("path") == path:
                    return playbook
        return None

    def find_near_duplicate(
        self,
        playbook: dict[str, Any],
        *,
        threshold: float = 0.78,
    ) -> dict[str, Any] | None:
        """Find a likely duplicate even when titles differ.

        Matching uses a distinctive-term Jaccard score over name, concept,
        description, tools, and commands. Exact fingerprints are handled before
        this call; the threshold is deliberately conservative.
        """
        incoming_tokens = concept_tokens(playbook)
        if len(incoming_tokens) < 8:
            return None
        category = normalize_category(playbook.get("category"))
        incoming_name = str(playbook.get("name") or "").lower()
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT playbook_id, name, concept_signature FROM technique_index "
                "WHERE category = ? AND playbook_id != ?",
                (category, str(playbook.get("id") or "")),
            ).fetchall()
        best: tuple[float, str] | None = None
        for row in rows:
            stored = set(str(row["concept_signature"] or "").split())
            if not stored:
                candidate = self.get_playbook(row["playbook_id"])
                if not candidate:
                    continue
                stored = concept_tokens(candidate)
            if not stored:
                continue
            union = incoming_tokens | stored
            intersection = len(incoming_tokens & stored)
            jaccard = intersection / max(1, len(union))
            overlap = intersection / max(1, min(len(incoming_tokens), len(stored)))
            name_ratio = difflib.SequenceMatcher(
                None, incoming_name, str(row["name"] or "").lower()
            ).ratio()
            score = max(
                jaccard,
                0.55 * jaccard + 0.25 * name_ratio + 0.20 * overlap,
            )
            if not (
                jaccard >= threshold
                or (jaccard >= 0.66 and overlap >= 0.80)
                or (name_ratio >= 0.90 and jaccard >= 0.55)
            ):
                continue
            if best is None or score > best[0]:
                best = (score, row["playbook_id"])
        if not best:
            return None
        return self.get_playbook(best[1])

    def merge_playbook(
        self,
        existing: dict[str, Any],
        incoming: dict[str, Any],
        *,
        source_url: str = "",
        replace_steps: bool = False,
    ) -> dict[str, Any]:
        """Merge an update/near-duplicate into an existing playbook."""
        merged = merge_playbook_data(
            existing,
            incoming,
            source_url=source_url,
            replace_steps=replace_steps,
        )
        path = self._stored_playbook_path(str(existing.get("id") or ""))
        saved = self.save_playbook(merged, path=path)
        return {
            "action": "merged",
            "playbook": saved,
            "technique_id": saved["technique_id"],
            "source_urls": saved.get("source_urls", []),
            "pending_review": saved.get("pending_review", []),
        }

    def index_technique_records(self) -> dict[str, Any]:
        """Backfill/rebuild the technique index from stored playbooks."""
        indexed = 0
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT metadata_json FROM documents WHERE kind = 'playbook'"
            ).fetchall()
            for row in rows:
                try:
                    playbook = normalize_playbook(json.loads(row["metadata_json"]))
                except (TypeError, json.JSONDecodeError, PlaybookError):
                    continue
                self._upsert_technique_index(conn, playbook)
                indexed += 1
        return {"ok": True, "indexed": indexed}

    def update_verification(
        self,
        playbook_id: str,
        status: str,
        *,
        tested: bool = False,
        notes: str = "",
        evidence: str = "",
    ) -> dict[str, Any]:
        status = (status or "").strip().lower()
        if status not in VERIFICATION_STATUSES:
            raise PlaybookError(
                "status must be one of: " + ", ".join(sorted(VERIFICATION_STATUSES))
            )
        playbook = self.get_playbook(playbook_id)
        if not playbook:
            raise PlaybookError(f"playbook not found: {playbook_id}")
        if status == "verified" and not (tested and (evidence.strip() or notes.strip())):
            raise PlaybookError(
                "verified requires tested=true and evidence or notes from an "
                "independent reproduction"
            )
        if status == "tested" and not tested:
            raise PlaybookError("tested status requires tested=true")
        playbook["verification"] = {
            "status": status,
            "tested": bool(tested),
            "notes": notes.strip(),
            "evidence": evidence.strip(),
            "updated_at": _now(),
        }
        playbook["validation_status"] = (
            "verified" if status == "verified"
            else "partially_verified" if status == "tested"
            else "disputed" if status in {"disputed", "failed"}
            else "unverified"
        )
        playbook["validation_notes"] = " ".join(
            item for item in (notes.strip(), evidence.strip()) if item
        )[:2000]
        saved = self.save_playbook(playbook)
        return {
            "playbook_id": saved["id"],
            "verification": saved["verification"],
            "validation_status": saved.get("validation_status", "unverified"),
            "validation_notes": saved.get("validation_notes", ""),
        }

    # ------------------------------------------------------------- write-ups
    def _chunks(self, text: str) -> list[tuple[str, str]]:
        sections: list[tuple[str, str]] = []
        title = ""
        body: list[str] = []
        for line in text.splitlines():
            match = re.match(r"^(#{1,3})\s+(.+)$", line)
            if match:
                if title or body:
                    sections.append((title or "Overview", "\n".join(body).strip()))
                title = match.group(2).strip()
                body = [line]
            else:
                body.append(line)
        if title or body:
            sections.append((title or "Overview", "\n".join(body).strip()))
        return [(name, chunk) for name, chunk in sections if chunk.strip()]

    def lookup_writeup(
        self, *, url: str = "", text: str = "", title: str = ""
    ) -> dict[str, Any]:
        """Find registry rows by canonical URL, content hash, or title key."""
        url_key = canonical_writeup_url(url)
        content_hash = writeup_content_hash(text) if text else ""
        title_key = writeup_title_key(title) if title else ""
        clauses: list[str] = []
        params: list[Any] = []
        if url_key:
            clauses.append("url_key = ?")
            params.append(url_key)
        if content_hash:
            clauses.append("content_hash = ?")
            params.append(content_hash)
        if title_key:
            clauses.append("title_key = ?")
            params.append(title_key)
        if not clauses:
            return {"match": False, "matches": [], "url_key": "", "content_hash": "", "title_key": ""}
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM writeup_registry WHERE "
                + " OR ".join(clauses)
                + " ORDER BY CASE WHEN url_key != '' THEN 0 ELSE 1 END, "
                  "CASE WHEN duplicate_of = '' THEN 0 ELSE 1 END, "
                  "updated_at DESC, id DESC LIMIT 20",
                params,
            ).fetchall()
        return {
            "match": bool(rows),
            "matches": [dict(row) for row in rows],
            "url_key": url_key,
            "content_hash": content_hash,
            "title_key": title_key,
        }

    def writeup_registry_stats(self) -> dict[str, Any]:
        with self._connect() as conn:
            row = conn.execute(
                """
                SELECT COUNT(*) AS entries,
                       COUNT(DISTINCT content_hash) AS distinct_hashes,
                       COALESCE(SUM(CASE WHEN url_key != '' THEN 1 ELSE 0 END), 0) AS with_url,
                       COALESCE(SUM(CASE WHEN duplicate_of != '' THEN 1 ELSE 0 END), 0) AS duplicate_sources,
                       COUNT(DISTINCT source) AS sources,
                       COALESCE(SUM(CASE WHEN duplicate_of = '' THEN chunks ELSE 0 END), 0) AS chunks,
                       MAX(updated_at) AS latest
                FROM writeup_registry
                """
            ).fetchone()
            categories = {
                str(item["category"] or "misc"): int(item["count"])
                for item in conn.execute(
                    "SELECT category, COUNT(*) AS count FROM writeup_registry "
                    "GROUP BY category ORDER BY count DESC"
                )
            }
        return {**dict(row), "categories": categories}

    def _register_writeup(
        self,
        conn: sqlite3.Connection,
        *,
        url: str,
        content_hash: str,
        title: str,
        title_key: str,
        category: str,
        source: str,
        doc_prefix: str,
        chunks: int,
        job_id: str = "",
        event_id: str = "",
        metadata: dict[str, Any] | None = None,
    ) -> tuple[dict[str, Any], str]:
        now = _now()
        url_key = canonical_writeup_url(url)
        conn.execute(
            "DELETE FROM writeup_registry WHERE source = ? AND doc_prefix != ?",
            (source, doc_prefix),
        )
        existing = conn.execute(
            "SELECT id FROM writeup_registry WHERE source = ? AND doc_prefix = ?",
            (source, doc_prefix),
        ).fetchone()
        payload = (
            url_key,
            url,
            content_hash,
            title_key,
            title,
            category,
            chunks,
            event_id,
            job_id,
            json.dumps(metadata or {}, ensure_ascii=False),
        )
        conflict = ""
        try:
            if existing:
                conn.execute(
                    """
                    UPDATE writeup_registry
                    SET url_key = ?, url = ?, content_hash = ?, title_key = ?,
                        title = ?, category = ?, chunks = ?, event_id = ?,
                        job_id = ?, duplicate_of = '', metadata_json = ?,
                        updated_at = ?
                    WHERE id = ?
                    """,
                    (*payload, now, existing["id"]),
                )
                row_id = existing["id"]
            else:
                cursor = conn.execute(
                    """
                    INSERT INTO writeup_registry
                        (url_key, url, content_hash, title_key, title, category,
                         source, doc_prefix, chunks, event_id, job_id,
                         metadata_json, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        url_key, url, content_hash, title_key, title, category,
                        source, doc_prefix, chunks, event_id, job_id,
                        json.dumps(metadata or {}, ensure_ascii=False), now, now,
                    ),
                )
                row_id = int(cursor.lastrowid)
        except sqlite3.IntegrityError:
            # A different source already owns this canonical URL. Keep the
            # content hash and title indexed, but leave the URL owned by the
            # first writer so lookup stays deterministic.
            conflict = "url_conflict"
            url_key = ""
            try:
                if existing:
                    conn.execute(
                        """
                        UPDATE writeup_registry
                        SET url_key = '', url = ?, content_hash = ?, title_key = ?,
                            title = ?, category = ?, chunks = ?, event_id = ?,
                            job_id = ?, duplicate_of = '', metadata_json = ?,
                            updated_at = ?
                        WHERE id = ?
                        """,
                        (*payload[1:], now, existing["id"]),
                    )
                    row_id = existing["id"]
                else:
                    cursor = conn.execute(
                        """
                        INSERT INTO writeup_registry
                            (url_key, url, content_hash, title_key, title, category,
                             source, doc_prefix, chunks, event_id, job_id,
                             metadata_json, created_at, updated_at)
                        VALUES ('', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            url, content_hash, title_key, title, category,
                            source, doc_prefix, chunks, event_id, job_id,
                            json.dumps(metadata or {}, ensure_ascii=False), now, now,
                        ),
                    )
                    row_id = int(cursor.lastrowid)
            except sqlite3.IntegrityError:
                row = conn.execute(
                    "SELECT * FROM writeup_registry WHERE source = ? AND doc_prefix = ?",
                    (source, doc_prefix),
                ).fetchone()
                if row:
                    return dict(row), conflict
                raise
        row = conn.execute(
            "SELECT * FROM writeup_registry WHERE id = ?", (row_id,)
        ).fetchone()
        return dict(row), conflict

    def ingest_writeup_detailed(
        self,
        path: str | Path,
        *,
        category: str = "",
        url: str = "",
        dedupe: bool = True,
        job_id: str = "",
    ) -> dict[str, Any]:
        """Ingest one write-up with URL/content dedupe and auto-category support.

        Returns a structured status so batch callers can distinguish a fresh
        ingest (``ingested``), a re-index of the same file (``updated``), and a
        skip caused by an already-registered URL or identical content
        (``duplicate_url`` / ``duplicate_hash``).
        """
        source = Path(path).expanduser().resolve()
        if not source.is_file():
            raise PlaybookError(f"write-up not found: {source}")
        raw = source.read_text(encoding="utf-8", errors="replace")
        meta, body = split_front_matter(raw)
        chunk_text = body if body.strip() else raw
        requested = (category or "").strip()
        front_category = str(meta.get("category") or "").strip()
        if requested.lower() == "auto":
            chosen_category = infer_writeup_category(
                chunk_text, path=source, title=str(meta.get("title") or "")
            )
        elif requested:
            chosen_category = normalize_category(requested)
        elif front_category and front_category.lower() != "auto":
            chosen_category = normalize_category(front_category)
        else:
            parent = source.parent.name.lower()
            if parent in CATEGORIES or parent in CATEGORY_ALIASES:
                chosen_category = normalize_category(parent)
            else:
                chosen_category = ""

        title = _registry_title("", meta, chunk_text, source)
        title_key = writeup_title_key(title)
        if title_key in {writeup_title_key(item) for item in _GENERIC_REGISTRY_TITLES}:
            title_key = ""
        content_hash = writeup_content_hash(chunk_text)
        url_value = (url or meta.get("url") or meta.get("source_url") or "").strip()
        url_key = canonical_writeup_url(url_value)
        event_id = str(meta.get("event_id") or meta.get("event") or "")[:160]
        source_str = str(source)
        source_key = hashlib.sha1(source_str.encode("utf-8")).hexdigest()[:12]
        doc_prefix = f"writeup:{source_key}"

        if dedupe:
            with self._connect() as conn:
                duplicate: tuple[str, dict[str, Any]] | None = None
                if url_key:
                    row = conn.execute(
                        "SELECT * FROM writeup_registry WHERE url_key = ? AND source != ? "
                        "AND duplicate_of = '' ORDER BY id LIMIT 1",
                        (url_key, source_str),
                    ).fetchone()
                    if row:
                        duplicate = ("duplicate_url", dict(row))
                if duplicate is None:
                    row = conn.execute(
                        "SELECT * FROM writeup_registry WHERE content_hash = ? AND source != ? "
                        "AND duplicate_of = '' ORDER BY id LIMIT 1",
                        (content_hash, source_str),
                    ).fetchone()
                    if row:
                        duplicate = ("duplicate_hash", dict(row))
                if duplicate is None and url_key:
                    row = conn.execute(
                        "SELECT source, title FROM documents "
                        "WHERE kind = 'writeup' AND source = ? AND source != ? LIMIT 1",
                        (url_value, source_str),
                    ).fetchone()
                    if row:
                        duplicate = ("duplicate_url", {"source": row["source"], "title": row["title"]})
                if duplicate is not None:
                    status, existing = duplicate
                    return {
                        "status": status,
                        "duplicate": True,
                        "duplicate_of": existing,
                        "chunks": [],
                        "category": chosen_category,
                        "registry": existing,
                        "url_key": url_key,
                        "content_hash": content_hash,
                        "title": title,
                    }

        chunks = [
            (section_title, chunk)
            for section_title, chunk in self._chunks(chunk_text)
            if not _is_low_value_chunk(section_title, chunk)
        ]
        if not chunks:
            chunks = [("Write-up", chunk_text)]
        with self._connect() as conn:
            had_previous = bool(
                conn.execute(
                    "SELECT 1 FROM documents WHERE kind = 'writeup' AND source = ? LIMIT 1",
                    (source_str,),
                ).fetchone()
            )
            old_rows = conn.execute(
                "SELECT id FROM documents WHERE kind = 'writeup' AND source = ?",
                (source_str,),
            ).fetchall()
            for row in old_rows:
                conn.execute("DELETE FROM documents WHERE id = ?", (row["id"],))
                if self._fts:
                    conn.execute(
                        "DELETE FROM documents_fts WHERE rowid = ?", (row["id"],)
                    )

        saved: list[dict[str, Any]] = []
        # Derive the key from the full source path, not the basename: two
        # repositories commonly ship the same `level01.md` and the old
        # basename key silently overwrote the first file's chunks.
        for index, (section_title, chunk) in enumerate(chunks, start=1):
            display_title = _display_chunk_title(section_title, source)
            doc_id = f"{doc_prefix}:{index}"
            self._upsert(
                doc_id=doc_id,
                kind="writeup",
                title=display_title or source.stem,
                category=chosen_category,
                source=source_str,
                body=redact_flags(chunk),
                metadata={
                    "path": source_str,
                    "section": display_title,
                    "chunk": index,
                    "url": url_value,
                    "event_id": event_id,
                    "title_key": title_key,
                    "job_id": job_id,
                },
            )
            saved.append({"doc_id": doc_id, "title": display_title, "source": source_str})

        with self._connect() as conn:
            registry, conflict = self._register_writeup(
                conn,
                url=url_value,
                content_hash=content_hash,
                title=title,
                title_key=title_key,
                category=chosen_category,
                source=source_str,
                doc_prefix=doc_prefix,
                chunks=len(saved),
                job_id=job_id,
                event_id=event_id,
                metadata={"front_matter": meta},
            )
            conn.commit()
        return {
            "status": "updated" if had_previous else "ingested",
            "duplicate": False,
            "chunks": saved,
            "category": chosen_category,
            "registry": registry,
            "registry_conflict": conflict,
            "url_key": url_key,
            "content_hash": content_hash,
            "title": title,
        }

    def ingest_writeup(
        self,
        path: str | Path,
        *,
        category: str = "",
        url: str = "",
        dedupe: bool = True,
    ) -> list[dict[str, Any]]:
        result = self.ingest_writeup_detailed(
            path, category=category, url=url, dedupe=dedupe
        )
        return result["chunks"]

    def rebuild_writeup_registry(
        self, *, limit: int = 0, dry_run: bool = False
    ) -> dict[str, Any]:
        """Backfill the registry from already-indexed write-up documents.

        Sources that still exist on disk are re-read so their front matter
        supplies the canonical URL; otherwise the indexed bodies are hashed.
        Safe to run repeatedly. URL collisions keep the first owner and are
        counted as conflicts.
        """
        limit = max(0, int(limit or 0))
        groups = 0
        registered = 0
        updated = 0
        conflicts = 0
        url_conflicts = 0
        missing_hash = 0
        docs_seen = 0
        current_source = None
        parts: list[str] = []
        first_title = ""
        first_category = ""
        docs = 0

        def flush(source: str, body_parts: list[str], title: str, category: str,
                  doc_count: int) -> None:
            nonlocal registered, updated, conflicts, url_conflicts, missing_hash
            if not source or not body_parts:
                return
            joined = "\n".join(body_parts)
            meta: dict[str, str] = {}
            hash_text = joined
            disk_title = ""
            disk_category = ""
            path = Path(source)
            if source.startswith(("http://", "https://")):
                pass
            elif path.is_file():
                try:
                    raw = path.read_text(encoding="utf-8", errors="replace")
                    meta, file_body = split_front_matter(raw)
                    hash_text = file_body if file_body.strip() else raw
                    disk_title = str(meta.get("title") or "")
                    disk_category = str(meta.get("category") or "")
                except OSError:
                    pass
            reg_title = (disk_title or str(meta.get("title") or "") or title or path.stem)[:300]
            reg_title = re.sub(r"\s+", " ", reg_title).strip()
            reg_category = ""
            if disk_category and disk_category.lower() != "auto":
                reg_category = normalize_category(disk_category)
            elif category:
                reg_category = category
            content_hash = writeup_content_hash(hash_text)
            title_key = writeup_title_key(reg_title)
            if not content_hash:
                missing_hash += 1
                return
            existing_row = conn2.execute(
                "SELECT id FROM writeup_registry WHERE source = ? AND doc_prefix = ?",
                (source, f"writeup:{hashlib.sha1(source.encode()).hexdigest()[:12]}"),
            ).fetchone()
            if dry_run:
                registered += 0 if existing_row else 1
                updated += 1 if existing_row else 0
                return
            row, conflict = store._register_writeup(
                conn2,
                url=str(meta.get("url") or ""),
                content_hash=content_hash,
                title=reg_title,
                title_key=title_key,
                category=reg_category,
                source=source,
                doc_prefix=f"writeup:{hashlib.sha1(source.encode()).hexdigest()[:12]}",
                chunks=doc_count,
                event_id=str(meta.get("event_id") or ""),
                metadata={"backfilled": True},
            )
            if existing_row:
                updated += 1
            else:
                registered += 1
            if conflict:
                url_conflicts += 1

        store = self
        conn2 = sqlite3.connect(self.db_path, timeout=60)
        conn2.row_factory = sqlite3.Row
        conn2.execute("PRAGMA busy_timeout = 60000")
        conn2.execute("PRAGMA journal_mode = WAL")
        try:
            with self._connect() as conn:
                cursor = conn.execute(
                    "SELECT doc_id, source, title, category, body FROM documents "
                    "WHERE kind = 'writeup' ORDER BY source, id"
                )
                for row in cursor:
                    docs_seen += 1
                    source = str(row["source"] or "")
                    if source != current_source:
                        if current_source is not None:
                            flush(current_source, parts, first_title, first_category, docs)
                            if limit and groups >= limit:
                                break
                        current_source = source
                        parts = []
                        docs = 0
                        first_title = ""
                        first_category = ""
                        groups += 1
                    if not parts:
                        first_title = str(row["title"] or "")
                        first_category = str(row["category"] or "")
                    parts.append(str(row["body"] or ""))
                    docs += 1
                else:
                    if current_source is not None:
                        flush(current_source, parts, first_title, first_category, docs)
            if not dry_run:
                conn2.commit()
        finally:
            conn2.close()
        with self._connect() as conn:
            totals = conn.execute("SELECT COUNT(*) AS entries FROM writeup_registry").fetchone()
        return {
            "ok": True,
            "dry_run": bool(dry_run),
            "documents_scanned": docs_seen,
            "sources": groups,
            "registered": registered,
            "updated": updated,
            "url_conflicts": url_conflicts,
            "registry_entries": int(totals["entries"]) if totals else 0,
        }

    def duplicate_writeup_groups(self) -> list[dict[str, Any]]:
        """Group registry rows by content hash and pick one canonical source."""
        with self._connect() as conn:
            rows = [
                dict(row)
                for row in conn.execute("SELECT * FROM writeup_registry ORDER BY id")
            ]
        groups: dict[str, list[dict[str, Any]]] = {}
        for row in rows:
            groups.setdefault(str(row.get("content_hash") or ""), []).append(row)
        result: list[dict[str, Any]] = []
        for content_hash, items in groups.items():
            if not content_hash or len(items) < 2:
                continue
            pool = [row for row in items if not row.get("duplicate_of")] or items
            canonical = sorted(
                pool,
                key=lambda row: (
                    0 if row.get("url_key") else 1,
                    -int(row.get("chunks") or 0),
                    int(row.get("id") or 0),
                ),
            )[0]
            duplicates = [
                row for row in items
                if row.get("id") != canonical.get("id") and not row.get("duplicate_of")
            ]
            if duplicates:
                result.append({
                    "content_hash": content_hash,
                    "canonical": canonical,
                    "duplicates": duplicates,
                })
        return result

    def prune_writeup_duplicates(
        self, *, dry_run: bool = True, confirm: bool = False, limit: int = 0
    ) -> dict[str, Any]:
        """Remove write-up documents for duplicate content-hash sources.

        The canonical row (prefers one with a URL, then more chunks, then the
        oldest) keeps its documents. Duplicate rows stay in the registry with
        ``duplicate_of`` set, so the decision is auditable and the source files
        on disk are never touched. Deletion requires ``dry_run=false`` and
        ``confirm=true``.
        """
        if not dry_run and not confirm:
            raise PlaybookError(
                "deleting duplicate write-ups requires confirm=true"
            )
        groups = self.duplicate_writeup_groups()
        budget = int(limit) if limit and int(limit) > 0 else None
        selected: list[dict[str, Any]] = []
        for group in groups:
            duplicates = list(group["duplicates"])
            if budget is not None:
                duplicates = duplicates[:budget]
                budget -= len(duplicates)
            if duplicates:
                selected.append({**group, "duplicates": duplicates})
            if budget is not None and budget <= 0:
                break
        duplicate_sources = sum(len(group["duplicates"]) for group in selected)
        documents_matched = 0
        documents_removed = 0
        fts_removed = 0
        marked = 0
        samples: list[dict[str, Any]] = []
        now = _now()
        with self._connect() as conn:
            for group in selected:
                canonical = group["canonical"]
                for duplicate in group["duplicates"]:
                    pattern = f"{duplicate['doc_prefix']}:%"
                    rows = conn.execute(
                        "SELECT id FROM documents WHERE kind = 'writeup' AND source = ? "
                        "AND doc_id LIKE ?",
                        (duplicate["source"], pattern),
                    ).fetchall()
                    documents_matched += len(rows)
                    if len(samples) < 20:
                        samples.append({
                            "canonical": canonical["source"],
                            "duplicate": duplicate["source"],
                            "documents": len(rows),
                            "content_hash": group["content_hash"][:16],
                        })
                    if dry_run:
                        continue
                    for row in rows:
                        conn.execute("DELETE FROM documents WHERE id = ?", (row["id"],))
                        if self._fts:
                            conn.execute(
                                "DELETE FROM documents_fts WHERE rowid = ?", (row["id"],)
                            )
                            fts_removed += 1
                        documents_removed += 1
                    conn.execute(
                        "UPDATE writeup_registry SET duplicate_of = ?, chunks = 0, "
                        "updated_at = ? WHERE id = ?",
                        (str(canonical["id"]), now, duplicate["id"]),
                    )
                    marked += 1
            if not dry_run:
                conn.commit()
        return {
            "ok": True,
            "dry_run": bool(dry_run),
            "confirmed": bool(confirm),
            "duplicate_groups": len(groups),
            "duplicate_sources_to_prune": duplicate_sources,
            "duplicate_sources_marked": marked,
            "documents_matched": documents_matched,
            "documents_removed": documents_removed,
            "fts_rows_removed": fts_removed,
            "groups_remaining": len(groups) - len(selected),
            "samples": samples,
        }

    # ------------------------------------------------------------ ingest jobs
    _JOB_COLUMNS = {
        "status", "total", "processed", "ingested", "skipped", "failed",
        "error", "progress_json",
    }

    def start_ingest_job(
        self,
        tool: str,
        *,
        kind: str = "",
        params: dict[str, Any] | None = None,
        total: int = 0,
        owner: str = "",
    ) -> str:
        job_id = "job_" + uuid.uuid4().hex[:12]
        now = _now()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO ingest_jobs
                    (job_id, tool, kind, owner, status, params_json,
                     progress_json, total, started_at, updated_at)
                VALUES (?, ?, ?, ?, 'running', ?, '{}', ?, ?, ?)
                """,
                (
                    job_id,
                    tool,
                    kind,
                    owner or process_owner(),
                    json.dumps(params or {}, ensure_ascii=False),
                    max(0, int(total or 0)),
                    now,
                    now,
                ),
            )
        return job_id

    def update_ingest_job(self, job_id: str, **fields: Any) -> None:
        if not job_id:
            return
        updates: list[str] = []
        values: list[Any] = []
        for key, value in fields.items():
            if key == "progress":
                key = "progress_json"
            if key not in self._JOB_COLUMNS or value is None:
                continue
            if key == "progress_json" and not isinstance(value, str):
                value = json.dumps(value, ensure_ascii=False)
            updates.append(f"{key} = ?")
            values.append(value)
        if not updates:
            return
        updates.append("updated_at = ?")
        values.append(_now())
        values.append(job_id)
        with self._connect() as conn:
            conn.execute(
                f"UPDATE ingest_jobs SET {', '.join(updates)} WHERE job_id = ?",
                values,
            )

    def finish_ingest_job(self, job_id: str, status: str = "completed", **fields: Any) -> dict[str, Any] | None:
        if not job_id:
            return None
        self.update_ingest_job(job_id, status=status, **fields)
        with self._connect() as conn:
            conn.execute(
                "UPDATE ingest_jobs SET finished_at = ?, updated_at = ? WHERE job_id = ?",
                (_now(), _now(), job_id),
            )
        return self.get_ingest_job(job_id)

    @staticmethod
    def _job_dict(row: sqlite3.Row | dict[str, Any]) -> dict[str, Any]:
        item = dict(row)
        for key, fallback in (("params_json", "{}"), ("progress_json", "{}")):
            try:
                item[key[:-5]] = json.loads(item.get(key) or fallback)
            except (TypeError, json.JSONDecodeError):
                item[key[:-5]] = {}
        stale = False
        if item.get("status") == "running":
            stamp = str(item.get("updated_at") or item.get("started_at") or "")
            try:
                parsed = datetime.fromisoformat(stamp)
                if parsed.tzinfo is None:
                    parsed = parsed.replace(tzinfo=timezone.utc)
                stale = (datetime.now(timezone.utc) - parsed).total_seconds() > 7200
            except ValueError:
                stale = False
        item["stale"] = stale
        item["active"] = item.get("status") == "running" and not stale
        item.pop("params_json", None)
        item.pop("progress_json", None)
        return item

    def get_ingest_job(self, job_id: str = "") -> dict[str, Any] | None:
        with self._connect() as conn:
            if job_id:
                row = conn.execute(
                    "SELECT * FROM ingest_jobs WHERE job_id = ?", (job_id,)
                ).fetchone()
            else:
                row = conn.execute(
                    "SELECT * FROM ingest_jobs ORDER BY started_at DESC, rowid DESC LIMIT 1"
                ).fetchone()
        return self._job_dict(row) if row else None

    def list_ingest_jobs(
        self, *, limit: int = 20, status: str = "", active_only: bool = False
    ) -> list[dict[str, Any]]:
        limit = max(1, min(int(limit or 20), 200))
        clauses: list[str] = []
        params: list[Any] = []
        if status:
            clauses.append("status = ?")
            params.append(status)
        where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
        fetch_limit = 200 if active_only else limit
        with self._connect() as conn:
            rows = conn.execute(
                f"SELECT * FROM ingest_jobs {where} ORDER BY started_at DESC, rowid DESC LIMIT ?",
                (*params, fetch_limit),
            ).fetchall()
        jobs = [self._job_dict(row) for row in rows]
        if active_only:
            jobs = [item for item in jobs if item.get("active")]
        return jobs[:limit]

    def prune_missing(self, *, dry_run: bool = False) -> int:
        """Remove indexed documents whose source file was moved or deleted.

        With ``dry_run=True`` only count the candidates; nothing is deleted.
        """
        candidates: list[tuple[int, str]] = []
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, source FROM documents WHERE source != ''"
            ).fetchall()
            for row in rows:
                source = Path(row["source"])
                if source.is_file() and source.name.lower() != "readme.md":
                    continue
                candidates.append((int(row["id"]), str(row["source"])))
            if dry_run:
                return len(candidates)
            for row_id, _source in candidates:
                doc = conn.execute(
                    "SELECT doc_id FROM documents WHERE id = ?", (row_id,)
                ).fetchone()
                if doc and str(doc["doc_id"]).startswith("playbook:"):
                    conn.execute(
                        "DELETE FROM technique_index WHERE playbook_id = ?",
                        (str(doc["doc_id"]).split(":", 1)[1],),
                    )
                conn.execute("DELETE FROM documents WHERE id = ?", (row_id,))
                if self._fts:
                    conn.execute(
                        "DELETE FROM documents_fts WHERE rowid = ?", (row_id,)
                    )
        return len(candidates)

    def index_knowledge_dir(self) -> dict[str, Any]:
        self.prune_missing()
        playbooks: list[str] = []
        writeups: list[str] = []
        errors: list[str] = []
        for path in sorted((self.settings.knowledge_dir / "playbooks").rglob("*.json")):
            try:
                self.ingest_playbook(path)
                playbooks.append(path.name)
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{path.name}: {exc}")
        writeup_root = self.settings.knowledge_dir / "writeups"
        for path in sorted(writeup_root.rglob("*")):
            if not path.is_file():
                continue
            if path.suffix.lower() not in {".md", ".markdown", ".txt"}:
                continue
            if path.name.lower() == "readme.md":
                continue
            try:
                self.ingest_writeup(path)
                writeups.append(str(path.relative_to(writeup_root)))
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{path.name}: {exc}")
        return {
            "ok": not errors,
            "playbooks": playbooks,
            "writeups": writeups,
            "errors": errors,
        }

    # ------------------------------------------------------------- retrieval
    def _safe_fts_query(
        self, query: str, *, expand: bool = True, semantic: bool = False
    ) -> str:
        return _expanded_fts_query(query, semantic=semantic) if expand else " OR ".join(
            f'"{term}"'
            for term in list(_query_terms(query))[:20]
        )

    def search(
        self,
        query: str,
        *,
        category: str = "",
        kind: str = "",
        limit: int = 5,
        hybrid: bool = True,
        expand: bool = True,
        semantic: bool = True,
        filters: dict[str, Any] | None = None,
    ) -> list[dict[str, Any]]:
        limit = max(1, min(int(limit), 50))
        candidate_limit = min(400, max(20, limit * 4)) if not filters else min(
            500, max(80, limit * 20)
        )
        cache_key = (
            str(self.db_path), str(query or ""), str(category or ""), str(kind or ""),
            int(limit), bool(hybrid), bool(expand), bool(semantic),
            json.dumps(filters or {}, sort_keys=True, ensure_ascii=False, default=str),
            _db_stamp(self.db_path),
        )
        cached_now = time.monotonic()
        with _SEARCH_CACHE_LOCK:
            cached_entry = _SEARCH_CACHE.get(cache_key)
            if cached_entry is not None and cached_now - cached_entry[0] < _SEARCH_CACHE_TTL_SECONDS:
                _SEARCH_CACHE.move_to_end(cache_key)
                return copy.deepcopy(cached_entry[1])

        def remember(results: list[dict[str, Any]]) -> list[dict[str, Any]]:
            with _SEARCH_CACHE_LOCK:
                _SEARCH_CACHE[cache_key] = (cached_now, copy.deepcopy(results))
                _SEARCH_CACHE.move_to_end(cache_key)
                while len(_SEARCH_CACHE) > _SEARCH_CACHE_MAX:
                    _SEARCH_CACHE.popitem(last=False)
            return results

        docs: list[dict[str, Any]] = []
        with self._connect() as conn:
            if self._fts:
                fts_query = self._safe_fts_query(
                    query, expand=expand, semantic=semantic
                )
                if fts_query:
                    sql = (
                        "SELECT d.*, bm25(documents_fts) AS rank "
                        "FROM documents_fts JOIN documents d ON d.id = documents_fts.rowid "
                        "WHERE documents_fts MATCH ?"
                    )
                    params: list[Any] = [fts_query]
                    if category:
                        sql += " AND d.category = ?"
                        params.append(category.lower())
                    if kind:
                        sql += " AND d.kind = ?"
                        params.append(kind)
                    sql += " ORDER BY rank LIMIT ?"
                    params.append(candidate_limit)
                    try:
                        rows = conn.execute(sql, params).fetchall()
                        for row in rows:
                            doc = self._row_to_doc(row)
                            doc["_fts_rank"] = row["rank"]
                            docs.append(doc)
                    except sqlite3.OperationalError as exc:
                        LOG.warning("FTS search failed, falling back to LIKE: %s", exc)
            if not docs:
                profile = _query_profile(query)
                expansion_terms = [
                    query,
                    *sorted(
                        profile["aliases"] | profile["artifacts"] | profile["behaviors"],
                        key=len,
                        reverse=True,
                    )[:3],
                ]
                conditions = []
                params = []
                for term in expansion_terms:
                    if not term:
                        continue
                    like = f"%{term}%"
                    conditions.append("(title LIKE ? OR body LIKE ?)")
                    params.extend([like, like])
                sql = "SELECT * FROM documents WHERE 1 = 1"
                if conditions:
                    sql += " AND (" + " OR ".join(conditions) + ")"
                if category:
                    sql += " AND category = ?"
                    params.append(category.lower())
                if kind:
                    sql += " AND kind = ?"
                    params.append(kind)
                sql += " ORDER BY updated_at DESC LIMIT ?"
                params.append(candidate_limit)
                rows = conn.execute(sql, params).fetchall()
                docs = [self._row_to_doc(row) for row in rows]
            if filters:
                docs = [doc for doc in docs if metadata_matches_filters(doc, filters)]
            if not docs and category:
                # Last resort for semantic-only queries: rank a bounded
                # category window instead of scanning the whole corpus.
                sql = "SELECT * FROM documents WHERE category = ?"
                params = [category.lower()]
                if kind:
                    sql += " AND kind = ?"
                    params.append(kind)
                sql += " ORDER BY updated_at DESC LIMIT 200"
                rows = conn.execute(sql, params).fetchall()
                docs = [self._row_to_doc(row) for row in rows]
                if filters:
                    docs = [doc for doc in docs if metadata_matches_filters(doc, filters)]
        if docs:
            self._attach_attempt_signals(docs)
        if hybrid and query and docs:
            ranked = _hybrid_rank(
                docs,
                query,
                limit=min(len(docs), max(limit * 3, limit + 5)),
            )
            return remember(_dedupe_search_results(ranked, limit=limit))
        return remember(_dedupe_search_results(docs, limit=limit))

    def search_multi(
        self,
        query: str,
        *,
        category: str = "",
        kind: str = "",
        limit: int = 5,
        variants: Iterable[str] | None = None,
        include_related: bool = True,
        filters: dict[str, Any] | None = None,
        fast: bool = False,
    ) -> list[dict[str, Any]]:
        """Primary-preserving multi-query retrieval.

        The top 4 primary results are preserved. The primary tail, cross-category
        fallback, and alternate semantic query views are fused with weighted
        RRF, so alias/artifact variants can fill the tail without displacing
        the strongest exact matches. Explicit ``variants`` are optional.
        """
        limit = max(1, min(int(limit), 50))
        primary = self.search(
            query,
            category=category,
            kind=kind,
            limit=limit,
            hybrid=True,
            expand=True,
            filters=filters,
        )
        fallback: list[dict[str, Any]] = []
        if category and (not fast or not primary):
            fallback = self.search(
                query,
                category="",
                kind=kind,
                limit=limit,
                hybrid=True,
                expand=True,
                semantic=False,
                filters=filters,
            )
        variant_sets: list[tuple[str, list[dict[str, Any]], float]] = []
        query_views = _query_variants(query, variants)
        for view in query_views[1:5]:
            if fast and primary:
                break
            docs = self.search(
                view,
                category=category,
                kind=kind,
                limit=max(5, limit // 2),
                hybrid=True,
                expand=True,
                semantic=False,
                filters=filters,
            )
            if docs:
                variant_sets.append((view, docs, 0.7))
        head_count = min(4, limit)
        fused_sets: list[tuple[str, list[dict[str, Any]], float]] = []
        if primary[head_count:]:
            fused_sets.append((query, primary[head_count:], 1.2))
        if fallback:
            fused_sets.append((f"{query} [cross-category]", fallback, 0.8))
        fused_sets.extend(variant_sets)
        fused = _rrf_fuse(fused_sets, limit=max(limit * 2, 10)) if fused_sets else []
        results: list[dict[str, Any]] = []
        seen: set[str] = set()
        seen_titles: set[str] = set()
        seen_bodies: set[str] = set()

        def append(doc: dict[str, Any], explanation: str, score: float = 0.0) -> None:
            doc_id = str(doc.get("doc_id") or "")
            title_key = _normalized_text(str(doc.get("title") or ""))
            generic_title = (
                title_key in _GENERIC_TOC_TITLES
                or title_key in _GENERIC_SECTION_TITLES
            )
            if not doc_id or doc_id in seen:
                return
            if title_key and not generic_title and title_key in seen_titles:
                return
            body_key = _normalized_text(str(doc.get("body") or "")[:600])
            if body_key and body_key in seen_bodies:
                return
            item = dict(doc)
            item["matched_queries"] = item.get("matched_queries") or [query]
            item["rrf_score"] = round(
                max(float(item.get("rrf_score") or 0.0), float(score)), 6
            )
            item["match_explanation"] = item.get("match_explanation") or explanation
            if not item.get("match_reasons") and item["match_explanation"]:
                item["match_reasons"] = [item["match_explanation"]]
            results.append(item)
            seen.add(doc_id)
            if title_key and not generic_title:
                seen_titles.add(title_key)
            if body_key:
                seen_bodies.add(body_key)

        for doc in primary[:head_count]:
            append(doc, f"primary query; category={doc.get('category') or 'unknown'}", 0.5)
        for doc in fallback:
            reasons = doc.get("match_reasons") or []
            if not any(
                str(reason).startswith(("alias/", "artifact:", "behavior:"))
                for reason in reasons
            ):
                continue
            if category and str(doc.get("category") or "") != category:
                explanation = "cross-category fallback for the same query"
            else:
                explanation = "broader query result (same category)"
            append(doc, explanation, 0.4)
        for doc in fused:
            append(doc, "fused primary tail/alternate query view", 0.0)
        if include_related and kind in {"", "playbook"} and results:
            for parent in list(results)[: min(3, len(results))]:
                parent_id = str(parent.get("doc_id") or "").removeprefix("playbook:")
                for related in self.related_playbooks(parent_id, limit=2):
                    doc_id = f"playbook:{related.get('id')}"
                    if doc_id in seen:
                        continue
                    seen.add(doc_id)
                    results.append(
                        {
                            "doc_id": doc_id,
                            "kind": "playbook",
                            "title": related.get("name", ""),
                            "category": related.get("category", ""),
                            "source": str(self._stored_playbook_path(str(related.get("id"))) or ""),
                            "updated_at": related.get("updated_at", ""),
                            "metadata": related,
                            "body": playbook_text(related)[:4000],
                            "rrf_score": 0.0,
                            "matched_queries": [],
                            "best_relevance_score": 0.0,
                            "match_explanation": (
                                f"related to {parent.get('title')} via technique relationship"
                            ),
                        }
                    )
        return results[:limit]

    def related_playbooks(self, playbook_id: str, *, limit: int = 5) -> list[dict[str, Any]]:
        """Return playbooks linked to this technique in either direction."""
        if not playbook_id:
            return []
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT source_playbook, target_playbook, relation, reason, confidence
                FROM technique_relations
                WHERE source_playbook = ? OR target_playbook = ?
                ORDER BY confidence DESC, relation
                LIMIT ?
                """,
                (playbook_id, playbook_id, max(1, min(limit, 50))),
            ).fetchall()
        related: list[dict[str, Any]] = []
        seen: set[str] = set()
        for row in rows:
            other = (
                row["target_playbook"]
                if row["source_playbook"] == playbook_id
                else row["source_playbook"]
            )
            if other in seen:
                continue
            playbook = self.get_playbook(other)
            if not playbook:
                continue
            seen.add(other)
            related.append(
                {
                    **playbook,
                    "relation": row["relation"],
                    "relation_reason": row["reason"],
                    "relation_confidence": row["confidence"],
                }
            )
        return related

    def link_technique_relation(
        self,
        source_playbook: str,
        target_playbook: str,
        *,
        relation: str = "related",
        reason: str = "",
        confidence: float = 0.8,
    ) -> dict[str, Any]:
        if source_playbook == target_playbook:
            raise PlaybookError("a technique cannot relate to itself")
        if not self.get_playbook(source_playbook) or not self.get_playbook(target_playbook):
            raise PlaybookError("both playbooks must exist")
        relation = _slug(relation or "related").replace("-", "_")
        with self._connect() as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO technique_relations
                    (source_playbook, target_playbook, relation, reason, confidence, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    source_playbook,
                    target_playbook,
                    relation,
                    reason[:1000],
                    max(0.0, min(float(confidence), 1.0)),
                    _now(),
                ),
            )
        return {
            "ok": True,
            "source_playbook": source_playbook,
            "target_playbook": target_playbook,
            "relation": relation,
            "confidence": confidence,
        }

    def suggest_related_techniques(
        self, playbook_id: str, *, limit: int = 10
    ) -> list[dict[str, Any]]:
        playbook = self.get_playbook(playbook_id)
        if not playbook:
            raise PlaybookError(f"playbook not found: {playbook_id}")
        incoming = concept_tokens(playbook)
        if not incoming:
            return []
        suggestions: list[tuple[float, dict[str, Any]]] = []
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT playbook_id, name, category, concept_signature FROM technique_index "
                "WHERE playbook_id != ? AND category = ?",
                (playbook_id, normalize_category(playbook.get("category"))),
            ).fetchall()
        for row in rows:
            stored = set(str(row["concept_signature"] or "").split())
            if not stored:
                continue
            union = incoming | stored
            score = len(incoming & stored) / max(1, len(union))
            if score < 0.25:
                continue
            suggestions.append(
                (
                    score,
                    {
                        "playbook_id": row["playbook_id"],
                        "name": row["name"],
                        "category": row["category"],
                        "confidence": round(score, 4),
                        "reason": "shared concept terms",
                    },
                )
            )
        suggestions.sort(key=lambda item: item[0], reverse=True)
        return [item for _, item in suggestions[: max(1, min(limit, 50))]]

    def rebuild_relations(
        self,
        *,
        limit_per_playbook: int = 3,
        min_score: float = 0.32,
        max_score: float = 0.78,
    ) -> dict[str, Any]:
        """Rebuild automatic related-technique links from concept signatures."""
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT playbook_id, name, category, concept_signature "
                "FROM technique_index"
            ).fetchall()
            conn.execute(
                "DELETE FROM technique_relations "
                "WHERE relation = 'related' AND automatic = 1"
            )
        entries = [
            (
                row["playbook_id"],
                row["name"],
                row["category"],
                set(str(row["concept_signature"] or "").split()),
            )
            for row in rows
        ]
        by_category: dict[str, list[tuple]] = {}
        for entry in entries:
            by_category.setdefault(str(entry[2]), []).append(entry)
        now = _now()
        pending: list[tuple[str, str, str, float, str]] = []
        for source, _name, category, tokens in entries:
            if not tokens:
                continue
            scored: list[tuple[float, str, set[str]]] = []
            for target, _target_name, _cat, target_tokens in by_category.get(str(category), []):
                if target == source or not target_tokens:
                    continue
                union = tokens | target_tokens
                score = len(tokens & target_tokens) / max(1, len(union))
                if score < min_score or score >= max_score:
                    continue
                scored.append((score, target, target_tokens))
            scored.sort(key=lambda item: item[0], reverse=True)
            for score, target, target_tokens in scored[:limit_per_playbook]:
                shared = sorted(tokens & target_tokens)[:6]
                pending.append(
                    (
                        source,
                        target,
                        "shared terms: " + ", ".join(shared),
                        round(score, 4),
                        now,
                    )
                )
        inserted = 0
        if pending:
            with self._connect() as conn:
                before = conn.total_changes
                conn.executemany(
                    """
                    INSERT OR IGNORE INTO technique_relations
                        (source_playbook, target_playbook, relation, reason,
                         confidence, automatic, created_at)
                    VALUES (?, ?, 'related', ?, ?, 1, ?)
                    """,
                    pending,
                )
                inserted = conn.total_changes - before
        return {
            "ok": True,
            "playbooks": len(entries),
            "relations_inserted": inserted,
            "min_score": min_score,
            "max_score": max_score,
        }

    # ------------------------------------------------------------- attempts
    def record_attempt(
        self,
        *,
        challenge_id: str,
        technique_id: str,
        status: str,
        success: bool = False,
        category: str = "",
        subcategory: str = "",
        run_id: str = "",
        playbook_id: str = "",
        duration_ms: int = 0,
        attempts: int = 1,
        tools: Iterable[str] | None = None,
        retrieved: Iterable[str] | None = None,
        evidence: str = "",
        flag_verified: bool = False,
    ) -> dict[str, Any]:
        """Record challenge-specific technique feedback, never a flag value."""
        evidence = redact_sensitive((evidence or "")[:4000])
        with self._connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO attempt_feedback
                    (challenge_id, run_id, technique_id, playbook_id, category,
                     subcategory, status, success, flag_verified, duration_ms,
                     attempts, tools_json, retrieved_json, evidence, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    challenge_id,
                    run_id,
                    technique_id,
                    playbook_id,
                    category,
                    subcategory,
                    status,
                    1 if success else 0,
                    1 if flag_verified else 0,
                    max(0, int(duration_ms)),
                    max(1, int(attempts)),
                    json.dumps(list(tools or [])[:20], ensure_ascii=False),
                    json.dumps(list(retrieved or [])[:50], ensure_ascii=False),
                    evidence,
                    _now(),
                ),
            )
            attempt_id = int(cursor.lastrowid)
        return {"ok": True, "attempt_id": attempt_id}

    def mark_attempts_verified(
        self,
        challenge_id: str,
        *,
        run_id: str = "",
        verified: bool = True,
    ) -> int:
        """Mark successful attempts from a platform-verified challenge.

        Failed attempts are not promoted; a verified solve does not turn an
        unsuccessful technique into evidence that the technique worked.
        """
        sql = (
            "UPDATE attempt_feedback SET flag_verified = ? "
            "WHERE challenge_id = ? AND success = 1"
        )
        params: list[Any] = [1 if verified else 0, challenge_id]
        if run_id:
            sql += " AND run_id = ?"
            params.append(run_id)
        with self._connect() as conn:
            cursor = conn.execute(sql, params)
        return int(cursor.rowcount or 0)

    def attempt_stats(
        self,
        technique_id: str = "",
        *,
        category: str = "",
        limit: int = 100,
    ) -> list[dict[str, Any]]:
        sql = (
            "SELECT technique_id, category, subcategory, "
            "COUNT(*) AS attempts, SUM(success) AS successes, "
            "SUM(CASE WHEN success = 0 THEN 1 ELSE 0 END) AS failures, "
            "SUM(flag_verified) AS verified_solves, "
            "AVG(duration_ms) AS avg_duration_ms, MAX(created_at) AS last_attempt "
            "FROM attempt_feedback WHERE 1 = 1"
        )
        params: list[Any] = []
        if technique_id:
            sql += " AND technique_id = ?"
            params.append(technique_id)
        if category:
            sql += " AND category = ?"
            params.append(category)
        sql += " GROUP BY technique_id, category, subcategory ORDER BY attempts DESC LIMIT ?"
        params.append(max(1, min(int(limit), 1000)))
        with self._connect() as conn:
            rows = conn.execute(sql, params).fetchall()
        return [dict(row) for row in rows]

    @staticmethod
    def _failure_row(row: sqlite3.Row) -> dict[str, Any]:
        item = dict(row)
        raw_tools = item.pop("tools_json", "[]")
        try:
            tools = json.loads(raw_tools or "[]")
        except (TypeError, json.JSONDecodeError):
            tools = []
        item["tools"] = (
            [str(tool) for tool in tools] if isinstance(tools, list) else []
        )
        item["scope"] = str(item.get("scope") or "challenge")
        item["conditions_hash"] = str(item.get("conditions_hash") or "")
        return item

    def record_failure(
        self,
        *,
        challenge_id: str,
        technique: str,
        evidence_ruled_out: str,
        challenge_name: str = "",
        category: str = "",
        description: str = "",
        why_relevant: str = "",
        tools: Iterable[str] | None = None,
        next_approach: str = "",
        technique_id: str = "",
        playbook_id: str = "",
        status: str = "dead_end",
        conditions_hash: str = "",
    ) -> dict[str, Any]:
        """Record a challenge-scoped failed approach.

        Failures live in ``failure_records`` and are never written to
        ``documents``, ``technique_index``, or a playbook. A record is evidence
        about one challenge, not a reusable technique and not a global verdict.
        """
        challenge_id = str(challenge_id or "").strip()
        technique = redact_sensitive(str(technique or "").strip())[:500]
        evidence = redact_sensitive(str(evidence_ruled_out or "").strip())[:4000]
        if not challenge_id:
            raise PlaybookError("challenge_id is required for a failure record")
        if not technique:
            raise PlaybookError("technique is required for a failure record")
        if not evidence:
            raise PlaybookError("evidence_ruled_out is required for a failure record")
        status = str(status or "dead_end").strip().lower()
        if status not in _FAILURE_STATUSES:
            raise PlaybookError(
                f"status must be one of {sorted(_FAILURE_STATUSES)}"
            )
        conditions_hash = str(conditions_hash or "").strip()[:128]
        tool_list = [
            redact_sensitive(str(item).strip())
            for item in (tools or [])
            if str(item).strip()
        ][:20]
        tool_list = list(dict.fromkeys(tool_list))
        challenge_name = redact_sensitive(str(challenge_name or "").strip())[:300]
        category = str(category or "").strip().lower()[:80]
        description = redact_sensitive(str(description or "").strip())[:4000]
        technique_id = str(technique_id or "").strip()[:120]
        playbook_id = str(playbook_id or "").strip()[:200]
        why_relevant = redact_sensitive(str(why_relevant or "").strip())[:2000]
        next_approach = redact_sensitive(str(next_approach or "").strip())[:2000]
        failure_id = _failure_id(challenge_id, technique, evidence)
        signature = _failure_signature(
            technique=technique,
            why_relevant=why_relevant,
            evidence_ruled_out=evidence,
            challenge_name=challenge_name,
            challenge_description=description,
            category=category,
            tools=tool_list,
        )
        now = _now()
        with self._connect() as conn:
            existing = conn.execute(
                "SELECT failure_id, created_at FROM failure_records "
                "WHERE failure_id = ?",
                (failure_id,),
            ).fetchone()
            if existing:
                conn.execute(
                    """
                    UPDATE failure_records SET
                        challenge_name = ?, challenge_category = ?,
                        challenge_description = ?, technique = ?,
                        technique_id = ?, playbook_id = ?,
                        why_relevant = ?, evidence_ruled_out = ?,
                        tools_json = ?, next_approach = ?, scope = ?,
                        status = ?, signature = ?, conditions_hash = ?,
                        updated_at = ?
                    WHERE failure_id = ?
                    """,
                    (
                        challenge_name,
                        category,
                        description,
                        technique,
                        technique_id,
                        playbook_id,
                        why_relevant,
                        evidence,
                        json.dumps(tool_list, ensure_ascii=False),
                        next_approach,
                        "challenge",
                        status,
                        signature,
                        conditions_hash,
                        now,
                        failure_id,
                    ),
                )
                updated = True
            else:
                conn.execute(
                    """
                    INSERT INTO failure_records
                        (failure_id, challenge_id, challenge_name,
                         challenge_category, challenge_description, technique,
                         technique_id, playbook_id, why_relevant,
                         evidence_ruled_out, tools_json, next_approach, scope,
                         status, signature, conditions_hash, created_at,
                         updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        failure_id,
                        challenge_id,
                        challenge_name,
                        category,
                        description,
                        technique,
                        technique_id,
                        playbook_id,
                        why_relevant,
                        evidence,
                        json.dumps(tool_list, ensure_ascii=False),
                        next_approach,
                        "challenge",
                        status,
                        signature,
                        conditions_hash,
                        now,
                        now,
                    ),
                )
                updated = False
        record = self.get_failure(failure_id)
        return {
            "ok": True,
            "failure_id": failure_id,
            "updated": updated,
            "record": record,
        }

    def get_failure(self, failure_id: str) -> dict[str, Any] | None:
        """Return one failure record by ID, or ``None``."""
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM failure_records WHERE failure_id = ?",
                (str(failure_id or ""),),
            ).fetchone()
        return self._failure_row(row) if row else None

    def list_failures(
        self,
        challenge_id: str = "",
        *,
        technique: str = "",
        query: str = "",
        status: str = "dead_end",
        limit: int = 50,
    ) -> list[dict[str, Any]]:
        """List challenge-scoped failures, newest first.

        ``status=""`` includes superseded and reopened records.
        """
        sql = "SELECT * FROM failure_records WHERE 1 = 1"
        params: list[Any] = []
        if challenge_id:
            sql += " AND challenge_id = ?"
            params.append(str(challenge_id))
        if technique:
            like = f"%{technique}%"
            sql += (
                " AND (technique LIKE ? OR technique_id LIKE ? "
                "OR playbook_id LIKE ?)"
            )
            params.extend([like, like, like])
        if query:
            like = f"%{query}%"
            sql += (
                " AND (technique LIKE ? OR why_relevant LIKE ? "
                "OR evidence_ruled_out LIKE ? OR next_approach LIKE ? "
                "OR challenge_name LIKE ? OR challenge_description LIKE ?)"
            )
            params.extend([like] * 6)
        if status:
            sql += " AND status = ?"
            params.append(str(status))
        sql += " ORDER BY updated_at DESC LIMIT ?"
        params.append(max(1, min(int(limit), 200)))
        with self._connect() as conn:
            rows = conn.execute(sql, params).fetchall()
        return [self._failure_row(row) for row in rows]

    def set_failure_status(
        self, failure_id: str, status: str
    ) -> dict[str, Any]:
        """Change a failure record's lifecycle status without deleting it.

        ``dead_end`` records can block a same-challenge retry. Set
        ``superseded`` when new evidence invalidates the old ruling, or
        ``reopened`` when the approach is worth testing again.
        """
        status = str(status or "").strip().lower()
        if status not in _FAILURE_STATUSES:
            raise PlaybookError(
                f"status must be one of {sorted(_FAILURE_STATUSES)}"
            )
        with self._connect() as conn:
            cursor = conn.execute(
                "UPDATE failure_records SET status = ?, updated_at = ? "
                "WHERE failure_id = ?",
                (status, _now(), str(failure_id or "")),
            )
        if not cursor.rowcount:
            raise PlaybookError(f"failure record not found: {failure_id}")
        return {
            "ok": True,
            "failure_id": str(failure_id),
            "status": status,
            "record": self.get_failure(str(failure_id)),
        }

    def check_dead_ends(
        self,
        challenge_id: str = "",
        *,
        technique: str = "",
        technique_id: str = "",
        playbook_id: str = "",
        description: str = "",
        category: str = "",
        tools: Iterable[str] | None = None,
        evidence: str = "",
        conditions_hash: str = "",
        include_other_challenges: bool = True,
        limit: int = 5,
    ) -> dict[str, Any]:
        """Check whether a challenge already ruled out an approach.

        A match from the same challenge can set ``dead_end=True``. A match
        from another challenge is always ``advisory_only=True`` and never
        blocks the technique, even when the wording is identical.
        """
        challenge_id = str(challenge_id or "").strip()
        technique = str(technique or "").strip()
        technique_id = str(technique_id or "").strip()
        playbook_id = str(playbook_id or "").strip()
        description = str(description or "").strip()
        category = str(category or "").strip()
        conditions_hash = str(conditions_hash or "").strip()
        tool_list = [str(tool) for tool in (tools or []) if str(tool).strip()]
        query_terms = _failure_terms(
            technique, description, category, " ".join(tool_list)
        )
        evidence_terms = _failure_terms(evidence)
        with self._connect() as conn:
            if challenge_id:
                # Keep same-challenge records from being crowded out by a
                # large cross-challenge history.
                rows = conn.execute(
                    "SELECT * FROM failure_records WHERE status = 'dead_end' "
                    "AND challenge_id = ? ORDER BY updated_at DESC LIMIT 200",
                    (challenge_id,),
                ).fetchall()
                if include_other_challenges:
                    rows += conn.execute(
                        "SELECT * FROM failure_records WHERE status = 'dead_end' "
                        "AND challenge_id != ? ORDER BY updated_at DESC LIMIT 300",
                        (challenge_id,),
                    ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM failure_records WHERE status = 'dead_end' "
                    "ORDER BY updated_at DESC LIMIT 500"
                ).fetchall()
        matches: list[dict[str, Any]] = []
        for row in rows:
            item = self._failure_row(row)
            same_challenge = bool(challenge_id) and item["challenge_id"] == challenge_id
            if not same_challenge and not include_other_challenges:
                continue
            record_conditions = str(item.get("conditions_hash") or "")
            conditions_match: bool | None = None
            conditions_changed = False
            if conditions_hash and record_conditions:
                conditions_match = record_conditions == conditions_hash
                conditions_changed = not conditions_match
            record_technique = _normalized_text(str(item.get("technique") or ""))
            query_technique = _normalized_text(technique)
            id_match = bool(
                (technique_id and item.get("technique_id") == technique_id)
                or (playbook_id and item.get("playbook_id") == playbook_id)
            )
            name_match = bool(
                query_technique
                and record_technique
                and min(len(query_technique), len(record_technique)) >= 4
                and (
                    query_technique in record_technique
                    or record_technique in query_technique
                )
            )
            technique_terms = _failure_terms(
                item.get("technique", ""),
                item.get("technique_id", ""),
                item.get("playbook_id", ""),
            )
            technique_overlap = (
                _overlap(query_terms, technique_terms) if query_terms else 0.0
            )
            text_parts = [
                item.get("why_relevant", ""),
                item.get("evidence_ruled_out", ""),
                item.get("challenge_name", ""),
                item.get("challenge_category", ""),
            ]
            if not same_challenge:
                # The stored challenge description is identical to the query
                # description on a same-challenge check. Including it there
                # would make every record look relevant by construction.
                text_parts.append(item.get("challenge_description", ""))
            text_terms = _failure_terms(*text_parts)
            text_overlap = (
                _overlap(query_terms, text_terms) if query_terms else 0.0
            )
            evidence_overlap = (
                _overlap(
                    evidence_terms,
                    _failure_terms(item.get("evidence_ruled_out", "")),
                )
                if evidence_terms
                else 0.0
            )
            record_tools = {
                str(tool).lower() for tool in (item.get("tools") or [])
            }
            tool_overlap = (
                len({tool.lower() for tool in tool_list} & record_tools)
                / max(1, len(tool_list))
                if tool_list
                else 0.0
            )
            score = 0.0
            if same_challenge:
                score += 0.50
            if id_match:
                score += 0.30
            elif name_match:
                score += 0.25
            else:
                score += 0.25 * technique_overlap
            score += 0.15 * text_overlap
            score += 0.05 * tool_overlap
            if evidence_overlap >= 0.60:
                score += 0.10
            specific = bool(
                technique or technique_id or playbook_id or description
            )
            relevant = bool(
                id_match
                or name_match
                or technique_overlap >= 0.12
                or text_overlap >= 0.12
                or tool_overlap > 0
                or evidence_overlap >= 0.30
            )
            if specific and not relevant:
                continue
            if not same_challenge and score < 0.20:
                continue
            reasons: list[str] = []
            if same_challenge:
                reasons.append("same challenge")
            if conditions_match is True:
                reasons.append("same challenge conditions")
            elif conditions_changed:
                reasons.append("conditions changed since failure")
            elif conditions_hash and not record_conditions:
                reasons.append("legacy failure without conditions fingerprint")
            if id_match:
                reasons.append("technique id match")
            elif name_match:
                reasons.append(f"technique match: {item['technique']}")
            elif technique_overlap:
                reasons.append(f"technique terms: {technique_overlap:.2f}")
            if text_overlap:
                reasons.append(f"challenge/evidence terms: {text_overlap:.2f}")
            if tool_overlap:
                reasons.append("shared tools")
            if evidence_overlap >= 0.60:
                reasons.append("same ruling evidence")
            if not reasons:
                reasons.append("challenge-scoped failure")
            dead_end = bool(
                same_challenge
                and specific
                and not conditions_changed
                and (
                    id_match
                    or name_match
                    or technique_overlap >= 0.34
                    or text_overlap >= 0.25
                )
            )
            matches.append(
                {
                    **item,
                    "same_challenge": same_challenge,
                    "advisory_only": not same_challenge,
                    "score": round(score, 4),
                    "match_reasons": reasons,
                    "conditions_match": conditions_match,
                    "conditions_changed": conditions_changed,
                    "dead_end": dead_end,
                }
            )
        matches.sort(
            key=lambda item: (
                item["same_challenge"],
                item["score"],
                item["updated_at"],
            ),
            reverse=True,
        )
        matches = matches[: max(1, min(int(limit), 20))]
        warnings: list[str] = []
        if any(item["dead_end"] for item in matches):
            warnings.append(
                "Known dead end for this challenge; do not repeat it without "
                "new evidence."
            )
        for item in matches[:3]:
            evidence_text = str(item["evidence_ruled_out"]).strip()
            if not evidence_text.endswith((".", "!", "?")):
                evidence_text += "."
            if item["same_challenge"]:
                warning = (
                    f"This challenge already ruled out {item['technique']}: "
                    f"{evidence_text[:300]}"
                )
                if item.get("next_approach"):
                    warning += (
                        f" Next approach tried: {item['next_approach'][:300]}"
                    )
                warnings.append(warning)
            else:
                warnings.append(
                    f"{item['technique']} was ruled out on challenge "
                    f"{item['challenge_id']} for: {evidence_text[:200]} "
                    "This is challenge-scoped and advisory only, not a "
                    "universal rule."
                )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "conditions_hash": conditions_hash,
            "dead_end": any(item["dead_end"] for item in matches),
            "matches": matches,
            "warnings": warnings,
            "scope_note": _FAILURE_SCOPE_NOTE,
        }

    def resolve_dead_end(
        self,
        challenge_id: str,
        *,
        technique_id: str,
        technique_title: str = "",
        conditions_hash: str = "",
        description: str = "",
        resume: bool = False,
    ) -> dict[str, Any]:
        """Decide whether one planned technique must be skipped."""
        records = (
            self.list_failures(challenge_id, status="dead_end", limit=200)
            if str(challenge_id or "").strip()
            else []
        )
        return _resolve_dead_end_from_records(
            records,
            challenge_id=str(challenge_id or "").strip(),
            technique_id=str(technique_id or "").strip(),
            technique_title=str(technique_title or "").strip(),
            conditions_hash=str(conditions_hash or "").strip(),
            description=str(description or ""),
            resume=bool(resume),
        )

    def resolve_dead_ends(
        self,
        challenge_id: str,
        techniques: Iterable[tuple[str, str]],
        *,
        conditions_hash: str = "",
        description: str = "",
        resume: bool = False,
    ) -> dict[str, dict[str, Any]]:
        """Resolve many planned techniques with a single failure-table scan."""
        challenge_id = str(challenge_id or "").strip()
        records = (
            self.list_failures(challenge_id, status="dead_end", limit=200)
            if challenge_id
            else []
        )
        result: dict[str, dict[str, Any]] = {}
        for technique_id, technique_title in techniques:
            technique_id = str(technique_id or "").strip()
            result[technique_id] = _resolve_dead_end_from_records(
                records,
                challenge_id=challenge_id,
                technique_id=technique_id,
                technique_title=str(technique_title or "").strip(),
                conditions_hash=str(conditions_hash or "").strip(),
                description=str(description or ""),
                resume=bool(resume),
            )
        return result

    def _attach_attempt_signals(self, docs: list[dict[str, Any]]) -> None:
        technique_ids = {
            str((doc.get("metadata") or {}).get("technique_id") or "")
            for doc in docs
            if (doc.get("metadata") or {}).get("technique_id")
        }
        technique_ids.discard("")
        if not technique_ids:
            return
        placeholders = ",".join("?" for _ in technique_ids)
        with self._connect() as conn:
            rows = conn.execute(
                f"""
                SELECT technique_id, COUNT(*) AS attempts,
                       SUM(success) AS successes, SUM(flag_verified) AS verified
                FROM attempt_feedback
                WHERE technique_id IN ({placeholders})
                GROUP BY technique_id
                """,
                tuple(technique_ids),
            ).fetchall()
        stats = {row["technique_id"]: dict(row) for row in rows}
        for doc in docs:
            technique_id = str((doc.get("metadata") or {}).get("technique_id") or "")
            item = stats.get(technique_id)
            if not item:
                continue
            successes = int(item.get("successes") or 0)
            failures = int(item.get("attempts") or 0) - successes
            verified = int(item.get("verified") or 0)
            doc["attempt_successes"] = successes
            doc["attempt_failures"] = failures
            doc["attempt_verified"] = verified
            # Failures are challenge-scoped evidence, not a global verdict on
            # the technique. They are surfaced through check_dead_ends() for
            # the challenge that produced them and never lower the reusable
            # technique's retrieval score.
            doc["_attempt_bonus"] = (
                min(0.035, successes * 0.006)
                + min(0.02, verified * 0.006)
            )

    # ------------------------------------------------------------- outcomes
    def record_outcome(
        self,
        playbook_id: str,
        *,
        step_id: str = "",
        challenge_id: str = "",
        status: str = "success",
        notes: str = "",
    ) -> dict[str, Any]:
        playbook = self.get_playbook(playbook_id)
        if not playbook:
            raise PlaybookError(f"playbook not found: {playbook_id}")
        status = (status or "success").lower()
        if status not in {"success", "failed", "partial", "skipped"}:
            raise PlaybookError("status must be success, failed, partial, or skipped")
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO outcomes
                    (playbook_id, step_id, challenge_id, status, notes, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    playbook_id,
                    step_id,
                    challenge_id,
                    status,
                    redact_sensitive(notes[:5000]),
                    _now(),
                ),
            )
        if status == "success":
            playbook["success_count"] = int(playbook.get("success_count") or 0) + 1
        elif status == "failed":
            playbook["failure_count"] = int(playbook.get("failure_count") or 0) + 1
        playbook["updated_at"] = _now()
        with self._connect() as conn:
            row = conn.execute(
                "SELECT source FROM documents WHERE doc_id = ?",
                (f"playbook:{playbook_id}",),
            ).fetchone()
        source = row["source"] if row else ""
        if source:
            Path(source).write_text(
                json.dumps(playbook, indent=2, ensure_ascii=False), encoding="utf-8"
            )
        self._upsert(
            doc_id=f"playbook:{playbook_id}",
            kind="playbook",
            title=playbook["name"],
            category=playbook["category"],
            source=source,
            body=playbook_text(playbook),
            metadata=playbook,
        )
        return {
            "ok": True,
            "playbook_id": playbook_id,
            "step_id": step_id,
            "status": status,
            "success_count": playbook["success_count"],
            "failure_count": playbook["failure_count"],
        }

    def outcomes(self, playbook_id: str = "", limit: int = 50) -> list[dict[str, Any]]:
        sql = "SELECT * FROM outcomes"
        params: list[Any] = []
        if playbook_id:
            sql += " WHERE playbook_id = ?"
            params.append(playbook_id)
        sql += " ORDER BY id DESC LIMIT ?"
        params.append(max(1, min(int(limit), 500)))
        with self._connect() as conn:
            rows = conn.execute(sql, params).fetchall()
        return [dict(row) for row in rows]
