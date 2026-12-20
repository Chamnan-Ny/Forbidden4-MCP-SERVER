"""Attack-tree planning, proof gates, and independent verification review."""

from __future__ import annotations

from pathlib import Path

from ctf_hunter_mcp import tools_investigation
from ctf_hunter_mcp.attack_tree import (
    branch_evidence_terms,
    build_attack_tree,
    parallel_branch_techniques,
)


def test_attack_tree_ranking_blocking_proof_gate_and_fallback():
    hypotheses = [
        {
            "id": "h-root", "title": "Root investigation path", "status": "open",
            "confidence": 0.5, "evidence": [],
        },
        {
            "id": "h-refuted", "title": "Refuted branch", "status": "refuted",
            "confidence": 0.9, "parent_id": "h-root",
            "evidence": [{"type": "artifact", "source": "dead.bin"}],
        },
        {
            "id": "h-blocked-child", "title": "Blocked child", "status": "supported",
            "confidence": 0.99, "parent_id": "h-refuted",
            "evidence": [{"type": "artifact", "source": "child.bin"}],
        },
        {
            "id": "h-good", "title": "Good evidence branch", "status": "supported",
            "confidence": 0.72, "parent_id": "h-root",
            "evidence": [{"type": "artifact", "source": "good.bin"}],
            "techniques": ["web.some_technique"],
        },
        {
            "id": "h-confirmed-unproved", "title": "Confirmed but proof missing",
            "status": "confirmed", "confidence": 0.2, "parent_id": "h-root",
            "evidence": [{"type": "artifact", "source": "weak.bin"}],
        },
    ]
    stage_state = [
        {
            "kind": "proof", "key": "proof:h-good", "status": "verified",
            "proof": "test vector decrypt matched", "metadata_json": {},
        }
    ]
    tree = build_attack_tree(hypotheses, stage_state, category="web")
    nodes = {node["id"]: node for node in tree["nodes"]}
    assert nodes["h-refuted"]["blocked"] is True
    assert nodes["h-blocked-child"]["blocked"] is True
    assert nodes["h-blocked-child"]["blocked_by"] == "h-refuted"
    assert nodes["h-good"]["depth"] == 1
    assert nodes["h-good"]["proof_gate"]["satisfied"] is True
    assert nodes["h-confirmed-unproved"]["proof_gate"]["satisfied"] is False
    assert tree["next_branch"]["id"] == "h-good"
    assert tree["next_branch"]["frontier_rank"] == 1
    assert any("No" not in term for term in branch_evidence_terms(tree["next_branch"]))
    assert tree["summary"]["blocked"] == 2
    assert tree["summary"]["proof_gates_satisfied"] == 1

    fallback = build_attack_tree([], [], category="crypto")
    assert fallback["next_branch"]["source"] == "synthetic"
    assert len(fallback["frontier"]) >= 1


def test_parallel_branch_techniques_select_distinct_frontier_branches():
    tree = {
        "frontier": [
            {
                "id": "b1", "source": "hypothesis", "score": 0.9, "title": "Branch 1",
                "untried_techniques": ["scan.raw", "scan.strings"],
            },
            {
                "id": "b2", "source": "hypothesis", "score": 0.8, "title": "Branch 2",
                "untried_techniques": ["scan.strings", "crypto.decode_chain"],
            },
            {
                "id": "b3", "source": "hypothesis", "score": 0.7, "title": "Branch 3",
                "untried_techniques": ["crypto.lcg_truncated"],
            },
            {
                "id": "synthetic", "source": "synthetic", "score": 0.4,
                "title": "Seed", "untried_techniques": ["reverse.stack_vm"],
            },
        ]
    }
    selected = parallel_branch_techniques(
        tree,
        {"scan.raw", "scan.strings", "crypto.decode_chain", "crypto.lcg_truncated", "reverse.stack_vm"},
        attempted={"scan.raw"},
        limit=3,
    )
    assert [item["technique_id"] for item in selected] == [
        "scan.strings", "crypto.decode_chain", "crypto.lcg_truncated",
    ]
    assert [item["branch_id"] for item in selected] == ["b1", "b2", "b3"]
    limited = parallel_branch_techniques(
        tree,
        {"scan.raw", "scan.strings", "crypto.decode_chain"},
        limit=1,
    )
    assert len(limited) == 1 and limited[0]["branch_id"] == "b1"


def test_attack_tree_plan_tool_records_frontier(tools, tmp_path):
    source = tmp_path / "input" / "seed.txt"
    source.parent.mkdir(parents=True, exist_ok=True)
    source.write_text("seed", encoding="utf-8")
    submitted = tools.submit_challenge(
        name="Attack Tree Tool",
        description="multi-stage web chain with state",
        category="web",
        files=[str(source)],
    )
    assert submitted["ok"]
    challenge_id = submitted["challenge_id"]
    added = tools_investigation.add_hypothesis(
        challenge_id,
        title="JWT signing key leaks from backup",
        description="Check backup directory for signing key",
        category="web",
        confidence=0.8,
        techniques=["web.jwt"],
    )
    assert added["ok"]
    planned = tools_investigation.attack_tree_plan(challenge_id)
    assert planned["ok"] is True
    assert planned["next_branch"]["id"]
    assert planned["summary"]["nodes"] >= 1
    assert "frontier" in planned and planned["frontier"]
    runtime = tools.get_runtime()
    events = runtime.db.list_investigation_events(challenge_id, kind="attack_tree", limit=5)
    assert events


def test_independent_review_checks_artifact_integrity_and_description_leaks(tools, tmp_path):
    source = tmp_path / "input" / "artifact.txt"
    source.parent.mkdir(parents=True, exist_ok=True)
    source.write_text("real evidence: flag{artifact_review_ok}", encoding="utf-8")
    submitted = tools.submit_challenge(
        name="Review Test",
        description="The example mentions flag{description_only} in text.",
        category="crypto",
        files=[str(source)],
    )
    assert submitted["ok"]
    challenge_id = submitted["challenge_id"]
    strong = tools.verify_flag(challenge_id, "flag{artifact_review_ok}")
    assert strong["status"] == "strong_candidate"
    review = strong["independent_review"]
    assert review["verdict"] == "confirmed_artifact"
    assert review["requires_followup"] is False
    assert review["checks"]["artifact_refs_valid"] >= 1
    assert review["checks"]["artifact_failures"] == []

    weak = tools.verify_flag(challenge_id, "flag{description_only}")
    assert weak["status"] in {"candidate", "strong_candidate"}
    assert weak["independent_review"]["checks"]["description_leak"] is True
    assert weak["independent_review"]["verdict"] == "needs_more_evidence"
    assert weak["confidence"] < strong["confidence"]
