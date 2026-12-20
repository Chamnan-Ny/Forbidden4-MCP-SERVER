#!/usr/bin/env python3
"""Build a real local challenge suite from the hunter DB."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

DB = Path("/root/.local/share/ctf-hunter-mcp/hunter.db")
OUT = Path("/root/ctf-hunter-mcp/benchmarks/real_challenges.json")


def main() -> int:
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        """SELECT c.*,
                  (SELECT value FROM candidates
                   WHERE challenge_id = c.id
                     AND status IN ('verified', 'strong_candidate')
                   ORDER BY CASE status WHEN 'verified' THEN 0 ELSE 1 END,
                            confidence DESC LIMIT 1) AS expected
           FROM challenges c ORDER BY c.created_at"""
    ).fetchall()
    cases = []
    for row in rows:
        workspace = Path(row["workspace"])
        attachments = [
            {
                "name": item["name"],
                "stored_path": item["stored_path"],
                "sha256": item["sha256"],
                "kind": item["kind"],
            }
            for item in conn.execute(
                "SELECT * FROM attachments WHERE challenge_id = ?",
                (row["id"],),
            ).fetchall()
        ]
        expected = str(row["expected"] or "").strip()
        cases.append(
            {
                "id": row["id"],
                "name": row["name"],
                "category": row["category"],
                "description": row["description"],
                "target": row["target"],
                "flag_regex": row["flag_regex"],
                "workspace": str(workspace),
                "attachments": attachments,
                "expected_flag": expected,
                "scored": bool(expected),
            }
        )
    payload = {
        "benchmark": "ctf-hunter-real-local-suite",
        "source": str(DB),
        "cases": cases,
        "scored": sum(1 for item in cases if item["scored"]),
        "total": len(cases),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps({"path": str(OUT), "total": len(cases), "scored": payload["scored"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
