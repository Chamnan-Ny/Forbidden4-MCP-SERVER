"""Evaluation engine: dataset manifest, case execution, metrics, reports."""

from __future__ import annotations

from pathlib import Path

from ctf_hunter_mcp import tools_evaluation
from ctf_hunter_mcp.evaluation import (
    EVALUATION_CASES,
    EvaluationEngine,
    compare_reports,
    manifest,
    render_markdown,
    write_report,
)
from ctf_hunter_mcp.runtime import get_runtime


def test_evaluation_manifest_covers_categories_and_tiers():
    data = manifest()
    ids = {case["id"] for case in data["cases"]}
    assert "eval-pwn-ret2win" in ids
    categories = set(data["categories"])
    assert {
        "pwn", "forensics", "reverse", "web", "crypto",
        "osint", "misc", "stego", "hybrid", "unknown",
    } <= categories
    assert len(data["cases"]) == len(EVALUATION_CASES) == 33
    assert any(case["tier"] == "smoke" for case in data["cases"])
    assert any(case["tier"] == "full" for case in data["cases"])
    assert any(case["tier"] == "hard" for case in data["cases"])
    assert any(case["tier"] == "frontier" for case in data["cases"])
    listed = tools_evaluation.evaluation_cases(tier="smoke")
    assert listed["ok"] and listed["count"] >= 3
    hard = tools_evaluation.evaluation_cases(tier="hard")
    assert hard["ok"] and hard["count"] == 4
    frontier = tools_evaluation.evaluation_cases(tier="frontier")
    assert frontier["ok"] and frontier["count"] == 18


def test_evaluation_runs_case_metrics_and_reports(tools, tmp_path):
    runtime = get_runtime()
    engine = EvaluationEngine(runtime.settings, runtime.db)
    report = engine.run(tier="smoke", max_cases=1, solve=True)
    assert report["metrics"]["cases"] == 1
    case = report["cases"][0]
    assert case["id"] == "eval-pwn-ret2win"
    assert case["error"] == ""
    assert case["classification_correct"] is True
    assert case["recovered_strong"] is True
    assert case["planned_technique_hit"] is True
    assert case["stage_completion"] == 1.0
    assert case["evidence_quality_ok"] is True
    metrics = report["metrics"]
    assert metrics["flag_recovery_rate"] == 1.0
    assert metrics["strong_flag_recovery_rate"] == 1.0
    assert metrics["category_accuracy"] == 1.0
    assert metrics["technique_selection_accuracy"] == 1.0
    assert metrics["stage_completion_rate"] == 1.0
    assert metrics["evidence_quality_rate"] == 1.0
    assert metrics["recovery_rate"] == 1.0
    assert report["recovery_probe"]["classification_ok"] is True
    assert report["recovery_probe"]["failures_with_alternatives"] >= 1
    assert "tool_efficiency" in metrics
    assert report["failure_analysis"]["reason_counts"]
    paths = write_report(report, tmp_path / "reports", stem="eval-smoke")
    json_path = Path(paths["json"])
    md_path = Path(paths["markdown"])
    assert json_path.is_file() and md_path.is_file()
    text = md_path.read_text(encoding="utf-8")
    assert "# CTF Hunter Evaluation Report" in text
    assert "eval-pwn-ret2win" in text
    assert "## Metrics" in text
    # report renderer works with comparison data too.
    baseline = {"created_at": "baseline", "metrics": {"flag_recovery_rate": 0.5}}
    compared = compare_reports(baseline, {"metrics": {"flag_recovery_rate": 1.0}})
    assert compared["metrics"]["flag_recovery_rate"]["delta"] == 0.5
    rendered = render_markdown({**report, "comparison": compared})
    assert "Comparison vs baseline" in rendered


