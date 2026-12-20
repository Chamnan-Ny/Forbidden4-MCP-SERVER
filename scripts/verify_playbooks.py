#!/usr/bin/env python3
"""Batch runtime smoke-test for imported playbooks.

Only snippets that are self-contained, use libraries shipped in the solver
image, and have no file/network side effects are candidates. Each candidate is
executed in the *same* networkless, read-only Docker sandbox used by
``sandbox_validate_playbook``. Success is recorded as ``tested`` (surfaced as
``partially_verified``), never as ``verified``: a smoke test is not a full
challenge reproduction.

Failures are written to the report only; they never downgrade an existing
playbook or increment its failure counter.
"""

from __future__ import annotations

import argparse
import ast
import builtins
import json
import re
import sqlite3
import sys
import time
import warnings
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ctf_hunter_mcp.config import get_settings  # noqa: E402
from ctf_hunter_mcp.ingestion import sanitize_text  # noqa: E402
from ctf_hunter_mcp.playbooks import (  # noqa: E402
    PlaybookStore,
    redact_flags,
)
from ctf_hunter_mcp.solver import SolverRunner  # noqa: E402

# Modules present in ctf-hunter-solver:latest (verified with pip list).
SAFE_IMPORTS = {
    "abc", "angr", "array", "base64", "binascii", "bisect", "builtins",
    "capstone", "cmath", "codecs", "collections", "copy", "Crypto",
    "dataclasses", "datetime", "decimal", "enum", "fractions", "functools",
    "gzip", "hashlib", "heapq", "hmac", "io", "itertools", "json", "math",
    "operator", "pathlib", "pprint", "pwn", "random", "re", "ropper",
    "secrets", "string", "struct", "sympy", "sys", "textwrap", "time",
    "traceback", "typing", "unicodedata", "uuid", "z3", "zlib",
}

# External inputs, networking, and code execution are out of scope for an
# unattended smoke test.
DENY_RE = re.compile(
    r"\b(subprocess|os\.system|os\.popen|socket|requests|urllib|http\.client|"
    r"shutil\.rmtree|eval|exec|__import__)\b"
    r"|open\s*\(|Path\s*\(|read_text|read_bytes"
    r"|pwn\.remote|\bremote\s*\(|\bprocess\s*\(|\bconnect\s*\("
    r"|curl\s|wget\s|\bnc\s"
)
PLACEHOLDER_RE = re.compile(
    r"(\.\.\.|\[\.\.\.\]|<\s*[A-Za-z_][A-Za-z0-9_ ]*\s*>)"
)
CATEGORY_PRIORITY = {
    "web": 0, "pwn": 1, "forensics": 2, "crypto": 3,
    "reverse": 4, "misc": 5, "stego": 6, "osint": 7,
}
TYPE_PRIORITY = {"technique": 0, "challenge": 1, "script": 2}


def _defined_names(tree: ast.AST) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Param)):
            names.add(node.id)
        elif isinstance(node, ast.arg):
            names.add(node.arg)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                names.add(alias.asname or alias.name.split(".")[0])
        elif isinstance(node, ast.ExceptHandler) and node.name:
            names.add(node.name)
        elif isinstance(node, (ast.Global, ast.Nonlocal)):
            names.update(node.names)
    return names


def _imports(tree: ast.AST) -> set[str]:
    roots: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            roots.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            roots.add((node.module or "").split(".")[0])
    return {root for root in roots if root}


def _has_effect(tree: ast.AST) -> bool:
    """True when the module does more than import and define symbols."""
    for node in tree.body:
        if isinstance(
            node,
            (
                ast.Import, ast.ImportFrom, ast.FunctionDef, ast.AsyncFunctionDef,
                ast.ClassDef, ast.Assign, ast.AnnAssign,
            ),
        ):
            continue
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            continue
        return True
    return False


def classify_snippet(code: str) -> str:
    """Return ``ok`` or a short rejection reason."""
    if DENY_RE.search(code):
        return "unsafe"
    if PLACEHOLDER_RE.search(code):
        return "placeholder"
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            tree = ast.parse(code)
    except SyntaxError:
        return "syntax"
    used = {
        node.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
    }
    if used - (_defined_names(tree) | set(dir(builtins))):
        return "undefined"
    if _imports(tree) - SAFE_IMPORTS:
        return "import"
    return "ok"


def first_python_step(playbook: dict[str, Any]) -> dict[str, Any] | None:
    for step in playbook.get("steps") or []:
        code = str(step.get("code") or "").strip()
        if code and str(step.get("language") or "python").lower() in {"python", "py", "python3"}:
            return step
    return None


