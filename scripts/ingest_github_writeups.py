#!/usr/bin/env python3
"""Batch-ingest public CTF write-ups into the ctf-hunter knowledge store.

Examples:

    python scripts/ingest_github_writeups.py \
        --repo /tmp/opencode/kb-repos/Aymwvn_CTF-Writeups --limit 0

    python scripts/ingest_github_writeups.py \
        --repo /tmp/opencode/kb-repos/ljagiello_ctf-skills \
        --mode technique --limit 100

The script never executes repository content. Markdown is parsed as data and
only derived methodology, commands and provenance are stored.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from ctf_hunter_mcp.config import Settings  # noqa: E402
from ctf_hunter_mcp.ingestion import (  # noqa: E402
    clone_github_repository,
    ingest_github_account,
    ingest_repository,
    repo_info,
)
from ctf_hunter_mcp.playbooks import PlaybookStore  # noqa: E402
from ctf_hunter_mcp.sources import (  # noqa: E402
    add_source,
    list_sources,
    remove_source,
    sync_sources,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo",
        action="append",
        default=[],
        help="Local checkout or https://github.com/owner/repo URL (repeatable).",
    )
    parser.add_argument(
        "--account",
        action="append",
        default=[],
        help="GitHub account whose CTF/write-up repositories should be discovered.",
    )
    parser.add_argument("--max-repos", type=int, default=10, help="Max repositories per account.")
    parser.add_argument("--limit-per-repo", type=int, default=10, help="Max imports per account repo.")
    parser.add_argument("--max-repo-kb", type=int, default=50000, help="Skip account repos larger than this.")
    parser.add_argument("--limit", type=int, default=0, help="Max imports per repo; 0 = all.")
    parser.add_argument(
        "--add-source",
        action="append",
        default=[],
        help="Register a GitHub account/repository for repeatable syncs.",
    )
    parser.add_argument(
        "--remove-source",
        action="append",
        default=[],
        help="Remove a configured source by source_id.",
    )
    parser.add_argument("--list-sources", action="store_true", help="List configured sources.")
    parser.add_argument(
        "--sync-sources",
        action="store_true",
        help="Sync all configured sources incrementally.",
    )
    parser.add_argument("--category", default="", help="Only import one category.")
    parser.add_argument(
        "--force-category",
        default="",
        help="Assign this category when the source has no category directory/metadata.",
    )
    parser.add_argument(
        "--include",
        default="",
        help="Only process paths matching this glob, e.g. '02-web/writeups/**'.",
    )
    parser.add_argument(
        "--include-scripts",
        action="store_true",
        help="Also import documented solve/exploit/recon scripts as playbooks.",
    )
    parser.add_argument(
        "--mode",
        choices=["auto", "writeup", "technique"],
        default="auto",
        help="Extraction mode. auto uses ctf-* directories as technique handbooks.",
    )
    parser.add_argument("--dry-run", action="store_true", help="Extract and validate without saving.")
    parser.add_argument("--reset", action="store_true", help="Ignore existing checkpoints for this run.")
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Fetch the latest commit for existing GitHub checkouts before processing.",
    )
    parser.add_argument("--report", default="", help="Write an aggregate JSON report to this path.")
    args = parser.parse_args()
    source_actions = bool(
        args.add_source
        or args.remove_source
        or args.list_sources
        or args.sync_sources
    )
    if not args.repo and not args.account and not source_actions:
        parser.error("provide --repo, --account, or a source action")

    settings = Settings()
    store = PlaybookStore(settings)
    reports = []
    for value in args.add_source:
        result = add_source(
            store,
            value,
            category=args.category,
            force_category=args.force_category,
            mode=args.mode,
            limit=args.limit,
            max_repos=args.max_repos,
            max_repo_kb=args.max_repo_kb,
            include=args.include,
            include_scripts=args.include_scripts,
        )
        print(f"source {result['action']}: {result['source']['source_id']} {value}")
    for source_id in args.remove_source:
        result = remove_source(store, source_id)
        print(f"source removed: {result['removed']}")
    if args.list_sources:
        print(json.dumps(list_sources(store), indent=2, ensure_ascii=False))
    if args.sync_sources:
        report = sync_sources(
            store,
            refresh=args.refresh,
            dry_run=args.dry_run,
            token=settings.github_token or "",
        )
        reports.append(report)
        print(
            "sources_configured={sources_configured} synced={sources_synced} "
            "failed={sources_failed}".format(**report)
        )
        if report.get("report_path"):
            print(f"report: {report['report_path']}")
    if not args.repo and not args.account:
        return 0
    for value in args.repo:
        source = Path(value).expanduser()
        if value.startswith(("http://", "https://")):
            if not value.startswith("https://github.com/"):
                print(f"SKIP unsupported URL: {value}", file=sys.stderr)
                continue
            try:
                source = clone_github_repository(
                    value,
                    settings.data_dir / "ingestion" / "repos",
                    refresh=args.refresh,
                )
            except Exception as exc:  # noqa: BLE001
                print(f"CLONE FAILED {value}: {exc}", file=sys.stderr)
                reports.append({"repository": value, "ok": False, "error": str(exc)})
                continue
        if not source.is_dir():
            print(f"SKIP missing repository: {source}", file=sys.stderr)
            reports.append({"repository": str(source), "ok": False, "error": "missing"})
            continue
        info = repo_info(source)
        print(f"\n== {info.repository} @ {info.commit[:10]} ({info.license}) ==")
        try:
            report = ingest_repository(
                store,
                source,
                limit=max(0, args.limit),
                category=args.category,
                force_category=args.force_category,
                mode=args.mode,
                include=args.include,
                include_scripts=args.include_scripts,
                dry_run=args.dry_run,
                reset=args.reset,
            )
        except Exception as exc:  # noqa: BLE001
            print(f"FAILED {info.repository}: {exc}", file=sys.stderr)
            reports.append({"repository": info.repository, "ok": False, "error": str(exc)})
            continue
        reports.append(report)
        print(
            "discovered={discovered} previewed={previewed} imported={imported} "
            "updated={updated} merged={merged} near_duplicates={near_duplicates} "
            "writeups={writeups} cached={cached} duplicates={duplicates} "
            "rejected={rejected}".format(**report)
        )
        for item in report.get("playbooks", [])[:8]:
            print(f"  + {item.get('category'):20} {item.get('name')}")
        if report.get("errors"):
            print(f"  errors: {len(report['errors'])}")
            for error in report["errors"][:3]:
                print(f"    - {error}")

    for account in args.account:
        print(f"\n== account {account} ==")
        try:
            report = ingest_github_account(
                store,
                account,
                max_repos=max(1, args.max_repos),
                limit_per_repo=max(0, args.limit_per_repo),
                max_repo_kb=max(1024, args.max_repo_kb),
                category=args.category,
                force_category=args.force_category,
                mode=args.mode,
                include=args.include,
                include_scripts=args.include_scripts,
                dry_run=args.dry_run,
                reset=args.reset,
                refresh=args.refresh,
                token=settings.github_token or "",
            )
            reports.append(report)
            print(
                "repos_discovered={repos_discovered} repos_ingested={repos_ingested} "
                "totals={totals}".format(**report)
            )
            for item in report.get("errors", [])[:3]:
                print(f"  error: {item}")
        except Exception as exc:  # noqa: BLE001
            print(f"FAILED account {account}: {exc}", file=sys.stderr)
            reports.append({"ok": False, "account": account, "error": str(exc)})

    aggregate = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "dry_run": args.dry_run,
        "mode": args.mode,
        "reports": reports,
        "totals": {
            key: sum(
                int(report.get(key, 0) or 0)
                + int((report.get("totals") or {}).get(key, 0) or 0)
                for report in reports
            )
            for key in (
                "discovered",
                "candidates",
                "previewed",
                "imported",
                "updated",
                "writeups",
                "cached",
                "language_skipped",
                "duplicates",
                "near_duplicates",
                "merged",
                "techniques_created",
                "techniques_updated",
                "unverified",
                "writeups_processed",
                "rejected",
                "static_checked",
                "static_passed",
                "static_failed",
            )
        },
    }
    if args.report:
        destination = Path(args.report).expanduser()
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(aggregate, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"\nreport: {destination}")
    print("\nTotals:", json.dumps(aggregate["totals"], sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
