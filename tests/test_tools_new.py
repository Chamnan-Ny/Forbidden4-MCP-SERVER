"""Tests for the tool-surface gaps: status, compact retrieval, ingest ack."""

from __future__ import annotations

import json


def test_get_server_status_is_registered_and_ok(tools):
    status = tools.get_server_status()
    assert status["ok"] is True
    assert status["server"] == "ctf-hunter"
    assert status["database"]


def _playbook(minutes: int = 2) -> dict:
    return {
        "id": "compact-retrieval-probe",
        "name": "Compact retrieval probe zzqmarker",
        "category": "crypto",
        "subcategory": "aes",
        "description": "A distinctive zzqmarker technique used to test compact retrieval.",
        "steps": [
            {
                "phase": "analysis",
                "title": "Inspect zzqmarker",
                "action": "Look for the zzqmarker signal.",
                "command": "true",
                "expected": "signal observed",
            }
        ],
        "source": {"repository": "local", "license": "MIT"},
        "verification": {"status": "tested", "tested": True},
        "required_evidence": [
            {"kind": "artifact", "description": "challenge endpoint", "required": True}
        ],
        "estimated_time": {"min_minutes": 1, "max_minutes": minutes},
        "playbook_type": "technique",
    }


def test_ingest_playbook_compact_ack(tools):
    result = tools.ingest_playbook(_playbook(), compact=True)
    assert result["ok"] is True
    saved = result["playbook"]
    assert saved["id"] == "compact-retrieval-probe"
    assert saved["steps"] == 1
    assert isinstance(saved["steps"], int)
    assert "missing_required_evidence" not in saved["quality_flags"]
    assert "missing_estimated_time" not in saved["quality_flags"]

    full = tools.ingest_playbook(_playbook(), compact=False)
    assert isinstance(full["playbook"]["steps"], list)


def test_search_playbooks_compact_avoids_full_metadata(tools):
    tools.ingest_playbook(_playbook(), compact=True)
    compact = tools.search_playbooks(query="zzqmarker", compact=True)
    assert compact["ok"] is True and compact["results"]
    first = compact["results"][0]
    assert "metadata" not in first
    assert "snippet" in first and len(first["snippet"]) <= 400
    assert "body" not in first

    full = tools.search_playbooks(query="zzqmarker", compact=False)
    assert full["ok"] is True and full["results"]
    assert "metadata" in full["results"][0]
    assert json.dumps(full["results"][0]["metadata"])  # serializable


def test_submit_challenge_accepts_ncat_target(tools):
    submitted = tools.submit_challenge(
        name="ncat target normalization",
        description="Crypto service",
        category="crypto",
        target="ncat --ssl example.test 1337",
    )
    assert submitted["ok"] is True
    assert submitted["challenge"]["target"] == "ssl://example.test:1337"
