#!/usr/bin/env python3
"""Run the CTF Hunter evaluation suite in an isolated workspace.

Writes JSON + Markdown evaluation reports (metrics, per-case results, failure
analysis, weak-skill recommendations). All fixtures are generated locally and
no external target is contacted.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "src"))


def _prepare(scratch: Path, skills_dir: str) -> None:
    dirs = {
        "data": scratch / "data",
        "workspace": scratch / "workspace",
        "challenges": scratch / "challenges",
        "reports": scratch / "reports",
        "knowledge": scratch / "knowledge",
        "skills": scratch / "skills",
        "cache": scratch / "cache",
        "input": scratch / "input",
    }
    for path in dirs.values():
        path.mkdir(parents=True, exist_ok=True)
    os.environ.update({
        "CTF_HUNTER_DATA_DIR": str(dirs["data"]),
        "CTF_HUNTER_WORKSPACE": str(dirs["workspace"]),
        "CTF_HUNTER_CHALLENGES_DIR": str(dirs["challenges"]),
        "CTF_HUNTER_REPORTS_DIR": str(dirs["reports"]),
        "CTF_HUNTER_KNOWLEDGE_DIR": str(dirs["knowledge"]),
        "CTF_HUNTER_SKILLS_DIR": str(skills_dir or dirs["skills"]),
        "CTF_HUNTER_CACHE_DIR": str(dirs["cache"]),
        "CTF_HUNTER_IMPORT_ROOTS": str(dirs["input"]),
        "CTF_HUNTER_ALLOW_NETWORK": "false",
        "CTF_HUNTER_ENABLE_EXECUTION": "false",
        "CTF_HUNTER_SKILL_SANDBOX": "false",
        "CTF_HUNTER_SKILL_HOST_FALLBACK": "true",
        "CTF_HUNTER_AUTO_REGISTRY_BACKFILL": "0",
        "CTF_HUNTER_MODEL_ROUTING_ENABLED": "false",
    })


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tier", default="full", choices=["smoke", "hard", "frontier", "full"])
    parser.add_argument("--category", default="")
    parser.add_argument("--max-cases", type=int, default=0)
    parser.add_argument("--case-ids", default="")
    parser.add_argument("--scratch", default="")
    parser.add_argument("--skills-dir", default=str(PROJECT / "skills"))
    parser.add_argument("--report-dir", default=str(PROJECT / "reports"))
    parser.add_argument("--json-out", default="")
    parser.add_argument("--baseline", default="")
    parser.add_argument("--no-solve", action="store_true")
    parser.add_argument("--allow-network", action="store_true", help="opt in to authorized network tools for evaluation cases")
    parser.add_argument("--keep-scratch", action="store_true")
    args = parser.parse_args()

    scratch = (
        Path(args.scratch).expanduser().resolve()
        if args.scratch
        else Path(tempfile.mkdtemp(prefix="ctf-hunter-eval-"))
    )
    scratch.mkdir(parents=True, exist_ok=True)
    _prepare(scratch, args.skills_dir)

    from ctf_hunter_mcp.config import get_settings
    from ctf_hunter_mcp.db import Database
    from ctf_hunter_mcp.evaluation import (
        EvaluationEngine,
        render_markdown,
        write_report,
    )
    from ctf_hunter_mcp.runtime import get_runtime

    settings = get_settings()
    settings.ensure_directories()
    runtime = get_runtime()
    baseline = None
    if args.baseline:
        baseline = json.loads(Path(args.baseline).expanduser().read_text(encoding="utf-8"))
    case_ids = [item.strip() for item in args.case_ids.split(",") if item.strip()]
    engine = EvaluationEngine(settings, runtime.db)
    report = engine.run(
        tier=args.tier,
        category=args.category,
        max_cases=max(args.max_cases, 0),
        case_ids=case_ids or None,
        solve=not args.no_solve,
        baseline=baseline,
        allow_network=args.allow_network,
    )
    report_dir = Path(args.report_dir).expanduser().resolve()
    paths = write_report(report, report_dir)
    report["report_paths"] = paths
    json_path = Path(paths["json"])
    md_path = Path(paths["markdown"])
    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    md_path.write_text(render_markdown(report), encoding="utf-8")
    if args.json_out:
        out = Path(args.json_out).expanduser().resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    if not args.scratch and not args.keep_scratch:
        shutil.rmtree(scratch, ignore_errors=True)
    print(json.dumps({
        "ok": True,
        "report_paths": paths,
        "metrics": report["metrics"],
        "failure_reasons": report["failure_analysis"]["reason_counts"],
        "weak_skill_count": report["weak_skills"].get("count", 0),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
