#!/usr/bin/env python3
"""Backfill or refresh companion write-ups under knowledge/writeups/imported/.

Each imported playbook gets a derived Markdown document in the same category
tree used by the indexer. This does not copy the original article; it renders
the structured playbook and keeps the source URL for attribution.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from ctf_hunter_mcp.config import Settings  # noqa: E402
from ctf_hunter_mcp.ingestion import (  # noqa: E402
    export_imported_writeups,
    sanitize_playbook_record,
)
from ctf_hunter_mcp.playbooks import PlaybookStore  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=0, help="Max companion files; 0 = all.")
    parser.add_argument(
        "--sanitize",
        action="store_true",
        help="Re-apply flag/credential redaction to stored playbooks first.",
    )
    args = parser.parse_args()

    settings = Settings()
    store = PlaybookStore(settings)
    if args.sanitize:
        changed = 0
        errors = []
        for path in sorted((settings.knowledge_dir / "playbooks" / "imported").glob("*.json")):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                store.save_playbook(sanitize_playbook_record(data), path=path)
                changed += 1
            except Exception as exc:  # noqa: BLE001
                errors.append({"path": str(path), "error": str(exc)})
        print(json.dumps({"sanitized": changed, "errors": errors}, indent=2))

    result = export_imported_writeups(store, limit=max(0, args.limit))
    print(json.dumps(result, indent=2))
    print(json.dumps(store.stats(), indent=2))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
