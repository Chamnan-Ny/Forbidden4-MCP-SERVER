#!/usr/bin/env python3
"""Clean skill corpus warnings: duplicate names, missing triggers, tool metadata.

Non-destructive and idempotent:
- duplicate names inside a category are disambiguated by appending a short path
  hash suffix to the non-canonical copies (canonical copy keeps original name);
- missing triggers are inferred from the file stem/name tokens;
- empty references gain the category overview guide reference;
- tools that are not available in this environment are moved to
  ``optional_tools`` (metadata only), preserving their names for documentation
  while required ``tools`` accurately lists available executables/modules.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import tempfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

PROJECT = Path(__file__).resolve().parents[1]


def _frontmatter(text: str) -> tuple[list[str], int, int] | None:
    if not text.startswith("---"):
        return None
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            return lines, 1, index
    return None


def _fields(middle: list[str]) -> dict[str, str]:
    fields: dict[str, str] = {}
    for raw in middle:
        if not raw.strip() or raw.startswith((" ", "\t")) or ":" not in raw:
            continue
        key, value = raw.split(":", 1)
        fields[key.strip()] = value.strip()
    return fields


_LIST_RE = re.compile(r"^\[(.*)\]$", re.S)


def _as_list(value: str) -> list[str]:
    text = str(value or "").strip()
    if not text:
        return []
    match = _LIST_RE.match(text)
    body = match.group(1) if match else text
    return [
        item.strip().strip('"').strip("'")
        for item in body.split(",")
        if item.strip().strip('"').strip("'")
    ]


def _format_list(values: list[str]) -> str:
    return "[" + ", ".join(str(item) for item in values) + "]"


def _set_field(middle: list[str], key: str, value: str) -> None:
    prefix = f"{key}:"
    for index, raw in enumerate(middle):
        if raw.startswith(prefix):
            newline = "\n" if raw.endswith("\n") else ""
            middle[index] = f"{key}: {value}{newline}"
            return
    middle.append(f"{key}: {value}\n")


def _derive_triggers(category: str, name: str, stem: str) -> list[str]:
    text = f"{name} {stem}".lower()
    tokens = [
        token for token in re.findall(r"[a-z0-9]{2,}", text)
        if token not in {"the", "and", "for", "with", "from", "into", "using", "via"}
    ]
    triggers = list(dict.fromkeys(tokens))[:6]
    if not triggers:
        triggers = [category or "misc"]
    return triggers


def clean_skills(
    skills_dir: Path,
    *,
    apply: bool = False,
    check_tools: bool = True,
    capabilities: Any | None = None,
) -> dict[str, Any]:
    skills_dir = Path(skills_dir).expanduser().resolve()
    if not skills_dir.is_dir():
        raise FileNotFoundError(f"skills dir not found: {skills_dir}")
    records: list[dict[str, Any]] = []
    for path in sorted(skills_dir.rglob("*.md")):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        parsed = _frontmatter(text)
        if not parsed:
            continue
        lines, start, end = parsed
        middle = lines[start:end]
        fields = _fields(middle)
        if "category" not in fields or "name" not in fields:
            continue
        records.append({
            "path": path,
            "lines": lines,
            "start": start,
            "end": end,
            "middle": middle,
            "fields": fields,
            "changed": False,
        })
    stats: Counter = Counter()
    changed_paths: list[str] = []

    # 1. Duplicate names within a category: keep canonical, rename others.
    groups: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        category = record["fields"].get("category", "").strip().strip('"').strip("'").lower()
        name = record["fields"].get("name", "").strip().strip('"').strip("'")
        groups[(category, name.lower())].append(record)
    for (category, _name_key), group in groups.items():
        if len(group) <= 1:
            continue
        def rank(record: dict[str, Any]) -> tuple[int, int, int, str]:
            validation = record["fields"].get("validation", "").strip().lower()
            val_rank = 0 if validation in {"verified", "tested"} else 1 if validation == "authored" else 2
            generated = 1 if "/generated/" in record["path"].as_posix() else 0
            return (val_rank, generated, len(record["path"].as_posix()), record["path"].as_posix())
        ordered = sorted(group, key=rank)
        canonical = ordered[0]
        existing = {record["fields"].get("name", "").lower() for record in records}
        for record in ordered[1:]:
            original = record["fields"].get("name", "").strip().strip('"').strip("'")
            suffix = hashlib.sha1(record["path"].as_posix().encode("utf-8")).hexdigest()[:6]
            candidate = f"{original} ({suffix})"
            counter = 2
            while candidate.lower() in existing:
                candidate = f"{original} ({suffix}-{counter})"
                counter += 1
            existing.add(candidate.lower())
            _set_field(record["middle"], "name", candidate)
            record["fields"]["name"] = candidate
            record["changed"] = True
            stats["duplicate_renamed"] += 1
        _ = canonical

    # 2. Missing triggers, empty references, unavailable tools -> optional_tools.
    from ctf_hunter_mcp.capabilities import CapabilityManager
    from ctf_hunter_mcp.config import Settings

    manager = capabilities
    if check_tools and manager is None:
        with tempfile.TemporaryDirectory(prefix="ctf-skill-clean-") as scratch:
            root = Path(scratch)
            settings = Settings(
                workspace=root / "workspace",
                challenges_dir=root / "challenges",
                reports_dir=root / "reports",
                knowledge_dir=root / "knowledge",
                data_dir=root / "data",
                cache_dir=root / "cache",
            )
            manager = CapabilityManager(settings)
            # Run clean logic while manager still valid (inventory cached in memory).
            return _finish_cleaning(
                records, stats, skills_dir, apply=apply,
                manager=manager, check_tools=check_tools,
            )
    return _finish_cleaning(
        records, stats, skills_dir, apply=apply,
        manager=manager, check_tools=check_tools,
    )


def _finish_cleaning(
    records: list[dict[str, Any]],
    stats: Counter,
    skills_dir: Path,
    *,
    apply: bool,
    manager: Any | None,
    check_tools: bool,
) -> dict[str, Any]:
    changed_paths: list[str] = []
    for record in records:
        middle = record["middle"]
        fields = record["fields"]
        category = fields.get("category", "").strip().strip('"').strip("'").lower()
        path = record["path"]
        # triggers
        triggers = _as_list(fields.get("triggers", ""))
        if not triggers:
            inferred = _derive_triggers(category, fields.get("name", ""), path.stem)
            _set_field(middle, "triggers", _format_list(inferred))
            fields["triggers"] = _format_list(inferred)
            record["changed"] = True
            stats["triggers_added"] += 1
        # references
        references = _as_list(fields.get("references", ""))
        is_guide = path.name == "SKILL.md"
        if (
            not references
            and not is_guide
            and category in {
                "pwn", "forensics", "reverse", "web", "crypto",
                "osint", "misc", "stego", "active-directory",
            }
        ):
            _set_field(middle, "references", f"[skill:{category}-category-overview]")
            fields["references"] = f"[skill:{category}-category-overview]"
            record["changed"] = True
            stats["references_added"] += 1
        # tools / optional_tools
        if check_tools and manager is not None:
            tools = _as_list(fields.get("tools", ""))
            optional = _as_list(fields.get("optional_tools", ""))
            if tools:
                kept: list[str] = []
                moved: list[str] = []
                for tool in tools:
                    if manager.check_tool(tool).get("available"):
                        kept.append(tool)
                    else:
                        if tool not in optional:
                            optional.append(tool)
                        moved.append(tool)
                if moved:
                    _set_field(middle, "tools", _format_list(kept))
                    _set_field(middle, "optional_tools", _format_list(optional))
                    fields["tools"] = _format_list(kept)
                    fields["optional_tools"] = _format_list(optional)
                    record["changed"] = True
                    stats["tools_moved_to_optional"] += len(moved)
        if record["changed"]:
            stats["files_changed"] += 1
            changed_paths.append(str(path.relative_to(skills_dir)))
            if apply:
                new_lines = record["lines"][: record["start"]] + middle + record["lines"][record["end"] :]
                try:
                    path.write_text("".join(new_lines), encoding="utf-8")
                except OSError:
                    stats["write_errors"] += 1
    return {
        "ok": True,
        "skills_dir": str(skills_dir),
        "apply": bool(apply),
        "files_scanned": len(records),
        "files_changed": stats.get("files_changed", 0),
        "duplicate_renamed": stats.get("duplicate_renamed", 0),
        "triggers_added": stats.get("triggers_added", 0),
        "references_added": stats.get("references_added", 0),
        "tools_moved_to_optional": stats.get("tools_moved_to_optional", 0),
        "write_errors": stats.get("write_errors", 0),
        "changed_sample": changed_paths[:50],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skills-dir", default=str(PROJECT / "skills"))
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--no-tools", action="store_true")
    args = parser.parse_args()
    result = clean_skills(
        Path(args.skills_dir),
        apply=bool(args.apply),
        check_tools=not args.no_tools,
    )
    print(json.dumps({
        key: value for key, value in result.items() if key != "changed_sample"
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
