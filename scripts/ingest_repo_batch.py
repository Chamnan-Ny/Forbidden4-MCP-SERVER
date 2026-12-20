#!/usr/bin/env python3
"""Batch-ingest GitHub CTF repositories through the existing pipeline.

Each repository is checked out sparsely (docs, scripts, data) so large binary
challenge assets are not downloaded. The checkout is then handed to the normal
``ingest_repository`` function, which keeps provenance, checkpoints, hashes,
quality gates, deduplication, and validation behaviour unchanged.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ctf_hunter_mcp.config import get_settings  # noqa: E402
from ctf_hunter_mcp.ingestion import ingest_repository  # noqa: E402
from ctf_hunter_mcp.playbooks import PlaybookStore  # noqa: E402

SPARSE_PATTERNS = [
    "**/*.md", "**/*.MD", "**/*.markdown", "**/*.Markdown", "**/*.mdx", "**/*.MDX",
    "**/*.rst", "**/*.RST", "**/*.adoc", "**/*.ADOC",
    "**/*.txt", "**/*.TXT", "**/*.pdf", "**/*.PDF", "**/*.html", "**/*.HTML",
    "**/*.htm", "**/*.HTM",
    "**/*.py", "**/*.PY", "**/*.sh", "**/*.bash", "**/*.sage", "**/*.c", "**/*.cc",
    "**/*.cpp", "**/*.h", "**/*.hpp", "**/*.rs", "**/*.go", "**/*.js",
    "**/*.ts", "**/*.sol", "**/*.java", "**/*.rb", "**/*.php",
    "**/*.yml", "**/*.yaml", "**/*.toml", "**/*.json", "**/*.ipynb",
    "**/*.csv", "LICENSE*", "COPYING*", "NOTICE*",
]


def _run(cmd: list[str], timeout: int) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd, capture_output=True, text=True, timeout=timeout, check=False
    )


def checkout(repo: str, root: Path, *, refresh: bool) -> Path:
    owner, name = repo.split("/", 1)
    dest = root / f"{owner}_{name}"
    if dest.is_dir():
        if refresh:
            fetched = _run(
                ["git", "-C", str(dest), "fetch", "--depth", "1", "origin"], 600
            )
            if fetched.returncode != 0:
                raise RuntimeError(f"fetch failed: {fetched.stderr.strip()[:200]}")
            reset = _run(
                ["git", "-C", str(dest), "reset", "--hard", "FETCH_HEAD"], 120
            )
            if reset.returncode != 0:
                raise RuntimeError(f"reset failed: {reset.stderr.strip()[:200]}")
        return dest
    root.mkdir(parents=True, exist_ok=True)
    clone = _run(
        [
            "git", "clone", "--depth", "1", "--filter=blob:none", "--sparse",
            f"https://github.com/{repo}.git", str(dest),
        ],
        900,
    )
    if clone.returncode != 0:
        shutil.rmtree(dest, ignore_errors=True)
        raise RuntimeError(f"clone failed: {clone.stderr.strip()[:300]}")
    sparse = _run(
        ["git", "-C", str(dest), "sparse-checkout", "set", "--no-cone", *SPARSE_PATTERNS],
        600,
    )
    if sparse.returncode != 0:
        raise RuntimeError(f"sparse checkout failed: {sparse.stderr.strip()[:300]}")
    return dest


def one(repo: str, args: argparse.Namespace) -> int:
    settings = get_settings()
    store = PlaybookStore(settings)
    started = time.time()
    result: dict
    try:
        dest = checkout(
            repo,
            settings.data_dir / "ingestion" / "repos_sparse",
            refresh=args.refresh,
        )
        report = ingest_repository(
            store,
            dest,
            limit=max(0, args.limit),
            mode="auto",
            include_scripts=not args.no_scripts,
            include_documents=True,
            max_document_mb=args.max_document_mb,
            ocr="auto",
            dry_run=False,
        )
        report["batch_ok"] = bool(report.get("ok", True))
        report["batch_repository"] = repo
        report["batch_checkout"] = str(dest)
        result = report
    except Exception as exc:  # noqa: BLE001 - one bad repo must not stop the batch
        result = {
            "ok": False,
            "batch_ok": False,
            "batch_repository": repo,
            "error": f"{type(exc).__name__}: {exc}",
            "traceback": traceback.format_exc()[-2000:],
        }
    result["batch_duration_seconds"] = round(time.time() - started, 1)
    out = Path(args.report_dir) / f"{repo.replace('/', '_')}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    summary = {
        "repository": repo,
        "ok": result.get("batch_ok", False),
        "discovered": result.get("discovered", 0),
        "candidates": result.get("candidates", 0),
        "imported": result.get("imported", 0),
        "updated": result.get("updated", 0),
        "duplicates": result.get("duplicates", 0),
        "rejected": result.get("rejected", 0),
        "scripts": result.get("scripts_discovered", 0),
        "pdf": result.get("pdf_discovered", 0),
        "html": result.get("html_discovered", 0),
        "error": result.get("error", ""),
        "seconds": result["batch_duration_seconds"],
    }
    print(json.dumps(summary, ensure_ascii=False), flush=True)
    return 0 if result.get("batch_ok") else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--one", default="")
    parser.add_argument("--repos", default="")
    parser.add_argument("--report-dir", default=str(ROOT / "reports" / "github-ingestion-2026-11-27"))
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--max-document-mb", type=int, default=50)
    parser.add_argument("--timeout", type=int, default=1800)
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--no-scripts", action="store_true")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()

    if args.one:
        return one(args.one, args)

    repos = [
        line.strip()
        for line in Path(args.repos).read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    summary = []
    for repo in repos:
        out = Path(args.report_dir) / f"{repo.replace('/', '_')}.json"
        if args.resume and out.is_file():
            try:
                data = json.loads(out.read_text())
                if data.get("batch_ok"):
                    print(json.dumps({"repository": repo, "skipped": "already_done"}))
                    continue
            except Exception:
                pass
        print(f"=== {repo} ===", flush=True)
        try:
            proc = subprocess.run(
                [sys.executable, str(Path(__file__).resolve()), "--one", repo,
                 "--report-dir", args.report_dir, "--limit", str(args.limit),
                 "--max-document-mb", str(args.max_document_mb)]
                + (["--refresh"] if args.refresh else [])
                + (["--no-scripts"] if args.no_scripts else []),
                capture_output=True, text=True, timeout=args.timeout, check=False,
            )
            line = (proc.stdout or "").strip().splitlines()
            if line:
                print(line[-1], flush=True)
            else:
                print(json.dumps({"repository": repo, "ok": False,
                                  "error": (proc.stderr or "no output")[-300:]}), flush=True)
        except subprocess.TimeoutExpired:
            print(json.dumps({"repository": repo, "ok": False, "error": "timeout"}), flush=True)
        except Exception as exc:  # noqa: BLE001
            print(json.dumps({"repository": repo, "ok": False, "error": str(exc)[:200]}), flush=True)

    files = sorted(Path(args.report_dir).glob("*.json"))
    for path in files:
        try:
            data = json.loads(path.read_text())
        except Exception:
            continue
        summary.append(
            {
                "repository": data.get("batch_repository", path.stem),
                "ok": data.get("batch_ok", False),
                "discovered": data.get("discovered", 0),
                "candidates": data.get("candidates", 0),
                "imported": data.get("imported", 0),
                "updated": data.get("updated", 0),
                "duplicates": data.get("duplicates", 0),
                "rejected": data.get("rejected", 0),
                "seconds": data.get("batch_duration_seconds", 0),
                "error": data.get("error", ""),
            }
        )
    Path(args.report_dir).mkdir(parents=True, exist_ok=True)
    (Path(args.report_dir) / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(json.dumps({"repos": len(summary),
                      "imported": sum(x["imported"] for x in summary),
                      "updated": sum(x["updated"] for x in summary),
                      "duplicates": sum(x["duplicates"] for x in summary),
                      "failed": sum(1 for x in summary if not x["ok"])}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