def score(playbook: dict[str, Any], step: dict[str, Any]) -> tuple:
    code = str(step.get("code") or "")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        tree = ast.parse(code)
    return (
        TYPE_PRIORITY.get(str(playbook.get("playbook_type") or ""), 3),
        CATEGORY_PRIORITY.get(str(playbook.get("category") or "misc"), 9),
        -1 if _has_effect(tree) else 0,
        -len(code),
    )


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_candidates(store: PlaybookStore, types: set[str], categories: set[str]) -> list[tuple]:
    with store._connect() as conn:
        rows = conn.execute(
            "select doc_id, metadata_json from documents where kind='playbook'"
        ).fetchall()
    candidates: list[tuple] = []
    reasons: Counter[str] = Counter()
    seen: set[str] = set()
    for row in rows:
        meta = json.loads(row["metadata_json"])
        if types and str(meta.get("playbook_type") or "") not in types:
            reasons["type"] += 1
            continue
        if categories and str(meta.get("category") or "") not in categories:
            reasons["category"] += 1
            continue
        pid = str(meta.get("id") or "")
        if not pid or pid in seen:
            continue
        verification = meta.get("verification") or {}
        if str(verification.get("status") or "") in {"tested", "verified"}:
            reasons["already_tested"] += 1
            continue
        step = first_python_step(meta)
        if not step:
            reasons["no_python_step"] += 1
            continue
        verdict = classify_snippet(str(step["code"]).strip())
        if verdict != "ok":
            reasons[verdict] += 1
            continue
        seen.add(pid)
        candidates.append((score(meta, step), pid, meta, step))
    candidates.sort(key=lambda item: item[0])
    print(f"  rejected: {dict(reasons)}", file=sys.stderr)
    return candidates


