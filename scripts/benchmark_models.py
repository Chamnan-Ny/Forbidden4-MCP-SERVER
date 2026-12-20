#!/usr/bin/env python3
"""Benchmark configured model provider profiles on local deterministic CTF tasks.

Calls provider endpoints declared in the profile file (OpenAI-compatible
/v1/chat/completions or Ollama /api/chat). Never fabricates results: profiles
without base_url or credentials report explicit errors. Outcomes can be recorded
into a SQLite database for ModelRouter adaptation.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "src"))

from ctf_hunter_mcp.db import Database  # noqa: E402
from ctf_hunter_mcp.model_benchmark import (  # noqa: E402
    MODEL_BENCHMARK_TASKS,
    load_env_profiles,
    load_opencode_profiles,
    redact_secrets,
    render_model_benchmark_markdown,
    run_model_benchmark,
)
from ctf_hunter_mcp.model_router import load_profiles  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profiles", default=str(PROJECT / "config" / "model_profiles.json"))
    parser.add_argument("--profile", action="append", default=[])
    parser.add_argument("--task-ids", default="")
    parser.add_argument("--max-tasks", type=int, default=0)
    parser.add_argument("--max-tokens", type=int, default=256)
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument("--no-fallback", action="store_true")
    parser.add_argument("--record-db", default="")
    parser.add_argument("--report-dir", default=str(PROJECT / "reports"))
    parser.add_argument("--json-out", default="")
    parser.add_argument("--list-tasks", action="store_true")
    parser.add_argument("--from-opencode", action="store_true")
    parser.add_argument("--from-env", action="store_true")
    parser.add_argument(
        "--opencode-config",
        default=str(Path.home() / ".config" / "opencode" / "opencode.json"),
    )
    parser.add_argument("--opencode-provider", action="append", default=[])
    parser.add_argument("--model-filter", default="")
    args = parser.parse_args()
    if args.list_tasks:
        print(json.dumps([
            {"id": task["id"], "task_type": task["task_type"], "category": task["category"],
             "complexity": task["complexity"]}
            for task in MODEL_BENCHMARK_TASKS
        ], indent=2))
        return 0
    profile_path = Path(args.profiles).expanduser()
    profiles = load_profiles(profile_path)
    discovery: dict | None = None
    discoveries: dict[str, dict] = {}
    profile_sources = [str(profile_path.resolve())] if profile_path.is_file() else []
    if args.from_env:
        env_profiles, env_discovery = load_env_profiles()
        profiles = {**env_profiles, **profiles}
        profile_sources.append("env")
        discoveries["environment"] = env_discovery
    if args.from_opencode:
        oc_profiles, oc_discovery = load_opencode_profiles(
            args.opencode_config,
            providers=args.opencode_provider,
            model_filter=args.model_filter,
        )
        profiles = {**oc_profiles, **profiles}
        profile_sources.append(f"opencode:{Path(args.opencode_config).expanduser()}")
        discoveries["opencode"] = oc_discovery
    if len(discoveries) == 1:
        discovery = next(iter(discoveries.values()))
    elif discoveries:
        discovery = discoveries
    db = None
    if args.record_db:
        db = Database(Path(args.record_db))
    task_ids = [item.strip() for item in args.task_ids.split(",") if item.strip()]
    report = run_model_benchmark(
        profiles,
        profile_names=args.profile or None,
        task_ids=task_ids or None,
        max_tasks=max(args.max_tasks, 0),
        max_tokens=max(1, min(args.max_tokens, 4096)),
        timeout=max(1, min(args.timeout, 300)),
        allow_fallback=not args.no_fallback,
        db=db,
    )
    secrets = [
        str(os.environ.get(str(profile.get("api_key_env") or "")) or "")
        for profile in profiles.values()
    ]
    report = redact_secrets(report, secrets)
    reports_dir = Path(args.report_dir).expanduser().resolve()
    reports_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    json_path = reports_dir / f"model-benchmark-{stamp}.json"
    md_path = reports_dir / f"model-benchmark-{stamp}.md"
    if profile_sources:
        report["profile_file"] = profile_sources[0]
        report["profile_sources"] = profile_sources
    if discovery is not None:
        report["discovery"] = discovery
    report = redact_secrets(report, secrets)
    serialized = json.dumps(report, indent=2, ensure_ascii=False)
    json_path.write_text(serialized, encoding="utf-8")
    md_path.write_text(render_model_benchmark_markdown(report), encoding="utf-8")
    if args.json_out:
        out = Path(args.json_out).expanduser().resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(serialized, encoding="utf-8")
    summary = redact_secrets({
        "ok": not bool(report.get("error")),
        "configured": bool(report.get("configured")),
        "tasks": report.get("tasks", 0),
        "profiles": {
            name: {key: value for key, value in data.items() if key != "results"}
            for name, data in report.get("profiles", {}).items()
        },
        "ranking": report.get("ranking", []),
        "best_profile": report.get("best_profile", ""),
        "error": report.get("error", ""),
        "discovery": discovery or {},
        "report_paths": {"json": str(json_path), "markdown": str(md_path)},
    }, secrets)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
