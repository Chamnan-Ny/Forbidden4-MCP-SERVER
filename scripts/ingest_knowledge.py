#!/usr/bin/env python3
"""Index playbooks and write-ups into the local FTS knowledge database."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ctf_hunter_mcp.config import get_settings  # noqa: E402
from ctf_hunter_mcp.playbooks import PlaybookStore  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--reports",
        action="store_true",
        help="Also index generated reports/*.md (may contain old flags).",
    )
    args = parser.parse_args()

    settings = get_settings()
    settings.ensure_directories()
    store = PlaybookStore(settings)
    result = store.index_knowledge_dir()

    if args.reports:
        indexed = []
        for path in sorted(settings.reports_dir.glob("*.md")):
            try:
                store.ingest_writeup(path, category="report")
                indexed.append(path.name)
            except Exception as exc:  # noqa: BLE001
                result.setdefault("errors", []).append(f"{path.name}: {exc}")
        result["reports"] = indexed

    print(json.dumps(result, indent=2))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
