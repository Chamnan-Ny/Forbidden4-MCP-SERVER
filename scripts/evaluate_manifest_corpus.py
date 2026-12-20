#!/usr/bin/env python3
"""Evaluate a local manifest-based CTF corpus (offline or loopback live labs).

Security properties:
- Expected flags are compared only by their stored SHA-256 hash; reports never
  include raw expected or candidate flag values.
- Offline cases are solved with ``allow_network=False``.
- Live cases require ``--allow-network`` and may only target loopback
  (127.0.0.1/localhost/::1) lab services; external platforms are refused.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "src"))
LOOPBACK_HOSTS = {"127.0.0.1", "localhost", "::1"}


def _sha256(value: str) -> str:
    return hashlib.sha256(str(value).encode("utf-8")).hexdigest()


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


def _resolve_file(raw: str, manifest_dir: Path) -> Path:
    candidate = Path(raw).expanduser()
    if candidate.is_absolute():
        return candidate
    first = manifest_dir / candidate
    if first.is_file():
        return first.resolve()
    second = PROJECT / candidate
    if second.is_file():
        return second.resolve()
    return first.resolve()


def _loopback_target(target: str) -> bool:
    parsed = urlparse(target)
    if parsed.scheme in {"http", "https"}:
        return (parsed.hostname or "").lower() in LOOPBACK_HOSTS
    if parsed.scheme == "tcp":
        return (parsed.hostname or "").lower() in LOOPBACK_HOSTS
    # host:port form
    host = target.rsplit(":", 1)[0] if ":" in target else target
    return host.strip("[]").lower() in LOOPBACK_HOSTS


def _select_cases(
    manifest: dict[str, Any],
    *,
    categories: list[str],
    case_ids: set[str],
    modes: list[str],
    limit: int,
    per_category: int,
    max_size_mb: float,
) -> list[dict[str, Any]]:
    manifest_dir = Path(manifest["_manifest_path"]).parent
    buckets: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for case in manifest.get("cases", []):
        if not isinstance(case, dict):
            continue
        mode = str(case.get("mode") or "offline").lower()
        if modes and mode not in modes:
            continue
        category = str(case.get("category") or "misc").lower()
        if categories and category not in categories:
            continue
        case_id = str(case.get("id") or "")
        if case_ids and case_id not in case_ids:
            continue
        files = []
        total = 0
        ok = True
        for raw in case.get("files") or []:
            path = _resolve_file(str(raw), manifest_dir)
            if not path.is_file():
                ok = False
                break
            total += path.stat().st_size
            files.append(path)
        if not ok:
            continue
        if total > max_size_mb * 1024 * 1024:
            continue
        item = {**case, "_files": files, "_total_size": total}
        if len(buckets[category]) < per_category:
            buckets[category].append(item)
    selected: list[dict[str, Any]] = []
    ordered = sorted(buckets)
    index = 0
    while len(selected) < limit and ordered:
        progressed = False
        for category in list(ordered):
            bucket = buckets.get(category) or []
            if not bucket:
                ordered.remove(category)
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


def _mask_expected(expected: dict[str, Any]) -> dict[str, Any]:
    return {
        "prefix": expected.get("prefix", ""),
        "length": expected.get("length", 0),
        "sha256_10": str(expected.get("sha256", ""))[:10],
    }


def run_manifest(
    manifest_path: Path,
    *,
    categories: list[str],
    case_ids: list[str],
    modes: list[str],
    limit: int,
    per_category: int,
    max_size_mb: float,
    max_techniques: int,
    time_budget: int,
    allow_network: bool,
    skills_dir: str,
    scratch_arg: str,
    keep_scratch: bool,
) -> dict[str, Any]:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["_manifest_path"] = str(manifest_path.resolve())
    live_cases = [
        case for case in manifest.get("cases", [])
        if str(case.get("mode") or "offline").lower() == "live"
    ]
    if live_cases and not allow_network:
        # Skip live cases unless explicitly opted in.
        modes = [mode for mode in (modes or ["offline", "live"]) if mode != "live"]
        if not modes:
            raise SystemExit("live cases require --allow-network")
    for case in live_cases:
        target = str(case.get("target") or "")
        if not target or not _loopback_target(target):
            raise SystemExit(
                f"refusing non-loopback live target for {case.get('id')}: {target!r}; "
                "this harness only runs local loopback labs"
            )
    cases = _select_cases(
        manifest,
        categories=categories,
        case_ids=set(case_ids),
        modes=modes,
        limit=limit if limit > 0 else 10**9,
        per_category=per_category,
        max_size_mb=max_size_mb,
    )
    scratch = (
        Path(scratch_arg).expanduser().resolve()
        if scratch_arg
        else Path(tempfile.mkdtemp(prefix="ctf-manifest-eval-"))
    )
    scratch.mkdir(parents=True, exist_ok=True)
    _prepare_env(scratch, skills_dir)

    from ctf_hunter_mcp import tools
    from ctf_hunter_mcp import tools_investigation as inv
    from ctf_hunter_mcp.runtime import get_runtime

    runtime = get_runtime()
    records: list[dict[str, Any]] = []
    started_all = time.perf_counter()
    for case in cases:
        case_id = str(case.get("id") or "")
        expected = case.get("expected") or {}
        expected_sha = str(expected.get("sha256") or "").lower()
        if len(expected_sha) != 64:
            records.append({
                "id": case_id, "name": case.get("name"), "category": case.get("category"),
                "mode": case.get("mode", "offline"), "error": "missing_expected_sha256",
                "recovered_any": False, "recovered_strong": False,
            })
            continue
        case_dir = scratch / "input" / case_id.replace("/", "_")
        case_dir.mkdir(parents=True, exist_ok=True)
        source_paths: list[str] = []
        for index, path in enumerate(case.get("_files") or []):
            target = case_dir / f"{index:02d}_{path.name}"
            shutil.copy2(path, target)
            source_paths.append(str(target))
        started = time.perf_counter()
        record: dict[str, Any] = {
            "id": case_id,
            "name": case.get("name", ""),
            "category": str(case.get("category") or "misc").lower(),
            "mode": str(case.get("mode") or "offline").lower(),
            "source": case.get("source", ""),
            "expected": _mask_expected(expected),
            "error": "",
        }
        try:
            network_enabled = bool(allow_network and record["mode"] == "live")
            submitted = tools.submit_challenge(
                name=str(case.get("name") or case_id),
                description=str(case.get("description") or ""),
                category="auto",
                flag_regex=str(case.get("flag_regex") or ""),
                files=source_paths,
                target=str(case.get("target") or "") if network_enabled else "",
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
                max_techniques=max_techniques,
                time_budget_seconds=time_budget,
                background=False,
                allow_network=network_enabled,
                allow_execution=False,
                stop_on_strong_candidate=True,
                full_power=False,
            )
            solve_elapsed = time.perf_counter() - started_solve
            classification = analysis.get("classification") or {}
            candidates = tools.get_challenge(challenge_id)["candidates"]
            matches = [item for item in candidates if _sha256(str(item.get("value") or "")) == expected_sha]
            exact = any(item.get("status") != "rejected" for item in matches)
            strong = any(item.get("status") in {"strong_candidate", "verified"} for item in matches)
            false_strong = sum(
                1
                for item in candidates
                if item.get("status") in {"strong_candidate", "verified"}
                and _sha256(str(item.get("value") or "")) != expected_sha
            )
            steps = runtime.db.list_steps(solve.get("run_id", "")) if solve.get("ok") else []
            record.update({
                "classification": {
                    "primary": classification.get("primary", ""),
                    "secondary": classification.get("secondary", []),
                },
                "classification_correct": classification.get("primary") == record["category"],
                "recovered_any": exact,
                "recovered_strong": strong,
                "false_strong_candidates": false_strong,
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
        records.append(record)
        print(
            f"[{len(records):3}/{len(cases)}] {record['mode']:7} {record['category']:9} "
            f"strong={record.get('recovered_strong')} any={record.get('recovered_any')} "
            f"{record['name'][:48]}",
            file=sys.stderr,
        )
    total_duration = round(time.perf_counter() - started_all, 3)
    if not keep_scratch:
        shutil.rmtree(scratch, ignore_errors=True)

    total = len(records)
    strong = [item for item in records if item.get("recovered_strong")]
    any_recovered = [item for item in records if item.get("recovered_any")]
    by_category: dict[str, dict[str, Any]] = {}
    for category in sorted({item["category"] for item in records}):
        subset = [item for item in records if item["category"] == category]
        by_category[category] = {
            "cases": len(subset),
            "recovered_any": sum(1 for item in subset if item.get("recovered_any")),
            "recovered_strong": sum(1 for item in subset if item.get("recovered_strong")),
            "classification_correct": sum(1 for item in subset if item.get("classification_correct")),
            "mean_duration_s": round(
                sum(float(item.get("duration_s") or 0) for item in subset) / max(1, len(subset)), 3
            ),
        }
    summary = {
        "cases": total,
        "cases_with_errors": sum(1 for item in records if item.get("error")),
        "recovered_any": len(any_recovered),
        "recovered_any_rate": round(len(any_recovered) / max(1, total), 4),
        "recovered_strong": len(strong),
        "recovered_strong_rate": round(len(strong) / max(1, total), 4),
        "classification_accuracy": round(
            sum(1 for item in records if item.get("classification_correct")) / max(1, total), 4
        ),
        "false_strong_candidates": sum(int(item.get("false_strong_candidates") or 0) for item in records),
        "mean_duration_s": round(
            sum(float(item.get("duration_s") or 0) for item in records) / max(1, total), 3
        ),
        "by_category": by_category,
    }
    report = {
        "benchmark": "ctf-hunter-local-manifest-corpus",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "manifest": str(manifest_path.resolve()),
        "note": (
            "Local-only benchmark; no external platform or remote service is contacted. "
            "Expected flags are stored as hashes and never written into the report."
        ),
        "summary": summary,
        "total_duration_s": total_duration,
        "cases": records,
    }
    return report


def render_markdown(report: dict[str, Any]) -> str:
    summary = report["summary"]
    lines = [
        "# Local manifest corpus evaluation",
        "",
        f"- Manifest: `{report['manifest']}`",
        f"- Cases: **{summary['cases']}**",
        f"- Strong recovery: **{summary['recovered_strong']}/{summary['cases']} "
        f"({summary['recovered_strong_rate'] * 100:.2f}%)**",
        f"- Any non-rejected recovery: **{summary['recovered_any']}/{summary['cases']} "
        f"({summary['recovered_any_rate'] * 100:.2f}%)**",
        f"- Classification accuracy: **{summary['classification_accuracy'] * 100:.2f}%**",
        f"- Mean duration: **{summary['mean_duration_s']:.2f} s**",
        f"- False strong candidates: **{summary['false_strong_candidates']}**",
        "",
        "| Category | Cases | Strong | Any | Classification | Mean s |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for category, item in summary["by_category"].items():
        lines.append(
            f"| {category} | {item['cases']} | {item['recovered_strong']} | "
            f"{item['recovered_any']} | {item['classification_correct']}/{item['cases']} | "
            f"{item['mean_duration_s']:.2f} |"
        )
    lines += ["", "Per-case results:", "", "| ID | Mode | Category | Strong | Any | Duration s |",
              "|---|---|---|---:|---:|---:|"]
    for item in report["cases"]:
        lines.append(
            f"| `{item.get('id')}` | {item.get('mode','')} | {item.get('category','')} | "
            f"{'yes' if item.get('recovered_strong') else 'no'} | "
            f"{'yes' if item.get('recovered_any') else 'no'} | "
            f"{item.get('duration_s', 0):.2f} |"
        )
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", default=str(PROJECT / "benchmarks/corpus/manifest.json"))
    parser.add_argument("--categories", default="")
    parser.add_argument("--case-ids", default="")
    parser.add_argument("--modes", default="", help="comma-separated offline/live filter")
    parser.add_argument("--limit", type=int, default=0, help="0 means no limit")
    parser.add_argument("--per-category", type=int, default=1000)
    parser.add_argument("--max-size-mb", type=float, default=64.0)
    parser.add_argument("--max-techniques", type=int, default=12)
    parser.add_argument("--time-budget", type=int, default=40)
    parser.add_argument("--allow-network", action="store_true",
                        help="required for loopback live lab cases; offline cases stay offline")
    parser.add_argument("--skills-dir", default=str(PROJECT / "skills"))
    parser.add_argument("--scratch", default="")
    parser.add_argument("--keep-scratch", action="store_true")
    parser.add_argument("--report", default=str(PROJECT / "benchmarks/results/corpus-local-manifest.json"))
    args = parser.parse_args(argv)
    categories = [item.strip().lower() for item in args.categories.split(",") if item.strip()]
    case_ids = [item.strip() for item in args.case_ids.split(",") if item.strip()]
    modes = [item.strip().lower() for item in args.modes.split(",") if item.strip()]
    report = run_manifest(
        Path(args.manifest).expanduser().resolve(),
        categories=categories,
        case_ids=case_ids,
        modes=modes,
        limit=max(0, args.limit),
        per_category=max(1, args.per_category),
        max_size_mb=max(0.1, args.max_size_mb),
        max_techniques=max(1, args.max_techniques),
        time_budget=max(10, args.time_budget),
        allow_network=bool(args.allow_network),
        skills_dir=args.skills_dir,
        scratch_arg=args.scratch,
        keep_scratch=bool(args.keep_scratch),
    )
    report_path = Path(args.report).expanduser().resolve()
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    markdown_path = report_path.with_suffix(".md")
    markdown_path.write_text(render_markdown(report), encoding="utf-8")
    print(json.dumps(report["summary"], indent=2))
    print(f"report: {report_path}")
    print(f"markdown: {markdown_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
