"""Adaptive multi-stage waves, evidence-driven skill activation, secrets, derived artifacts."""

from __future__ import annotations

from pathlib import Path

from ctf_hunter_mcp.investigation import InvestigationEngine
from ctf_hunter_mcp.runtime import get_runtime


def _write_skill(skills_dir: Path, name: str, category: str, flag: str) -> Path:
    path = skills_dir / category / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "---\n"
        "id: misc-adaptive-evidence\n"
        "name: Evidence triggered flag printer\n"
        "description: Activates only when the needle-token evidence is observed.\n"
        "category: misc\n"
        "triggers: [needle-token]\n"
        "tools: [bash]\n"
        "requires: []\n"
        "auto: true\n"
        "trusted: true\n"
        "priority: 90\n"
        "network: false\n"
        "validation: tested\n"
        "---\n"
        "## Steps\n"
        "```bash\n"
        f'echo "recovered {flag}"\n'
        "```\n",
        encoding="utf-8",
    )
    return path


def test_adaptive_wave_activates_skill_from_evidence_terms(tools, tmp_path):
    skills_dir = tmp_path / "skills"
    expected = "flag{adaptive_wave_evidence_skill}"
    _write_skill(skills_dir, "adaptive-evidence.md", "misc", expected)
    source = tmp_path / "input" / "note.txt"
    source.write_text("login note: password=needle-token\n", encoding="utf-8")
    submitted = tools.submit_challenge(
        name="Adaptive wave evidence fixture",
        description="Analyze the attached text.",
        category="misc",
        flag_regex=r"flag\{[^}]+\}",
        files=[str(source)],
        scan_leads=False,
    )
    assert submitted["ok"], submitted
    challenge_id = submitted["challenge_id"]
    # Confirm the skill is not triggered by the initial description alone.
    from ctf_hunter_mcp.config import get_settings
    from ctf_hunter_mcp.skill_manager import SkillManager
    from ctf_hunter_mcp.skills import SkillStore

    initial = SkillManager(get_settings(), SkillStore(get_settings())).activate(
        get_runtime().db.get_challenge(challenge_id),
        {"primary": "misc", "secondary": [], "signals": []},
        attachments=get_runtime().db.list_attachments(challenge_id),
        limit=5,
    )
    assert not any(item["id"] == "misc-adaptive-evidence" for item in initial)

    result = tools.start_autonomous_solve(
        challenge_id,
        max_techniques=8,
        time_budget_seconds=60,
        background=False,
        allow_execution=True,
        stop_on_strong_candidate=True,
    )
    assert result["ok"], result
    runtime = get_runtime()
    steps = runtime.db.list_steps(result["run_id"])
    executed = [step["technique_id"] for step in steps if step["status"] != "skipped"]
    assert "skill.misc-adaptive-evidence" in executed, executed
    progress = runtime.db.get_run(result["run_id"])["progress_json"]
    waves = progress.get("adaptive_waves") or []
    assert waves, progress
    assert any(
        "skill.misc-adaptive-evidence" in wave.get("new_techniques", [])
        for wave in waves
    )
    assert any(
        event["kind"] == "adaptive_wave"
        for event in runtime.db.list_investigation_events(challenge_id, limit=200)
    )
    candidates = tools.get_challenge(challenge_id)["candidates"]
    assert any(
        item["value"] == expected and item["status"] in {"strong_candidate", "verified"}
        for item in candidates
    ), candidates


def test_full_power_escalates_adaptive_budget_and_waves(tools, tmp_path):
    source = tmp_path / "input" / "plain.txt"
    source.write_text("contains flag{full_power_plain}", encoding="utf-8")
    submitted = tools.submit_challenge(
        name="Full power fixture",
        description="Plain local text challenge.",
        category="misc",
        flag_regex=r"flag\{[^}]+\}",
        files=[str(source)],
        scan_leads=False,
    )
    assert submitted["ok"], submitted
    challenge_id = submitted["challenge_id"]
    result = tools.start_autonomous_solve(
        challenge_id,
        max_techniques=4,
        time_budget_seconds=60,
        background=False,
        allow_execution=False,
        full_power=True,
    )
    assert result["ok"], result
    assert result["adaptive"] is True
    assert result["full_power"] is True
    assert result["adaptive_waves"] == get_runtime().settings.full_power_waves
    assert result["adaptive_recommendation"]
    assert "full_power escalation" in " ".join(
        result["adaptive_recommendation"].get("rationale", [])
    )
    candidates = tools.get_challenge(challenge_id)["candidates"]
    assert any(item["value"] == "flag{full_power_plain}" for item in candidates)


def test_intermediate_secrets_and_derived_artifact_scanning(tools, tmp_path):
    source = tmp_path / "input" / "seed.txt"
    source.write_text("starting clue only\n", encoding="utf-8")
    submitted = tools.submit_challenge(
        name="Intermediate and derived fixture",
        description="Starting artifact",
        category="misc",
        flag_regex=r"flag\{[^}]+\}",
        files=[str(source)],
        scan_leads=False,
    )
    challenge_id = submitted["challenge_id"]
    runtime = get_runtime()
    engine = InvestigationEngine(runtime.settings, runtime.db)
    challenge = runtime.db.get_challenge(challenge_id)
    recorded = engine.record_intermediate_secret(
        challenge_id, kind="key", value="stage-key-123", source="unit-test"
    )
    assert recorded["ok"] and recorded["duplicate"] is False
    duplicate = engine.record_intermediate_secret(
        challenge_id, kind="key", value="stage-key-123", source="unit-test"
    )
    assert duplicate["duplicate"] is True
    listed = engine.list_intermediate_secrets(challenge_id, kind="key")
    assert listed["count"] == 1
    assert listed["secrets"][0]["value"] == "stage-key-123"
    try:
        engine.record_intermediate_secret(challenge_id, kind="bad-kind", value="x")
        raise AssertionError("invalid kind should fail")
    except ValueError:
        pass

    workspace = Path(challenge["workspace"])
    derived = workspace / "extracted" / "derived.txt"
    derived.parent.mkdir(parents=True, exist_ok=True)
    derived.write_text("recovered flag{derived_artifact_scan_ok}\n", encoding="utf-8")
    outside = tmp_path / "outside.txt"
    outside.write_text("flag{should_not_be_registered}", encoding="utf-8")
    registration = engine.register_derived_files(
        challenge, [str(derived), str(outside)]
    )
    assert registration["registered"] == 1, registration
    assert registration["skipped"] == 1
    artifacts = runtime.db.list_artifacts(challenge_id)
    assert any(item["name"] == "derived.txt" and item["origin"] == "derived" for item in artifacts)
    assert not any(item["name"] == "outside.txt" for item in artifacts)
    summary = engine.bootstrap(challenge, scan=True, extract=False)
    assert summary["artifact_count"] >= 2
    candidates = tools.get_challenge(challenge_id)["candidates"]
    assert any(
        item["value"] == "flag{derived_artifact_scan_ok}" for item in candidates
    ), candidates
