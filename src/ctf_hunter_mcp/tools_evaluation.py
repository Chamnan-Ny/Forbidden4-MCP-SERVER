"""MCP tools for the continuous evaluation framework."""

from __future__ import annotations

import json
import logging
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from .app import mcp
from .evaluation import manifest, selected_cases
from .runtime import get_runtime

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


@mcp.tool()
def evaluation_cases(category: str = "", tier: str = "full") -> dict[str, Any]:
    """List the authorized local evaluation dataset cases and metrics definition."""
    try:
        cases = selected_cases(tier=tier, category=category.strip())
        data = manifest()
        return {
            "ok": True,
            "manifest": {
                "name": data["name"],
                "version": data["version"],
                "categories": data["categories"],
                "case_count": len(data["cases"]),
            },
            "count": len(cases),
            "tier": tier,
            "category": category,
            "cases": [
                {
                    "id": case.id,
                    "name": case.name,
                    "category": case.category,
                    "complexity": case.complexity,
                    "tier": case.tier,
                    "expected_primary": case.expected_primary,
                    "expected_secondary_any": case.expected_secondary_any,
                    "expected_skill_categories": case.expected_skill_categories,
                    "checks": case.checks,
                }
                for case in cases
            ],
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("evaluation_cases failed")
        return _error("evaluation_cases_failed", str(exc))


@mcp.tool()
def run_evaluation_suite(
    tier: str = "smoke",
    category: str = "",
    max_cases: int = 1,
    timeout_seconds: int = 120,
    compare_report: str = "",
    allow_network: bool = False,
) -> dict[str, Any]:
    """Run the isolated evaluation suite in a subprocess and return aggregate metrics.

    The subprocess uses a disposable workspace/database so it never alters the
    active challenge database. It writes JSON + Markdown reports under reports/.
    ``max_cases=0`` runs the whole selected tier (may take minutes with skills).
    """
    try:
        if tier not in {"smoke", "hard", "frontier", "full"}:
            return _error("invalid_tier", "tier must be 'smoke', 'hard', 'frontier', or 'full'.")
        if not 0 <= max_cases <= 100:
            return _error("invalid_max_cases", "max_cases must be 0-100.")
        if not 10 <= timeout_seconds <= 1800:
            return _error("invalid_timeout", "timeout_seconds must be 10-1800.")
        runtime = get_runtime()
        project = Path(__file__).resolve().parents[2]
        script = project / "scripts" / "run_evaluation.py"
        if not script.is_file():
            return _error("evaluation_script_missing", f"missing {script}")
        baseline = ""
        if compare_report:
            candidate = Path(compare_report).expanduser().resolve()
            reports_root = Path(runtime.settings.reports_dir).resolve()
            try:
                candidate.relative_to(reports_root)
            except ValueError:
                return _error("invalid_baseline_path", "compare_report must be inside reports_dir.")
            if not candidate.is_file():
                return _error("baseline_not_found", str(candidate))
            baseline = str(candidate)
        with tempfile.TemporaryDirectory(prefix="ctf-hunter-eval-") as scratch:
            json_out = Path(scratch) / "evaluation-result.json"
            command = [
                sys.executable, str(script),
                "--tier", tier,
                "--max-cases", str(max_cases),
                "--scratch", str(Path(scratch) / "work"),
                "--report-dir", str(runtime.settings.reports_dir),
                "--skills-dir", str(runtime.settings.skills_dir),
                "--json-out", str(json_out),
            ]
            if category.strip():
                command.extend(["--category", category.strip()])
            if baseline:
                command.extend(["--baseline", baseline])
            if allow_network:
                command.append("--allow-network")
            proc = subprocess.run(
                command,
                cwd=str(project),
                capture_output=True,
                text=True,
                timeout=int(timeout_seconds),
                env={
                    "PATH": os.environ.get("PATH", "/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"),
                    "HOME": os.environ.get("HOME", str(Path.home())),
                    "LANG": "C.UTF-8",
                    "PYTHONPATH": str(project / "src"),
                },
            )
            if proc.returncode != 0 or not json_out.is_file():
                return _error(
                    "evaluation_failed",
                    (proc.stderr or proc.stdout or "evaluation subprocess failed")[-2000:],
                    "Check dependencies and fixture builders in evaluation.py.",
                )
            report = json.loads(json_out.read_text(encoding="utf-8"))
        return {
            "ok": True,
            "tier": tier,
            "category": category,
            "report_path": report.get("report_paths", {}).get("json", ""),
            "markdown_path": report.get("report_paths", {}).get("markdown", ""),
            "duration_s": report.get("duration_s"),
            "metrics": report.get("metrics", {}),
            "failure_analysis": report.get("failure_analysis", {}),
            "weak_skills": report.get("weak_skills", {}),
            "comparison": report.get("comparison"),
        }
    except subprocess.TimeoutExpired:
        return _error("evaluation_timeout", f"evaluation exceeded {timeout_seconds}s")
    except Exception as exc:  # noqa: BLE001
        LOG.exception("run_evaluation_suite failed")
        return _error("evaluation_run_failed", str(exc))


@mcp.tool()
def evaluation_report(path: str = "") -> dict[str, Any]:
    """Read a persisted evaluation report (latest under reports/ when path is omitted)."""
    try:
        runtime = get_runtime()
        reports_dir = Path(runtime.settings.reports_dir).resolve()
        if path.strip():
            target = Path(path).expanduser().resolve()
            try:
                target.relative_to(reports_dir)
            except ValueError:
                return _error("invalid_report_path", "Report path must be inside reports_dir.")
        else:
            candidates = sorted(reports_dir.glob("evaluation-*.json"))
            if not candidates:
                return _error(
                    "no_report", "No evaluation report found.",
                    "Run run_evaluation_suite or scripts/run_evaluation.py first.",
                )
            target = candidates[-1]
        if not target.is_file():
            return _error("not_found", f"report not found: {target}")
        report = json.loads(target.read_text(encoding="utf-8"))
        return {
            "ok": True,
            "path": str(target),
            "created_at": report.get("created_at", ""),
            "tier": report.get("tier", ""),
            "metrics": report.get("metrics", {}),
            "failure_analysis": report.get("failure_analysis", {}),
            "weak_skills": report.get("weak_skills", {}),
            "recovery_probe": report.get("recovery_probe", {}),
            "comparison": report.get("comparison"),
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("evaluation_report failed")
        return _error("evaluation_report_failed", str(exc))
