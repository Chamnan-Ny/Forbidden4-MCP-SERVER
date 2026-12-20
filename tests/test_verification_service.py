"""Service-side acceptance must be able to mark an instanced flag verified."""

from __future__ import annotations

import json


def _challenge(tools, name="Service acceptance"):
    submitted = tools.submit_challenge(
        name=name,
        description="An instanced service checks the submitted order itself.",
        category="crypto",
        flag_regex=r"flag\{[^}]+\}",
    )
    assert submitted["ok"] is True
    return submitted["challenge_id"]


def test_service_acceptance_marks_verified(tools):
    challenge_id = _challenge(tools)
    flag = "flag{service_settled_0k}"
    response = json.dumps({"ok": True, "settled": True, "flag": flag})
    result = tools.record_service_acceptance(challenge_id, flag, response)
    assert result["ok"] is True
    assert result["status"] == "verified"
    assert len(result["service_response_sha256"]) == 64
    assert result["platform"] == "challenge_service"
    candidates = tools.list_flag_candidates(challenge_id)
    assert candidates["verified_flag"] == flag


def test_service_acceptance_requires_real_acceptance(tools):
    challenge_id = _challenge(tools, "Service rejection")
    result = tools.record_service_acceptance(
        challenge_id, "flag{not_accepted}", json.dumps({"ok": True})
    )
    assert result["ok"] is False
    assert result["error"]["code"] == "not_accepted"


def test_verify_flag_accepts_flag_alias_and_evidence(tools):
    challenge_id = _challenge(tools, "Verify alias")
    result = tools.verify_flag(
        challenge_id,
        flag="flag{alias_works}",
        source="unit test",
        evidence="recovered from a mock oracle transcript",
    )
    assert result["ok"] is True
    assert result["candidate"] == "flag{alias_works}"
    assert result["status"] in {"candidate", "strong_candidate"}
    assert any(item.get("value") == "recovered from a mock oracle transcript" for item in result["evidence"])
