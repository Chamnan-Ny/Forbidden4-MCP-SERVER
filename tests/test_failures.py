"""Tests for challenge-scoped failure records and dead-end checks."""

from __future__ import annotations

import pytest

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.models import SolveBudget
from ctf_hunter_mcp.planner import build_plan, strategy
from ctf_hunter_mcp.playbooks import (
    PlaybookError,
    PlaybookStore,
    challenge_conditions_hash,
    retrieve_for_challenge,
)


def settings(tmp_path):
    return Settings(
        workspace=tmp_path,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )


def sample_playbook():
    return {
        "id": "web-jwt-test",
        "name": "JWT test playbook",
        "category": "web",
        "description": "Decode and test JSON Web Tokens.",
        "steps": [
            {
                "id": "decode",
                "phase": "enumeration",
                "title": "Decode token",
                "action": "Decode the JWT.",
                "expected": "header has alg",
            }
        ],
    }


def record(store, **overrides):
    values = {
        "challenge_id": "ch-jwt",
        "challenge_name": "JWT Login",
        "category": "web",
        "description": "A login form issues JWTs.",
        "technique": "JWT none algorithm",
        "why_relevant": "The token header advertises alg none.",
        "evidence_ruled_out": "The server rejects alg=none with HTTP 401.",
        "tools": ["jwt_tool", "curl"],
        "next_approach": "Try a weak HMAC secret.",
        "technique_id": "TECH-JWT-NONE",
    }
    values.update(overrides)
    return store.record_failure(**values)


