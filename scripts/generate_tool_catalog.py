#!/usr/bin/env python3
"""Regenerate docs/TOOL_CATALOG.generated.md and audit documented tool names."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import ctf_hunter_mcp.server  # noqa: E402,F401  (registers every tool module)
from ctf_hunter_mcp.tool_catalog import (  # noqa: E402
    audit_markdown_references,
    catalog_entries,
    render_catalog_markdown,
)


def main() -> int:
    out = ROOT / "docs" / "TOOL_CATALOG.generated.md"
    out.write_text(render_catalog_markdown(), encoding="utf-8")
    entries = catalog_entries()
    names = {entry["name"] for entry in entries}
    print(f"wrote {out.relative_to(ROOT)} ({len(entries)} tools)")

    status = 0
    for kind, relpath in (("tools", "docs/TOOLS.md"), ("agents", "AGENTS.md")):
        path = ROOT / relpath
        if not path.exists():
            continue
        audit = audit_markdown_references(
            path.read_text(encoding="utf-8"), names, kind=kind
        )
        if audit["missing"]:
            status = 1
            print(f"{relpath}: missing tool references: {', '.join(audit['missing'])}")
        else:
            print(f"{relpath}: {audit['referenced']} tool references resolve")
    deprecated = sorted(entry["name"] for entry in entries if entry["deprecated"])
    print(f"deprecated aliases: {', '.join(deprecated) or 'none'}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
