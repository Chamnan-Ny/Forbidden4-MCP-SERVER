#!/usr/bin/env python3
"""Sync executable skills from skills/ into the knowledge DB."""

from __future__ import annotations

import argparse
import json

from ctf_hunter_mcp.config import get_settings
from ctf_hunter_mcp.skills import SkillStore


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--list",
        action="store_true",
        help="Print every indexed skill id (large output).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Rescan every skill file even if the directory signature is unchanged.",
    )
    args = parser.parse_args()

    settings = get_settings()
    store = SkillStore(settings)
    changed = store.sync(force=args.force)
    with store.store._connect() as conn:
        indexed = conn.execute(
            "SELECT COUNT(*) FROM documents WHERE kind = 'skill'"
        ).fetchone()[0]
        ids = []
        if args.list:
            ids = [
                row["doc_id"].removeprefix("skill:")
                for row in conn.execute(
                    "SELECT doc_id FROM documents WHERE kind = 'skill' ORDER BY doc_id"
                ).fetchall()
            ]
    print(
        json.dumps(
            {
                "skills_dir": str(settings.skills_dir),
                "knowledge_db": str(settings.data_dir / "knowledge.db"),
                "changed": changed,
                "indexed": indexed,
                "ids": ids,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
