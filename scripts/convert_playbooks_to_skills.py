#!/usr/bin/env python3
"""Convert technique playbooks into skill drafts.

Only reusable technique records are converted. Challenge/evidence records are
ignored. Generated skills are deliberately ``auto: false`` and
``trusted: false``: they are reviewable drafts, not executable techniques.

Examples:

    # Convert tested/verified technique playbooks with commands
    .venv/bin/python scripts/convert_playbooks_to_skills.py

    # Include imported (untested) techniques too
    .venv/bin/python scripts/convert_playbooks_to_skills.py --include-imported

    # Convert challenge write-ups as inert reference drafts too
    .venv/bin/python scripts/convert_playbooks_to_skills.py \
        --include-challenges --include-reference

    # Also convert script records as inert reference drafts
    .venv/bin/python scripts/convert_playbooks_to_skills.py \
        --include-scripts --include-reference

    # Convert one category, dry run
    .venv/bin/python scripts/convert_playbooks_to_skills.py \
        --category crypto --dry-run
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

from ctf_hunter_mcp.playbooks import redact_flags

PROJECT = Path(__file__).resolve().parents[1]
DEFAULT_PLAYBOOKS = PROJECT / "knowledge" / "playbooks"
DEFAULT_OUTPUT = PROJECT / "skills" / "generated"

_SKIP_CATEGORIES = {"active-directory"}
_STOPWORDS = {
    "the", "and", "for", "with", "from", "into", "that", "this", "when",
    "using", "use", "via", "against", "after", "before", "without", "over",
    "under", "a", "an", "of", "to", "in", "on", "by", "is", "are", "be",
    "or", "as", "at", "it", "its", "their", "your", "our", "we", "you",
}
_EXT_RE = re.compile(
    r"\b[\w./-]+\.(pcapng|pcap|cap|png|jpe?g|gif|bmp|webp|zip|tar\.gz|tgz|"
    r"tar|gz|bz2|xz|7z|rar|sqlite3?|db|elf|so|pyc|txt|log|json|xml|pdf|"
    r"csv|yaml|yml|toml|ini|conf|pem|key|pcap)\b",
    re.I,
)
_UPPER_RE = re.compile(r"\b[A-Z][A-Z0-9_]{2,}\b")
_SECRET_RE = re.compile(
    r"(?i)\b(password|passwd|pwd|token|secret|api[_-]?key|authorization)\b"
    r"\s*[:=]\s*([^\s'\"]{4,})"
)
_BEARER_RE = re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]{10,}")
_PRIVATE_KEY_RE = re.compile(
    r"-----BEGIN [^-]*PRIVATE KEY-----.*?-----END [^-]*PRIVATE KEY-----",
    re.S,
)
MAX_BODY_CHARS = 20000
MAX_CODE_CHARS = 8000
_PLACEHOLDER_STOP = {
    "CTF", "HTTP", "HTTPS", "URL", "URI", "IP", "DNS", "TCP", "UDP", "ICMP",
    "AES", "RSA", "DES", "SHA", "MD5", "HMAC", "JWT", "ELF", "PE", "PNG",
    "JPG", "JPEG", "GIF", "PDF", "JSON", "XML", "HTML", "API", "AD", "CA",
    "DC", "TGT", "TGS", "NT", "LM", "NTLM", "LDAP", "SQL", "XSS", "SSRF",
    "RCE", "LFI", "RFI", "SSTI", "ASCII", "UTF", "BIN", "HOME", "PATH",
    "PWD", "USER", "DOMAIN", "LOCAL", "FLAG", "PREFIX", "CTFd", "ID",
    "URLS", "OS", "VM", "USB", "CPU", "RAM", "WAL", "SQLITE", "GZIP",
    "BASE32", "BASE64", "XOR", "LCG", "PRNG", "ECC", "ECDSA", "DSA",
}


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (value or "").lower()).strip("-") or "skill"


def _as_list(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, str) and value.strip():
        return [item.strip() for item in value.split(",") if item.strip()]
    return []


def _one_line(value: Any, limit: int = 500) -> str:
    text = re.sub(r"\s+", " ", str(value or "")).strip()
    return text[:limit]


def _safe(value: Any, limit: int = 500) -> str:
    text = redact_flags(str(value or ""))
    text = _PRIVATE_KEY_RE.sub("<REDACTED_PRIVATE_KEY>", text)
    text = _BEARER_RE.sub("Bearer <REDACTED_TOKEN>", text)
    text = _SECRET_RE.sub(lambda match: f"{match.group(1)}=<REDACTED_SECRET>", text)
    return _one_line(text, limit)


def _clean_trigger(value: str) -> str:
    text = re.sub(r"[^A-Za-z0-9_.+-]+", " ", value).strip().lower()
    text = re.sub(r"\s+", " ", text)
    return text[:60]


def _triggers(playbook: dict[str, Any]) -> list[str]:
    when = playbook.get("when") or {}
    candidates: list[str] = []
    candidates.extend(_as_list(when.get("signals")))
    candidates.extend(_as_list(playbook.get("aliases")))
    name = str(playbook.get("name") or "")
    candidates.extend(re.findall(r"[A-Za-z][A-Za-z0-9_.+-]{2,}", name))
    result: list[str] = []
    for item in candidates:
        cleaned = _clean_trigger(item)
        if not cleaned or cleaned in _STOPWORDS:
            continue
        if len(cleaned) < 3:
            continue
        if cleaned not in result:
            result.append(cleaned)
        if len(result) >= 10:
            break
    return result


def _commands(step: dict[str, Any]) -> list[tuple[str, str]]:
    blocks: list[tuple[str, str]] = []
    for item in step.get("commands") or []:
        if isinstance(item, dict) and item.get("command"):
            language = str(item.get("shell") or "bash").lower()
            blocks.append((language, str(item["command"])))
        elif isinstance(item, str) and item.strip():
            blocks.append(("bash", item))
    if step.get("command"):
        language = str(step.get("language") or "bash").lower()
        blocks.append((language, str(step["command"])))
    if step.get("code"):
        language = str(step.get("language") or "bash").lower()
        blocks.append((language, str(step["code"])))
    seen: set[tuple[str, str]] = set()
    unique: list[tuple[str, str]] = []
    for language, code in blocks:
        key = (language, code.strip())
        if not key[1] or key in seen:
            continue
        seen.add(key)
        unique.append((language, code.strip()))
    return unique


def _language(value: str) -> str:
    value = value.lower()
    if value in {"python", "python3", "py"}:
        return "python"
    if value in {"bash", "sh", "shell", "zsh", "console"}:
        return "bash"
    return "bash"


def _sanitize_code(value: Any) -> str:
    text = redact_flags(str(value or ""))
    text = _PRIVATE_KEY_RE.sub("<REDACTED_PRIVATE_KEY>", text)
    text = _BEARER_RE.sub("Bearer <REDACTED_TOKEN>", text)
    text = _SECRET_RE.sub(lambda match: f"{match.group(1)}=<REDACTED_SECRET>", text)
    return text[:MAX_CODE_CHARS]


def _fence(code: str, language: str) -> str:
    fence = "```"
    while fence in code:
        fence += "`"
    return f"{fence}{language}\n{code}\n{fence}"


def _infer_artifacts(playbook: dict[str, Any], steps: list[dict[str, Any]]) -> list[str]:
    text = " ".join(
        [
            str(playbook.get("description") or ""),
            " ".join(_as_list(playbook.get("tools"))),
            " ".join(str(step.get("action") or "") for step in steps),
            " ".join(
                code
                for step in steps
                for _, code in _commands(step)
            ),
        ]
    )
    suffixes: list[str] = []
    for match in _EXT_RE.finditer(text):
        suffix = "." + match.group(1).lower()
        if suffix == ".jpeg":
            suffix = ".jpg"
        if suffix not in suffixes:
            suffixes.append(suffix)
    return suffixes[:6]


def _infer_requires(
    playbook: dict[str, Any], steps: list[dict[str, Any]]
) -> tuple[list[str], bool]:
    category = str(playbook.get("category") or "").lower()
    all_code = " ".join(
        code for step in steps for _, code in _commands(step)
    ).lower()
    network = any(
        token in all_code
        for token in ("http://", "https://", "curl ", "wget ", "nc ", "ncat ")
    )
    if category == "web" or network:
        return ["target"], True
    return ["attachment"], False


def _placeholders(steps: list[dict[str, Any]]) -> list[str]:
    text = " ".join(
        code for step in steps for _, code in _commands(step)
    )
    found: list[str] = []
    for match in _UPPER_RE.finditer(text):
        token = match.group(0)
        if token in _PLACEHOLDER_STOP or token in found:
            continue
        found.append(token)
        if len(found) >= 20:
            break
    return found


def _build_skill(
    playbook: dict[str, Any], source: Path, *, record_type: str = "technique"
) -> tuple[str, str]:
    name = _safe(playbook.get("name") or source.stem, 160)
    category = str(playbook.get("category") or "misc").lower()
    description = _safe(playbook.get("description") or "", 600)
    steps = [step for step in (playbook.get("steps") or []) if isinstance(step, dict)]
    triggers = _triggers(playbook)
    artifacts = _infer_artifacts(playbook, steps)
    requires, network = _infer_requires(playbook, steps)
    status = (
        (playbook.get("verification") or {}).get("status")
        or playbook.get("validation_status")
        or "imported"
    )
    technique_id = str(playbook.get("technique_id") or "")
    source_name = source.name
    playbook_id = str(playbook.get("id") or source.stem)

    lines = [
        "---",
        f"id: {_slug(name)}",
        f"name: {name}",
        f"description: {description}",
        f"category: {category}",
        f"triggers: [{', '.join(triggers)}]",
        f"tools: [{', '.join(_as_list(playbook.get('tools')))}]",
        f"artifacts: [{', '.join(artifacts)}]",
        f"requires: [{', '.join(requires)}]",
        f"auto: false",
        "trusted: false",
        f"priority: {30 if record_type in {'challenge', 'script'} else 50}",
        f"network: {'true' if network else 'false'}",
        f"validation: {status}",
        f"source_playbook: {playbook_id}",
        f"source_type: {record_type}",
        "---",
        f"# {name}",
        "",
    ]
    if record_type == "challenge":
        lines.extend(
            [
                "> Converted from a challenge write-up. **Reference only:** this is",
                "> challenge-specific evidence, not a reusable technique. Keep",
                "> `auto: false` and `trusted: false` unless a generic technique is",
                "> extracted and separately tested.",
                "",
            ]
        )
    elif record_type == "script":
        lines.extend(
            [
                "> Converted from a script record. **Reference only:** this is",
                "> challenge-specific exploit or analysis code. Keep `auto: false`",
                "> and `trusted: false` unless it is reviewed and tested against a",
                "> fixture.",
                "",
            ]
        )
    else:
        lines.extend(
            [
                "> Converted from a technique playbook. **Draft:** review the commands and",
                "> replace challenge-specific values before setting `auto: true` and",
                "> `trusted: true`.",
                "",
            ]
        )
    lines.extend(
        [
            f"**Source:** `{source_name}`" + (f" (`{technique_id}`)" if technique_id else ""),
            f"**Source validation:** `{status}`",
            "",
            "## When to use",
            "",
        ]
    )
    when = playbook.get("when") or {}
    signals = _as_list(when.get("signals"))
    if signals:
        lines.extend(f"- {_safe(item, 220)}" for item in signals)
    else:
        lines.append("- Match the challenge description and artifact type.")
    not_for = _as_list(when.get("not_for"))
    if not_for:
        lines.extend(["", "**Not for:**"])
        lines.extend(f"- {_safe(item, 220)}" for item in not_for)

    lines.extend(["", "## Steps", ""])
    executable = 0
    for index, step in enumerate(steps, 1):
        title = _safe(step.get("title") or f"Step {index}", 160)
        action = _safe(step.get("action") or "", 1000)
        lines.append(f"### {index}. {title}")
        lines.append("")
        if action:
            lines.append(action)
            lines.append("")
        for language, code in _commands(step):
            lines.append(_fence(_sanitize_code(code), _language(language)))
            lines.append("")
            executable += 1
        expected = _safe(step.get("expected") or step.get("success_criteria") or "", 500)
        if expected:
            lines.append(f"**Expected:** {expected}")
            lines.append("")
    if executable == 0:
        lines.append("_No executable command or code block was present in the source._")
        lines.append("")

    placeholders = _placeholders(steps)
    if placeholders:
        lines.extend(
            [
                "## Placeholders to review",
                "",
                ", ".join(f"`{item}`" for item in placeholders),
                "",
            ]
        )
    lines.extend(
        [
            "## Review checklist",
            "",
            "- Replace challenge-specific paths, hostnames, hashes, and constants.",
            "- Confirm the command works on a synthetic fixture.",
            "- Set `auto: true` and `trusted: true` only after a successful test.",
            "- Do not store live flags or credentials in this skill.",
            "",
        ]
    )
    return _slug(name), "\n".join(lines)[:MAX_BODY_CHARS]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--playbooks-dir", default=str(DEFAULT_PLAYBOOKS))
    parser.add_argument("--output", default=str(DEFAULT_OUTPUT))
    parser.add_argument("--category", default="")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--include-imported", action="store_true")
    parser.add_argument(
        "--include-reference",
        action="store_true",
        help="Also convert playbooks with no executable commands as reference-only drafts.",
    )
    parser.add_argument(
        "--include-challenges",
        action="store_true",
        help="Also convert challenge/evidence write-ups as inert reference drafts.",
    )
    parser.add_argument(
        "--include-scripts",
        action="store_true",
        help="Also convert script records as inert reference drafts.",
    )
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    playbooks_dir = Path(args.playbooks_dir).expanduser().resolve()
    output = Path(args.output).expanduser().resolve()
    converted: list[dict[str, str]] = []
    skipped = 0
    seen: set[str] = set()

    for path in sorted(playbooks_dir.rglob("*.json")):
        if args.limit and len(converted) >= args.limit:
            break
        try:
            playbook = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            skipped += 1
            continue
        record_type = str(playbook.get("playbook_type") or "")
        if record_type == "technique":
            pass
        elif record_type == "challenge" and args.include_challenges:
            pass
        elif record_type == "script" and args.include_scripts:
            pass
        else:
            skipped += 1
            continue
        category = str(playbook.get("category") or "misc").lower()
        if record_type == "technique" and category in _SKIP_CATEGORIES:
            skipped += 1
            continue
        if args.category and category != args.category.lower():
            skipped += 1
            continue
        status = (
            (playbook.get("verification") or {}).get("status")
            or playbook.get("validation_status")
            or "imported"
        )
        if not args.include_imported and status not in {"tested", "verified"}:
            skipped += 1
            continue
        if (playbook.get("secrets_policy") or {}).get("contains_live_secrets"):
            skipped += 1
            continue
        steps = [step for step in (playbook.get("steps") or []) if isinstance(step, dict)]
        if not any(_commands(step) for step in steps) and not args.include_reference:
            skipped += 1
            continue
        slug, content = _build_skill(playbook, path, record_type=record_type)
        if record_type in {"challenge", "script"}:
            unique = f"{record_type}-{slug}-{hashlib.sha256(path.name.encode()).hexdigest()[:6]}"
            content = content.replace(f"id: {slug}\n", f"id: {unique}\n", 1)
            slug = unique
        if slug in seen:
            unique = f"{slug}-{hashlib.sha256(path.name.encode()).hexdigest()[:6]}"
            content = content.replace(f"id: {slug}\n", f"id: {unique}\n", 1)
            slug = unique
        seen.add(slug)
        if record_type == "challenge":
            subdir = output / "challenges"
        elif record_type == "script":
            subdir = output / "scripts"
        else:
            subdir = output
        target = subdir / category / f"{slug}.md"
        if target.exists() and not args.force:
            skipped += 1
            continue
        if not args.dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
        converted.append(
            {
                "skill": str(target.relative_to(PROJECT)) if target.is_relative_to(PROJECT) else str(target),
                "playbook": path.name,
                "category": category,
                "status": status,
                "type": record_type,
            }
        )

    print(
        json.dumps(
            {
                "playbooks_dir": str(playbooks_dir),
                "output": str(output),
                "converted": len(converted),
                "skipped": skipped,
                "dry_run": args.dry_run,
                "items": converted[:50],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
