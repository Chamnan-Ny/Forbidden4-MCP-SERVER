#!/usr/bin/env python3
"""Run selected skills against the real local challenge suite."""

from __future__ import annotations

import argparse
import json
import tempfile
import time
from pathlib import Path

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.skills import SkillStore, run_skill
from ctf_hunter_mcp.techniques.base import TechniqueContext

PROJECT = Path(__file__).resolve().parents[1]
SUITE = PROJECT / "benchmarks" / "real_challenges.json"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--suite", default=str(SUITE))
    parser.add_argument("--cases", default="")
    parser.add_argument("--limit", type=int, default=2)
    parser.add_argument("--report", default="")
    args = parser.parse_args()

    suite = json.loads(Path(args.suite).read_text(encoding="utf-8"))
    wanted = {item.strip() for item in args.cases.split(",") if item.strip()}
    cases = [
        item for item in suite["cases"]
        if item.get("scored") and (not wanted or item["id"] in wanted)
    ]
    results = []
    for case in cases:
        with tempfile.TemporaryDirectory(prefix="real-skill-") as raw:
            tmp = Path(raw)
            settings = Settings(
                workspace=Path(case["workspace"]),
                skills_dir=PROJECT / "skills",
                challenges_dir=tmp / "ch",
                reports_dir=tmp / "r",
                knowledge_dir=tmp / "k",
                data_dir=tmp / "d",
                cache_dir=tmp / "c",
                technique_timeout_seconds=60,
                skill_sandbox=True,
            )
            db = Database(settings.db_path)
            challenge = db.create_challenge(
                name=case["name"],
                description=case["description"],
                category=case["category"],
                flag_regex=case["flag_regex"] or r"[A-Za-z0-9_]{2,32}\{[^}]+\}",
                target=case["target"],
                source_url="",
                platform_id="",
                hints=[],
                workspace=Path(case["workspace"]),
                challenge_id="ch-real-bench",
            )
            attachments = []
            for item in case["attachments"]:
                path = Path(item["stored_path"])
                if not path.is_absolute():
                    path = Path(case["workspace"]) / path
                attachments.append({"name": item["name"], "stored_path": str(path)})
            store = SkillStore(settings)
            selected = store.select(
                challenge,
                {"primary": case["category"]},
                attachments=attachments,
                limit=args.limit,
            )
            started = time.monotonic()
            values = []
            steps = []
            for skill in selected:
                ctx = TechniqueContext(
                    settings=settings,
                    db=db,
                    challenge=challenge,
                    attachments=attachments,
                    classification={"primary": case["category"]},
                    run_id="real-suite",
                    budget={"allow_network": bool(case["target"]), "allow_execution": True},
                )
                result = run_skill(skill, ctx)
                values.extend(item.get("value") for item in result.candidates)
                steps.append({"skill": skill.id, "status": result.status, "error": result.error[:200]})
            elapsed = int((time.monotonic() - started) * 1000)
            passed = case["expected_flag"] in values
            results.append(
                {
                    "id": case["id"],
                    "name": case["name"],
                    "category": case["category"],
                    "selected": [skill.id for skill in selected],
                    "steps": steps,
                    "passed": passed,
                    "expected": case["expected_flag"],
                    "candidates": list(dict.fromkeys(value for value in values if value))[:20],
                    "elapsed_ms": elapsed,
                }
            )
            print(f"[real] {case['name'][:40]:40s} pass={passed} skills={len(selected)}", flush=True)

    report = {
        "total": len(results),
        "passed": sum(1 for item in results if item["passed"]),
        "pass_rate": round(sum(1 for item in results if item["passed"]) / max(1, len(results)), 4),
        "mean_ms": round(sum(item["elapsed_ms"] for item in results) / max(1, len(results)), 1),
        "results": results,
    }
    path = Path(args.report) if args.report else PROJECT / "reports" / f"real-suite-{int(time.time())}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "results"}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