def persist_success(
    store: PlaybookStore,
    playbook: dict[str, Any],
    step: dict[str, Any],
    solver: dict[str, Any],
    note: str,
    *,
    mode: str,
    stdout_bytes: int,
    stderr_bytes: int,
) -> dict[str, Any]:
    # Deliberately do not persist raw stdout: challenge solvers often print the
    # answer, and batch evidence only needs to prove that the snippet executed.
    evidence = (
        f"exit=0; duration_ms={solver.get('duration_ms')}; "
        f"stdout_bytes={stdout_bytes}; stderr_bytes={stderr_bytes}; mode={mode}"
    )
    book = store.get_playbook(playbook["id"]) or dict(playbook)
    verification = dict(book.get("verification") or {})
    verification.update(
        {
            "status": "tested",
            "tested": True,
            "notes": note,
            "evidence": evidence,
            "updated_at": now_iso(),
        }
    )
    book["verification"] = verification
    book["validation_status"] = "partially_verified"
    book["validation_notes"] = note
    source = dict(book.get("source") or {})
    runs = list(source.get("validation_runs") or [])
    runs.append(
        {
            "run_id": solver.get("run_id"),
            "step_id": step.get("id"),
            "exit_code": solver.get("exit_code"),
            "timed_out": solver.get("timed_out"),
            "network": "none",
            "duration_ms": solver.get("duration_ms"),
            "at": verification["updated_at"],
        }
    )
    source["validation_runs"] = runs[-10:]
    book["source"] = source
    saved = store.save_playbook(book)
    store.record_outcome(
        book["id"],
        step_id=str(step.get("id") or ""),
        status="success",
        notes=note,
    )
    return saved


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit-successes", type=int, default=150)
    parser.add_argument("--max-attempts", type=int, default=260)
    parser.add_argument("--timeout", type=int, default=20)
    parser.add_argument("--categories", default="")
    parser.add_argument("--types", default="technique,challenge,script")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--report-dir", default=str(ROOT / "reports"))
    args = parser.parse_args()

    types = {item.strip() for item in args.types.split(",") if item.strip()}
    categories = {item.strip() for item in args.categories.split(",") if item.strip()}
    settings = get_settings()
    store = PlaybookStore(settings)
    runner = SolverRunner(settings)

    print("Loading candidates...", file=sys.stderr)
    candidates = load_candidates(store, types, categories)
    print(f"Candidates: {len(candidates)}", file=sys.stderr)
    if args.dry_run:
        for rank, (sc, pid, meta, step) in enumerate(candidates[:30], 1):
            print(f"{rank:3} {meta.get('category','?'):9} {meta.get('playbook_type','?'):9} {pid}")
        print(f"... {len(candidates)} total", file=sys.stderr)
        return 0

    campaign_id = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    started_at = now_iso()
    results: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    per_category: dict[str, Counter[str]] = defaultdict(Counter)
    successes = attempts = 0

    for sc, pid, meta, step in candidates:
        if successes >= args.limit_successes or attempts >= args.max_attempts:
            break
        attempts += 1
        category = str(meta.get("category") or "misc")
        per_category[category]["attempted"] += 1
        code = str(step["code"]).strip()
        workspace = settings.data_dir / "validation" / pid
        workspace.mkdir(parents=True, exist_ok=True)
        challenge = {
            "id": f"verify-{pid}",
            "name": str(meta.get("name") or pid),
            "workspace": str(workspace),
            "flag_regex": "",
        }
        started = time.monotonic()
        try:
            solver = runner.run(
                challenge,
                code=code,
                language="python",
                timeout_seconds=max(5, args.timeout),
                network="none",
            )
        except Exception as exc:  # noqa: BLE001 - report and continue
            failures.append({"id": pid, "reason": f"solver_error: {exc}"})
            per_category[category]["error"] += 1
            continue
        duration_ms = int((time.monotonic() - started) * 1000)
        ok = solver.get("exit_code") == 0 and not solver.get("timed_out")
        stdout = redact_flags(sanitize_text(solver.get("stdout", ""))).strip()
        stderr = redact_flags(sanitize_text(solver.get("stderr", ""))).strip()
        if not ok:
            tail = (stderr or stdout).splitlines()
            failures.append(
                {
                    "id": pid,
                    "category": category,
                    "reason": (tail[-1] if tail else "non-zero exit")[:300],
                    "exit_code": solver.get("exit_code"),
                    "timed_out": solver.get("timed_out"),
                }
            )
            per_category[category]["failed"] += 1
            continue
        mode = "executed_with_output" if stdout else "import_only"
        note = (
            f"Batch smoke test {campaign_id}: python3 step '{step.get('id')}' executed "
            f"in ctf-hunter-solver, network=none, read-only, exit=0 "
            f"({solver.get('duration_ms')} ms). Mode: {mode}. "
            "Runtime smoke test only; not a full challenge reproduction."
        )
        try:
            persist_success(
                store,
                meta,
                step,
                solver,
                note,
                mode=mode,
                stdout_bytes=len(stdout.encode("utf-8")),
                stderr_bytes=len(stderr.encode("utf-8")),
            )
        except Exception as exc:  # noqa: BLE001 - do not lose the run result
            failures.append({"id": pid, "reason": f"persist_error: {exc}"})
            per_category[category]["error"] += 1
            continue
        successes += 1
        per_category[category]["succeeded"] += 1
        results.append(
            {
                "id": pid,
                "name": meta.get("name"),
                "category": category,
                "playbook_type": meta.get("playbook_type"),
                "step_id": step.get("id"),
                "mode": mode,
                "duration_ms": duration_ms,
                "stdout_bytes": len(stdout.encode("utf-8")),
            }
        )
        print(
            f"[{successes:3}/{attempts:3}] {category:9} {mode:18} {pid}",
            file=sys.stderr,
        )

    report = {
        "campaign_id": campaign_id,
        "started_at": started_at,
        "settings": {
            "image": settings.solver_image,
            "network": "none",
            "timeout_seconds": args.timeout,
            "limit_successes": args.limit_successes,
            "max_attempts": args.max_attempts,
        },
        "attempted": attempts,
        "succeeded": successes,
        "failed": len(failures),
        "by_category": {key: dict(value) for key, value in sorted(per_category.items())},
        "verified": results,
        "failures": failures,
    }
    report_dir = Path(args.report_dir)
    report_dir.mkdir(parents=True, exist_ok=True)
    json_path = report_dir / f"verification-campaign-{campaign_id}.json"
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    lines = [
        f"# Verification campaign {campaign_id}",
        "",
        f"- Attempted: {attempts}",
        f"- Smoke-tested successfully: {successes}",
        f"- Failed: {len(failures)}",
        f"- Sandbox: `{settings.solver_image}`, network `none`, timeout {args.timeout}s",
        "",
        "| Category | Attempted | Succeeded | Failed |",
        "|---|---:|---:|---:|",
    ]
    for category, counts in sorted(per_category.items()):
        lines.append(
            f"| {category} | {counts['attempted']} | {counts['succeeded']} | {counts['failed']} |"
        )
    lines += [
        "",
        "Successful runs are recorded as `tested` / `partially_verified`. "
        "This is a runtime smoke test, not a full challenge reproduction.",
    ]
    md_path = report_dir / f"verification-campaign-{campaign_id}.md"
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({k: v for k, v in report.items() if k not in {"verified", "failures"}}, indent=2))
    print(f"Report: {json_path}")
    print(f"Summary: {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
