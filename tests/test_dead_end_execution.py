"""Execution-layer tests for challenge-scoped dead-end avoidance."""

from __future__ import annotations

import base64

from ctf_hunter_mcp.playbooks import (
    PlaybookStore,
    challenge_conditions_hash,
)


def _submit_base64(tools, tmp_path, name: str, flag: str) -> str:
    source = tmp_path / "input" / f"{name}.txt"
    source.write_text(
        "prefix " + base64.b64encode(flag.encode()).decode() + " suffix"
    )
    submitted = tools.submit_challenge(
        name=name,
        description="Decode the attached text to recover the flag.",
        category="crypto",
        files=[str(source)],
    )
    assert submitted["ok"], submitted
    return submitted["challenge_id"]


def _steps(runtime, run_id: str) -> list[dict]:
    with runtime.db.connect() as conn:
        rows = conn.execute(
            "SELECT technique_id, status, summary FROM steps "
            "WHERE run_id = ? ORDER BY id",
            (run_id,),
        ).fetchall()
    return [dict(row) for row in rows]


def test_execution_skips_exact_dead_end_and_falls_back(tmp_path, tools):
    from ctf_hunter_mcp.runtime import get_runtime

    flag = "flag{dead_end_execution_skip}"
    challenge_id = _submit_base64(tools, tmp_path, "dead-end-exact", flag)
    tools.analyze_challenge(challenge_id)
    runtime = get_runtime()
    challenge = runtime.db.get_challenge(challenge_id)
    attachments = runtime.db.list_attachments(challenge_id)
    conditions = challenge_conditions_hash(challenge, attachments)
    store = PlaybookStore(runtime.settings)
    record = store.record_failure(
        challenge_id=challenge_id,
        challenge_name=challenge["name"],
        category=challenge["category"],
        description=challenge["description"],
        technique="triage.files",
        technique_id="triage.files",
        why_relevant="triage.files always runs first.",
        evidence_ruled_out="Triage found no useful files.",
        next_approach="Use scan.strings instead.",
        conditions_hash=conditions,
    )
    assert record["ok"]

    result = tools.start_autonomous_solve(
        challenge_id,
        max_techniques=12,
        time_budget_seconds=60,
        background=False,
    )
    assert result["ok"], result
    run_id = result["run_id"]
    steps = _steps(runtime, run_id)
    triage = [step for step in steps if step["technique_id"] == "triage.files"]
    assert triage
    assert all(step["status"] == "skipped" for step in triage)
    assert "dead end" in triage[0]["summary"].lower()
    assert not [
        step
        for step in steps
        if step["technique_id"] == "triage.files"
        and step["status"] not in {"skipped", "pending"}
    ]

    executed = [
        step["technique_id"]
        for step in steps
        if step["status"] not in {"skipped", "pending"}
    ]
    assert executed, steps
    assert any(
        technique in executed
        for technique in ("scan.raw", "scan.strings", "crypto.decode_chain")
    )
    candidates = tools.list_flag_candidates(challenge_id)["candidates"]
    assert any(item["value"] == flag for item in candidates), candidates

    status = tools.get_solving_status(run_id=run_id)
    progress = status["run"]["progress_json"]
    skips = progress.get("dead_end_skips", [])
    assert any(item["technique_id"] == "triage.files" for item in skips)
    assert progress.get("dead_end_conditions_hash") == conditions
    decisions = {
        item["technique_id"]: item
        for item in progress.get("dead_end_decisions", [])
    }
    assert decisions["triage.files"]["action"] == "skip"
    assert decisions["triage.files"]["failure_id"] == record["failure_id"]


def test_execution_retries_after_conditions_change(tmp_path, tools):
    from ctf_hunter_mcp.runtime import get_runtime

    flag = "flag{dead_end_changed_conditions}"
    challenge_id = _submit_base64(tools, tmp_path, "dead-end-changed", flag)
    tools.analyze_challenge(challenge_id)
    runtime = get_runtime()
    challenge = runtime.db.get_challenge(challenge_id)
    attachments = runtime.db.list_attachments(challenge_id)
    old_conditions = challenge_conditions_hash(challenge, attachments)
    store = PlaybookStore(runtime.settings)
    store.record_failure(
        challenge_id=challenge_id,
        challenge_name=challenge["name"],
        category=challenge["category"],
        description=challenge["description"],
        technique="triage.files",
        technique_id="triage.files",
        why_relevant="triage.files always runs first.",
        evidence_ruled_out="Triage found no useful files.",
        next_approach="Use scan.strings instead.",
        conditions_hash=old_conditions,
    )
    new_description = "Updated challenge: base64 text with a new hint."
    with runtime.db.connect() as conn:
        conn.execute(
            "UPDATE challenges SET description = ? WHERE id = ?",
            (new_description, challenge_id),
        )
    updated = runtime.db.get_challenge(challenge_id)
    new_conditions = challenge_conditions_hash(
        updated, runtime.db.list_attachments(challenge_id)
    )
    assert new_conditions != old_conditions

    result = tools.start_autonomous_solve(
        challenge_id,
        max_techniques=12,
        time_budget_seconds=60,
        background=False,
    )
    assert result["ok"], result
    run_id = result["run_id"]
    steps = _steps(runtime, run_id)
    triage = [step for step in steps if step["technique_id"] == "triage.files"]
    assert triage
    assert any(step["status"] != "skipped" for step in triage), triage
    status = tools.get_solving_status(run_id=run_id)
    progress = status["run"]["progress_json"]
    decisions = {
        item["technique_id"]: item
        for item in progress.get("dead_end_decisions", [])
    }
    assert decisions["triage.files"]["action"] == "retry"
    assert "changed" in decisions["triage.files"]["reason"].lower()