def test_record_and_list_failure(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    result = record(store)
    assert result["ok"] is True
    assert result["updated"] is False
    failure = store.get_failure(result["failure_id"])
    assert failure is not None
    assert failure["challenge_id"] == "ch-jwt"
    assert failure["challenge_name"] == "JWT Login"
    assert failure["technique"] == "JWT none algorithm"
    assert failure["why_relevant"].startswith("The token header")
    assert "401" in failure["evidence_ruled_out"]
    assert failure["tools"] == ["jwt_tool", "curl"]
    assert failure["next_approach"] == "Try a weak HMAC secret."
    assert failure["scope"] == "challenge"
    assert failure["status"] == "dead_end"

    listed = store.list_failures("ch-jwt")
    assert len(listed) == 1
    assert listed[0]["failure_id"] == result["failure_id"]
    assert store.list_failures(technique="none algorithm")[0]["failure_id"] == result["failure_id"]


def test_failure_requires_challenge_technique_and_evidence(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    with pytest.raises(PlaybookError):
        store.record_failure(
            challenge_id="", technique="JWT", evidence_ruled_out="401"
        )
    with pytest.raises(PlaybookError):
        store.record_failure(
            challenge_id="ch-1", technique="", evidence_ruled_out="401"
        )
    with pytest.raises(PlaybookError):
        store.record_failure(
            challenge_id="ch-1", technique="JWT", evidence_ruled_out=""
        )
    with pytest.raises(PlaybookError):
        store.record_failure(
            challenge_id="ch-1",
            technique="JWT",
            evidence_ruled_out="401",
            status="unknown",
        )


def test_failure_upsert_is_idempotent(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    first = record(store)
    created_at = store.get_failure(first["failure_id"])["created_at"]
    second = record(store, next_approach="Try an RS256 key confusion.")
    assert second["failure_id"] == first["failure_id"]
    assert second["updated"] is True
    assert len(store.list_failures("ch-jwt", status="")) == 1
    saved = store.get_failure(first["failure_id"])
    assert saved["next_approach"] == "Try an RS256 key confusion."
    assert saved["created_at"] == created_at


def test_failures_are_not_playbooks_or_techniques(tmp_path):
    config = settings(tmp_path)
    store = PlaybookStore(config)
    saved_playbook = store.save_playbook(sample_playbook())
    with store._connect() as conn:
        docs_before = conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
        techniques_before = conn.execute(
            "SELECT COUNT(*) FROM technique_index"
        ).fetchone()[0]
    result = record(
        store,
        technique_id=saved_playbook["technique_id"],
        playbook_id=saved_playbook["id"],
    )
    with store._connect() as conn:
        docs_after = conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
        techniques_after = conn.execute(
            "SELECT COUNT(*) FROM technique_index"
        ).fetchone()[0]
        failures = conn.execute(
            "SELECT COUNT(*) FROM failure_records"
        ).fetchone()[0]
    assert docs_before == docs_after
    assert techniques_before == techniques_after
    assert failures == 1
    after_playbook = store.get_playbook(saved_playbook["id"])
    for key in (
        "validation_status",
        "verification",
        "success_count",
        "failure_count",
        "steps",
    ):
        assert after_playbook[key] == saved_playbook[key]
    assert store.get_playbook(result["failure_id"]) is None
    search_hits = store.search("JWT none algorithm")
    assert all(
        item["doc_id"] != f"playbook:{result['failure_id']}"
        for item in search_hits
    )
    assert all(
        result["failure_id"] not in item.get("body", "")
        for item in search_hits
    )
    assert not (
        config.knowledge_dir
        / "playbooks"
        / f"{result['failure_id']}.json"
    ).exists()


def test_same_challenge_failure_is_a_dead_end(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    record(store)
    check = store.check_dead_ends("ch-jwt", technique="JWT none algorithm")
    assert check["dead_end"] is True
    match = check["matches"][0]
    assert match["same_challenge"] is True
    assert match["advisory_only"] is False
    assert match["dead_end"] is True
    assert "same challenge" in match["match_reasons"]
    assert any("401" in warning for warning in check["warnings"])
    assert any("weak HMAC" in warning for warning in check["warnings"])
    assert "challenge-scoped" in check["scope_note"]


def test_other_challenge_failure_is_advisory_only(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    record(store)
    check = store.check_dead_ends("ch-other", technique="JWT none algorithm")
    assert check["dead_end"] is False
    assert check["matches"]
    match = check["matches"][0]
    assert match["same_challenge"] is False
    assert match["advisory_only"] is True
    assert match["dead_end"] is False
    assert any(
        "not a universal rule" in warning for warning in check["warnings"]
    )


def test_unrelated_technique_does_not_match(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    record(
        store,
        challenge_id="ch-rsa",
        technique="RSA small factor",
        why_relevant="The modulus looked small.",
        evidence_ruled_out="The modulus is 4096-bit with no small factors.",
        next_approach="Try a common modulus attack.",
        technique_id="TECH-RSA",
    )
    check = store.check_dead_ends("ch-rsa", technique="SQL injection UNION")
    assert check["dead_end"] is False
    assert not any(match["dead_end"] for match in check["matches"])


def test_retrieve_for_challenge_surfaces_known_dead_ends(tmp_path):
    config = settings(tmp_path)
    store = PlaybookStore(config)
    store.save_playbook(sample_playbook())
    record(store)
    result = retrieve_for_challenge(
        config,
        {
            "id": "ch-jwt",
            "name": "JWT Login",
            "description": "A login form issues JWTs.",
            "category": "web",
        },
        {"primary": "web", "signals": ["jwt"]},
        attachments=[],
        limit=3,
    )
    assert result["known_dead_ends"]
    assert result["known_dead_ends"][0]["challenge_id"] == "ch-jwt"
    assert result["dead_end_warnings"]


def test_strategy_avoids_a_known_dead_end_for_next_action(tmp_path):
    config = settings(tmp_path)
    config.ensure_directories()
    db = Database(config.db_path)
    challenge = {
        "id": "ch-stego",
        "name": "Hidden image",
        "description": "A PNG hides text in the least significant bits.",
        "category": "stego",
    }
    classification = {
        "primary": "stego",
        "secondary": [],
        "signals": ["lsb"],
        "confidence": 0.9,
    }
    plan = build_plan(
        config,
        db,
        challenge=challenge,
        attachments=[],
        classification=classification,
        budget=SolveBudget(),
    )
    assert plan
    first = plan[0]
    store = PlaybookStore(config)
    store.record_failure(
        challenge_id="ch-stego",
        technique=first.id,
        why_relevant="The first planned technique matched the image type.",
        evidence_ruled_out="The artifact format ruled out this route.",
        next_approach="Try the next planned technique.",
        technique_id=first.id,
    )
    result = strategy(
        config,
        db,
        challenge=challenge,
        attachments=[],
        classification=classification,
        budget=SolveBudget(),
    )
    assert first.id in result["dead_end_avoided"]
    assert result["next_action"] != first.id
    assert result["known_dead_ends"]
    assert result["dead_end_warnings"]


def test_failure_retrieval_does_not_penalize_the_reusable_technique(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    saved = store.save_playbook(sample_playbook())
    store.record_attempt(
        challenge_id="ch-other",
        technique_id=saved["technique_id"],
        status="failed",
        success=False,
        category="web",
        evidence="The technique did not work on this challenge.",
    )
    results = store.search("JWT test playbook", limit=10)
    doc = next(
        item
        for item in results
        if item["doc_id"] == "playbook:web-jwt-test"
    )
    assert doc["attempt_failures"] == 1
    assert doc["_attempt_bonus"] >= 0


def test_failure_text_is_redacted(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    result = record(
        store,
        why_relevant="password=hunter2supersecret",
        evidence_ruled_out="FLAG{demo_flag_value} was rejected",
        next_approach="retry with token=supersecrettoken",
    )
    failure = store.get_failure(result["failure_id"])
    combined = " ".join(
        str(failure.get(key) or "")
        for key in ("why_relevant", "evidence_ruled_out", "next_approach")
    )
    assert "hunter2supersecret" not in combined
    assert "demo_flag_value" not in combined
    assert "supersecrettoken" not in combined
    assert "REDACTED" in combined


def test_superseded_failure_stops_blocking_without_deleting_history(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    result = record(store)
    assert store.check_dead_ends(
        "ch-jwt", technique="JWT none algorithm"
    )["dead_end"]
    updated = store.set_failure_status(result["failure_id"], "superseded")
    assert updated["status"] == "superseded"
    assert updated["record"]["failure_id"] == result["failure_id"]
    assert not store.check_dead_ends(
        "ch-jwt", technique="JWT none algorithm"
    )["dead_end"]
    assert store.list_failures("ch-jwt", status="dead_end") == []
    assert len(store.list_failures("ch-jwt", status="")) == 1
    with pytest.raises(PlaybookError):
        store.set_failure_status("FAIL-MISSING", "dead_end")
    with pytest.raises(PlaybookError):
        store.set_failure_status(result["failure_id"], "unknown")


def test_failure_does_not_change_verified_playbook(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    verified = {
        **sample_playbook(),
        "validation_status": "verified",
        "verification": {
            "status": "verified",
            "tested": True,
            "method": "independent lab reproduction",
            "independent": True,
            "evidence": "artifact bytes",
            "evidence_level": "artifact_bytes",
        },
    }
    saved = store.save_playbook(verified)
    record(
        store,
        technique=saved["name"],
        technique_id=saved["technique_id"],
        playbook_id=saved["id"],
    )
    after = store.get_playbook(saved["id"])
    assert after["validation_status"] == "verified"
    assert after["verification"]["status"] == "verified"
    assert after["verification"]["tested"] is True
    assert after["steps"] == saved["steps"]
    assert after["failure_count"] == saved["failure_count"]


def test_failure_table_is_added_to_an_existing_store(tmp_path):
    config = settings(tmp_path)
    store = PlaybookStore(config)
    store.save_playbook(sample_playbook())
    with store._connect() as conn:
        conn.execute("DROP TABLE failure_records")
    reopened = PlaybookStore(config)
    assert reopened.get_playbook("web-jwt-test") is not None
    with reopened._connect() as conn:
        table = conn.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type='table' AND name='failure_records'"
        ).fetchone()
    assert table is not None


def test_conditions_hash_changes_with_inputs():
    base = {
        "description": "A packet capture with HTTP traffic.",
        "category": "forensics",
        "target": "http://127.0.0.1:8080",
        "hints_json": "[]",
    }
    attachment = {
        "name": "traffic.pcap",
        "sha256": "a" * 64,
        "size": 1200,
        "kind": "pcap",
    }
    first = challenge_conditions_hash(base, [attachment])
    assert first == challenge_conditions_hash(dict(base), [dict(attachment)])
    assert first != challenge_conditions_hash(
        {**base, "description": "A packet capture with DNS traffic."},
        [attachment],
    )
    assert first != challenge_conditions_hash(
        base, [attachment, {**attachment, "name": "extra.pcap"}]
    )


def _challenge(description="A packet capture with HTTP traffic."):
    return {
        "id": "ch-dead",
        "name": "Dead end test",
        "description": description,
        "category": "forensics",
        "target": "",
        "hints_json": "[]",
    }


def _record_failure(
    store,
    *,
    challenge_id="ch-dead",
    technique="forensics.pcap",
    technique_id="forensics.pcap",
    conditions_hash="",
    description="A packet capture with HTTP traffic.",
):
    return store.record_failure(
        challenge_id=challenge_id,
        challenge_name="Dead end test",
        category="forensics",
        description=description,
        technique=technique,
        technique_id=technique_id,
        why_relevant="The artifact is a pcap.",
        evidence_ruled_out=(
            "The capture contained only DNS noise and no flag."
        ),
        next_approach="Try string carving.",
        conditions_hash=conditions_hash,
    )


def test_resolve_dead_end_exact_match_skips(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    challenge = _challenge()
    conditions = challenge_conditions_hash(challenge, [])
    record = _record_failure(store, conditions_hash=conditions)
    decision = store.resolve_dead_end(
        challenge["id"],
        technique_id="forensics.pcap",
        technique_title="Packet capture triage",
        conditions_hash=conditions,
        description=challenge["description"],
    )
    assert decision["action"] == "skip"
    assert decision["failure_id"] == record["failure_id"]
    assert "DNS noise" in decision["reason"]


def test_resolve_dead_end_unrelated_challenge(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    challenge = _challenge()
    conditions = challenge_conditions_hash(challenge, [])
    _record_failure(
        store, challenge_id="ch-other", conditions_hash=conditions
    )
    decision = store.resolve_dead_end(
        challenge["id"],
        technique_id="forensics.pcap",
        conditions_hash=conditions,
        description=challenge["description"],
    )
    assert decision["action"] == "none"


def test_resolve_dead_end_changed_conditions_allows_retry(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    challenge = _challenge()
    old_conditions = challenge_conditions_hash(challenge, [])
    changed = {**challenge, "description": "Updated capture with DNS."}
    new_conditions = challenge_conditions_hash(changed, [])
    _record_failure(store, conditions_hash=old_conditions)
    decision = store.resolve_dead_end(
        challenge["id"],
        technique_id="forensics.pcap",
        conditions_hash=new_conditions,
        description=changed["description"],
    )
    assert decision["action"] == "retry"
    assert "changed" in decision["reason"].lower()


def test_resolve_dead_end_title_match_is_exact(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    _record_failure(
        store,
        technique="SQL injection",
        technique_id="",
        conditions_hash="",
    )
    exact = store.resolve_dead_end(
        "ch-dead",
        technique_id="",
        technique_title="SQL injection",
        description="A packet capture with HTTP traffic.",
    )
    assert exact["action"] == "skip"
    broader = store.resolve_dead_end(
        "ch-dead",
        technique_id="",
        technique_title="SQL injection advanced",
        description="A packet capture with HTTP traffic.",
    )
    assert broader["action"] == "none"


def test_resolve_dead_end_resume_allows_retry(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    challenge = _challenge()
    conditions = challenge_conditions_hash(challenge, [])
    _record_failure(store, conditions_hash=conditions)
    decision = store.resolve_dead_end(
        challenge["id"],
        technique_id="forensics.pcap",
        conditions_hash=conditions,
        description=challenge["description"],
        resume=True,
    )
    assert decision["action"] == "retry"
    assert "resume_failed_techniques" in decision["reason"]


def test_resolve_dead_end_legacy_description_policy(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    challenge = _challenge()
    _record_failure(store, conditions_hash="")
    same = store.resolve_dead_end(
        challenge["id"],
        technique_id="forensics.pcap",
        conditions_hash=challenge_conditions_hash(challenge, []),
        description=challenge["description"],
    )
    assert same["action"] == "skip"
    changed = store.resolve_dead_end(
        challenge["id"],
        technique_id="forensics.pcap",
        conditions_hash=challenge_conditions_hash(
            {**challenge, "description": "A different capture."}, []
        ),
        description="A different capture.",
    )
    assert changed["action"] == "retry"
