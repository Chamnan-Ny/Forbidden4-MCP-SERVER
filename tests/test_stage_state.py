"""Typed cross-stage state store and proof-gated transitions."""

from __future__ import annotations

from pathlib import Path

from ctf_hunter_mcp import tools_investigation
from ctf_hunter_mcp.orchestrator import SolveEngine


def _challenge(tools, tmp_path: Path) -> str:
    source = tmp_path / "input" / "seed.txt"
    source.write_text("seed material", encoding="utf-8")
    submitted = tools.submit_challenge(
        name="Stage State Test",
        description="multi-stage state tracking",
        category="misc",
        flag_regex=r"flag\{[^}]+\}",
        files=[str(source)],
    )
    assert submitted["ok"]
    return submitted["challenge_id"]


def test_stage_state_record_update_verify_and_list(tools, tmp_path):
    challenge_id = _challenge(tools, tmp_path)
    first = tools_investigation.record_stage_state(
        challenge_id,
        kind="key",
        key="vault-key",
        value="deadbeefcafebabe",
        source="artifact:xor",
        stage="stage-1",
        confidence=0.6,
        metadata={"derived_from": "keywrap.bin"},
    )
    assert first["ok"] is True, first
    assert first["item"]["status"] == "unverified"
    assert first["summary"]["total"] == 1

    # Updating without a value preserves the stored value and attaches proof.
    verified = tools_investigation.record_stage_state(
        challenge_id,
        kind="key",
        key="vault-key",
        proof="known-plaintext decrypt matched PKCS#7 tag",
        status="verified",
        confidence=0.95,
    )
    assert verified["ok"] is True, verified
    assert verified["item"]["value"] == "deadbeefcafebabe"
    assert verified["item"]["status"] == "verified"
    assert verified["item"]["proof"].startswith("known-plaintext")
    assert verified["summary"]["verified"] == 1

    # A second "verified" record cannot be created without proof.
    missing_proof = tools_investigation.record_stage_state(
        challenge_id,
        kind="credential",
        key="admin-password",
        value="hunter2",
        status="verified",
    )
    assert missing_proof["ok"] is False
    assert missing_proof["error"]["code"] == "invalid_stage_state"

    tools_investigation.record_stage_state(
        challenge_id,
        kind="session",
        key="web-admin",
        value="cookie-ref-1",
        source="http_session:1",
        stage="stage-2",
        status="supported",
    )
    tools_investigation.record_stage_state(
        challenge_id,
        kind="key",
        key="wrong-key",
        value="0000",
        status="refuted",
        proof="padding check failed",
    )
    listed = tools_investigation.list_stage_state(challenge_id)
    assert listed["ok"] is True
    assert listed["summary"]["total"] == 3
    assert listed["summary"]["verified"] == 1
    assert listed["summary"]["by_kind"] == {"key": 2, "session": 1}
    assert listed["summary"]["by_status"]["refuted"] == 1
    assert len(listed["items"]) == 3
    filtered = tools_investigation.list_stage_state(
        challenge_id, kind="session", stage="stage-2"
    )
    assert filtered["summary"]["total"] == 3
    assert len(filtered["items"]) == 1
    assert filtered["items"][0]["key"] == "web-admin"
    refuted = tools_investigation.list_stage_state(challenge_id, status="refuted")
    assert [item["key"] for item in refuted["items"]] == ["wrong-key"]

    # Cross-challenge isolation.
    other = tools.submit_challenge(
        name="Other Challenge", description="isolation", category="misc"
    )["challenge_id"]
    assert tools_investigation.list_stage_state(other)["summary"]["total"] == 0


def test_stage_state_validation_and_adaptive_evidence(tools, tmp_path):
    challenge_id = _challenge(tools, tmp_path)
    bad_kind = tools_investigation.record_stage_state(
        challenge_id, kind="bogus-kind", key="k", value="v"
    )
    assert bad_kind["ok"] is False
    assert bad_kind["error"]["code"] == "invalid_stage_state"

    tools_investigation.record_stage_state(
        challenge_id,
        kind="capability",
        key="sql-shell",
        value="read-only union select",
        stage="stage-2",
        status="verified",
        proof="returned db version",
    )
    runtime = tools.get_runtime()
    engine = SolveEngine(runtime.settings, runtime.db)
    terms = engine._evidence_terms(challenge_id)
    assert any("stage_state capability sql-shell" in term for term in terms)
    assert any("verified" in term and "stage=stage-2" in term for term in terms)

    exported = tools_investigation.investigation_export(
        challenge_id, write_files=False
    )
    assert exported["ok"] is True
    stage_state = exported["payload"]["stage_state"]
    assert stage_state["summary"]["verified"] == 1
    assert stage_state["items"][0]["value_length"] == len("read-only union select")
    assert "value" not in stage_state["items"][0]
    resumed = tools_investigation.investigation_resume_state(challenge_id)
    assert resumed["ok"] is True
    assert resumed["stage_state_summary"]["total"] == 1
    assert resumed["stage_state"][0]["key"] == "sql-shell"
    assert "value" not in resumed["stage_state"][0]
