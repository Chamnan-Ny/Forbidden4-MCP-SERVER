#!/usr/bin/env python3
"""Replay real solved challenge attachments from a local hunter.db against the solver.

This is a real-artifact regression benchmark: it copies previously solved
challenge attachment files into an isolated scratch workspace, re-runs the
current analyze -> investigation -> autonomous solve pipeline without reading
any prior answer, and compares against the expected flag stored in the source
database. Raw expected flags are never written into the report (only a prefix
shape and SHA-256 prefix).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sqlite3
import sys
import tempfile
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "src"))


def _mask_flag(value: str) -> dict[str, str]:
    text = str(value or "")
    prefix = text.split("{", 1)[0]
    return {
        "prefix": (prefix + "{...}")[:40] if "{" in text else "(no-brace)",
        "sha256_10": hashlib.sha256(text.encode("utf-8")).hexdigest()[:10],
        "length": len(text),
    }


def _load_cases(
    db_path: Path,
    *,
    limit: int,
    categories: list[str],
    max_size_mb: float,
    per_category: int = 2,
    selection: str = "newest",
) -> list[dict[str, Any]]:
    if not db_path.is_file():
        raise FileNotFoundError(f"source db not found: {db_path}")
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            """SELECT ch.id, ch.name, ch.category, ch.description, ch.flag_regex,
                      ch.workspace, ch.target,
                      (SELECT value FROM candidates ca
                       WHERE ca.challenge_id = ch.id
                         AND ca.status IN ('verified','strong_candidate')
                       ORDER BY CASE ca.status WHEN 'verified' THEN 0 ELSE 1 END,
                                ca.confidence DESC, ca.id ASC LIMIT 1) AS expected_flag,
                      (SELECT source FROM candidates ca
                       WHERE ca.challenge_id = ch.id
                         AND ca.status IN ('verified','strong_candidate')
                       ORDER BY CASE ca.status WHEN 'verified' THEN 0 ELSE 1 END,
                                ca.confidence DESC, ca.id ASC LIMIT 1) AS expected_source
               FROM challenges ch ORDER BY ch.created_at DESC"""
        ).fetchall()
        by_category: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for row in rows:
            expected = str(row["expected_flag"] or "").strip()
            if not expected:
                continue
            category = str(row["category"] or "misc").lower()
            if categories and category not in categories:
                continue
            workspace = Path(str(row["workspace"] or ""))
            atts = conn.execute(
                "SELECT name, stored_path, sha256, size, kind FROM attachments "
                "WHERE challenge_id = ? ORDER BY id",
                (row["id"],),
            ).fetchall()
            files = []
            total = 0
            ok = True
            for att in atts:
                stored = Path(str(att["stored_path"] or ""))
                path = stored if stored.is_absolute() else workspace / stored
                if not path.is_file():
                    ok = False
                    break
                size = path.stat().st_size
                total += size
                files.append({
                    "name": str(att["name"]),
                    "path": str(path),
                    "size": size,
                    "kind": str(att["kind"] or ""),
                })
            if not ok or not files:
                continue
            if total > max_size_mb * 1024 * 1024:
                continue
            entry = {
                "source_challenge_id": row["id"],
                "name": row["name"],
                "category": category,
                "description": row["description"] or "",
                "flag_regex": row["flag_regex"] or "",
                "expected_flag": expected,
                "files": files,
                "total_size": total,
                "manual_source": str(row["expected_source"] or "").startswith(("artifact_recovery", "http", "https", "challenge_service")) or str(row["expected_source"] or "").endswith(":manual"),
            }
            if selection == "automated" and entry["manual_source"]:
                continue
            if len(by_category[category]) < per_category:
                by_category[category].append(entry)
        # Round-robin categories for breadth; ordering depends on selection mode.
        for category in by_category:
            if selection == "small":
                by_category[category].sort(key=lambda item: (item["total_size"], item["name"]))
            elif selection == "automated":
                by_category[category].sort(
                    key=lambda item: (item["total_size"], item["name"])
                )
        selected: list[dict[str, Any]] = []
        categories_order = sorted(by_category)
        index = 0
        while len(selected) < limit and categories_order:
            progressed = False
            for category in list(categories_order):
                bucket = by_category.get(category) or []
                if not bucket:
                    categories_order.remove(category)
                    continue
                if index < len(bucket):
                    selected.append(bucket[index])
                    progressed = True
                    if len(selected) >= limit:
                        break
            if not progressed:
                break
            index += 1
        return selected
    finally:
        conn.close()


def _prepare_env(scratch: Path, skills_dir: str) -> None:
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
    parser.add_argument("--db", default=str(Path.home() / ".local/share/ctf-hunter-mcp/hunter.db"))
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--per-category", type=int, default=2)
    parser.add_argument("--categories", default="")
    parser.add_argument("--max-size-mb", type=float, default=15.0)
    parser.add_argument("--selection", default="newest", choices=["newest", "small", "automated"])
    parser.add_argument("--full-power", action="store_true")
    parser.add_argument("--allow-network", action="store_true", help="opt in to live target/web probes during replay")
    parser.add_argument("--max-techniques", type=int, default=12)
    parser.add_argument("--time-budget", type=int, default=40)
    parser.add_argument("--skills-dir", default=str(PROJECT / "skills"))
    parser.add_argument("--scratch", default="")
    parser.add_argument("--keep-scratch", action="store_true")
    parser.add_argument("--report", default=str(PROJECT / "benchmarks/results/corpus-evaluation.json"))
    args = parser.parse_args()

    categories = [item.strip().lower() for item in args.categories.split(",") if item.strip()]
    cases = _load_cases(
        Path(args.db).expanduser(),
        limit=max(1, args.limit),
        categories=categories,
        max_size_mb=max(0.1, args.max_size_mb),
        per_category=max(1, args.per_category),
        selection=args.selection,
    )
    scratch = (
        Path(args.scratch).expanduser().resolve()
        if args.scratch
        else Path(tempfile.mkdtemp(prefix="ctf-corpus-eval-"))
    )
    _prepare_env(scratch, args.skills_dir)
    from ctf_hunter_mcp import tools
    from ctf_hunter_mcp import tools_investigation as inv
    from ctf_hunter_mcp.runtime import get_runtime

    runtime = get_runtime()
    results = []
    started_all = time.perf_counter()
    for case in cases:
        expected = case.pop("expected_flag")
        case_dir = scratch / "input" / case["source_challenge_id"]
        case_dir.mkdir(parents=True, exist_ok=True)
        source_paths = []
        for file_info in case["files"]:
            target = case_dir / file_info["name"]
            shutil.copy2(file_info["path"], target)
            source_paths.append(str(target))
        started = time.perf_counter()
        record: dict[str, Any] = {
            "source_challenge_id": case["source_challenge_id"],
            "name": case["name"],
            "category": case["category"],
            "expected": _mask_flag(expected),
            "error": "",
        }
        try:
            submitted = tools.submit_challenge(
                name=case["name"],
                description=case["description"],
                category="auto",
                flag_regex=case["flag_regex"] or "",
                files=source_paths,
                scan_leads=False,
            )
            if not submitted.get("ok"):
                raise RuntimeError(f"submit failed: {submitted}")
            challenge_id = submitted["challenge_id"]
            analysis = tools.analyze_challenge(
                challenge_id, include_timeline=False, include_leads=False, include_pcap=False
            )
            started_solve = time.perf_counter()
            inv.investigation_bootstrap(challenge_id, scan=True)
            solve = tools.start_autonomous_solve(
                challenge_id,
                max_techniques=args.max_techniques,
                time_budget_seconds=args.time_budget,
                background=False,
                allow_network=bool(args.allow_network),
                allow_execution=False,
                stop_on_strong_candidate=True,
                full_power=bool(args.full_power),
            )
            solve_elapsed = time.perf_counter() - started_solve
            classification = analysis.get("classification") or {}
            candidates = tools.get_challenge(challenge_id)["candidates"]
            exact = any(
                item["value"] == expected and item["status"] != "rejected"
                for item in candidates
            )
            strong = any(
                item["value"] == expected
                and item["status"] in {"strong_candidate", "verified"}
                for item in candidates
            )
            steps = runtime.db.list_steps(solve.get("run_id", "")) if solve.get("ok") else []
            record.update({
                "classification": {
                    "primary": classification.get("primary", ""),
                    "secondary": classification.get("secondary", []),
                },
                "classification_correct": classification.get("primary") == case["category"],
                "recovered_any": exact,
                "recovered_strong": strong,
                "candidate_count": len(candidates),
                "run_status": ((solve.get("result") or {}).get("status") if solve else ""),
                "solve_ok": bool(solve.get("ok")),
                "executed_techniques": [
                    step["technique_id"]
                    for step in steps
                    if step.get("status") in {"ok", "no_signal", "failed", "timeout"}
                ],
                "solve_duration_s": round(solve_elapsed, 3),
            })
        except Exception as exc:  # noqa: BLE001
            record["error"] = f"{type(exc).__name__}: {exc}"[:800]
        record["duration_s"] = round(time.perf_counter() - started, 3)
        results.append(record)
        print(
            f"[corpus] {record['source_challenge_id']} {record['name'][:45]} "
            f"recovered={record.get('recovered_strong')} status={record.get('run_status','')} "
            f"time={record['duration_s']}s"
        )
    total = len(results)
    with_errors = [item for item in results if item.get("error")]
    valid = [item for item in results if not item.get("error")]
    recovered = [item for item in valid if item.get("recovered_any")]
    strong = [item for item in valid if item.get("recovered_strong")]
    classified = [item for item in valid if item.get("classification_correct")]
    by_category = {}
    for category in sorted({item["category"] for item in results}):
        subset = [item for item in results if item["category"] == category]
        by_category[category] = {
            "cases": len(subset),
            "recovered_strong": sum(1 for item in subset if item.get("recovered_strong")),
            "classification_correct": sum(
                1 for item in subset if item.get("classification_correct")
            ),
        }
    summary = {
        "cases": total,
        "cases_with_errors": len(with_errors),
        "recovered_any": len(recovered),
        "recovered_any_rate": round(len(recovered) / total, 4) if total else 0.0,
        "recovered_strong": len(strong),
        "recovered_strong_rate": round(len(strong) / total, 4) if total else 0.0,
        "classification_accuracy": round(len(classified) / total, 4) if total else 0.0,
        "mean_duration_s": (
            round(sum(item["duration_s"] for item in results) / total, 3) if total else 0.0
        ),
        "by_category": by_category,
    }
    report = {
        "benchmark": "ctf-hunter-real-corpus-replay",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "source_db": str(Path(args.db).expanduser()),
        "note": (
            "Local authorized challenge attachments replayed in an isolated scratch DB; "
            "expected flags are masked and only recovery booleans are reported."
        ),
        "summary": summary,
        "cases": results,
        "total_duration_s": round(time.perf_counter() - started_all, 3),
    }
    report_path = Path(args.report).expanduser().resolve()
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    if not args.scratch and not args.keep_scratch:
        shutil.rmtree(scratch, ignore_errors=True)
    print(json.dumps(summary, indent=2))
    print(f"report: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
