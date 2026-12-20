#!/usr/bin/env python3
"""Run a tiny real challenge through the engine (creates local demo records)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ctf_hunter_mcp.runtime import get_runtime  # noqa: E402
from ctf_hunter_mcp.tools import (  # noqa: E402
    generate_writeup,
    get_solving_status,
    start_autonomous_solve,
    submit_challenge,
)


def main() -> int:
    runtime = get_runtime()
    runtime.settings.ensure_directories()
    sample = ROOT / "samples" / "mcp-demo.txt"
    submitted = submit_challenge(
        name="Engine demo",
        description="Decode the attached base64 blob.",
        category="auto",
        flag_regex=r"CTF\{[a-z0-9_]+\}",
        files=[str(sample)],
    )
    if not submitted.get("ok"):
        print(submitted)
        return 1
    challenge_id = submitted["challenge_id"]
    run = start_autonomous_solve(
        challenge_id,
        max_techniques=12,
        time_budget_seconds=60,
        background=False,
    )
    status = get_solving_status(challenge_id=challenge_id)
    writeup = generate_writeup(challenge_id)
    print("challenge:", challenge_id)
    print("run:", status.get("run", {}).get("status"))
    print("candidates:", [(item["value"], item["status"]) for item in status.get("candidates", [])])
    print("writeup:", writeup.get("path"))
    return 0 if run.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