def test_evaluation_hard_tier_solves_without_unnecessary_techniques(tools):
    runtime = get_runtime()
    engine = EvaluationEngine(runtime.settings, runtime.db)
    report = engine.run(tier="hard", solve=True)
    assert report["metrics"]["cases"] == 4
    assert report["metrics"]["cases_with_errors"] == 0
    assert report["metrics"]["strong_flag_recovery_rate"] == 1.0
    assert report["metrics"]["category_accuracy"] == 1.0
    assert report["metrics"]["technique_selection_accuracy"] == 1.0
    assert report["metrics"]["stage_completion_rate"] == 1.0
    assert report["metrics"]["tool_efficiency"]["unnecessary_rate"] == 0.0
    for case in report["cases"]:
        assert case["error"] == ""
        assert case["recovered_strong"] is True
        assert case["run_status"] in {"candidate_found", "solved"}


def test_evaluation_frontier_tier_case_solves(tools):
    runtime = get_runtime()
    engine = EvaluationEngine(runtime.settings, runtime.db)
    report = engine.run(
        tier="frontier",
        case_ids=["frontier-voip-sip-rtp"],
        solve=True,
    )
    assert report["metrics"]["cases"] == 1
    case = report["cases"][0]
    assert case["error"] == ""
    assert case["recovered_strong"] is True
    assert case["classification_correct"] is True
    assert case["planned_technique_hit"] is True
    if case["skill_selection_correct"] is not None:
        assert case["skill_selection_correct"] is True
        assert any(
            "forensics-voip-sip-rtp-pcap" in item
            for item in case.get("selected_skills", [])
        )


def test_evaluation_unknown_fragment_case_recovers_and_stages(tools):
    runtime = get_runtime()
    engine = EvaluationEngine(runtime.settings, runtime.db)
    report = engine.run(
        tier="full",
        case_ids=["eval-unknown-fragments"],
        solve=False,
    )
    assert report["metrics"]["cases"] == 1
    case = report["cases"][0]
    assert case["error"] == ""
    assert case["recovered_strong"] is True
    assert case["stage_checks"]["fragment_reconstruction"] is True
    assert case["stage_completion"] == 1.0
    assert case["classification_correct"] is True


def test_write_report_sanitizes_path_characters(tools, tmp_path):
    from ctf_hunter_mcp.writeup import write_report

    runtime = get_runtime()
    challenge = runtime.db.create_challenge(
        name="Evaluation: Web SQLi/JWT",
        description="path safety check",
        category="web",
        flag_regex="",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=tmp_path / "workspace",
        challenge_id="ch-writeup-path",
    )
    output = write_report(runtime.db, runtime.settings, challenge)
    path = Path(output["path"])
    assert path.parent == Path(runtime.settings.reports_dir).resolve()
    assert path.is_file()
    assert "web-sqli-jwt" in path.name


def test_failure_analysis_classifies_misses():
    cases = [
        {
            "id": "c1", "error": "", "classification_correct": False,
            "skill_selection_evaluated": False, "planned_technique_hit": False,
            "recovered_any": False, "evidence_quality_ok": False, "verified": False,
            "candidate_status": "missing", "classification": {"primary": "web"},
            "stage_checks": {},
        },
        {
            "id": "c2", "error": "", "classification_correct": True,
            "skill_selection_evaluated": True, "skill_selection_correct": False,
            "planned_technique_hit": True, "recovered_any": False,
            "evidence_quality_ok": False, "verified": False,
            "candidate_status": "missing", "classification": {"primary": "pwn"},
            "stage_checks": {},
        },
        {
            "id": "c3", "error": "", "classification_correct": True,
            "skill_selection_evaluated": True, "skill_selection_correct": True,
            "planned_technique_hit": True, "recovered_any": True,
            "evidence_quality_ok": True, "verified": False,
            "candidate_status": "strong_candidate", "classification": {"primary": "misc"},
            "stage_checks": {},
        },
    ]
    analysis = EvaluationEngine._failure_analysis(cases, {"classification_ok": False})
    assert analysis["reason_counts"]["incorrect_classification"] == 1
    assert analysis["reason_counts"]["skill_selection_miss"] == 1
    assert analysis["reason_counts"]["not_platform_verified"] == 1
    assert analysis["reason_counts"]["failure_recovery_miss"] == 1
