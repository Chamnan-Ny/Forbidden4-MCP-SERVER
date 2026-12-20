#!/usr/bin/env python3
"""Print a pre-competition readiness report."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ctf_hunter_mcp import preflight  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    parser.add_argument("--no-docker", action="store_true", help="skip the solver image check")
    args = parser.parse_args()
    report = preflight.readiness_report(run_docker_check=not args.no_docker)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(preflight.format_markdown(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
