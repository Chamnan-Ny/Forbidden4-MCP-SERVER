"""Metadata-filtered knowledge retrieval (structured/hybrid search)."""

from __future__ import annotations

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.playbooks import (
    PlaybookStore,
    metadata_matches_filters,
    retrieve_for_challenge,
)


def _settings(tmp_path):
    return Settings(
        workspace=tmp_path,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )


def _playbook(pid: str, *, name: str, category: str = "pwn", **extra):
    data = {
        "id": pid,
        "name": name,
        "category": category,
        "description": extra.pop("description", "Ret2libc workflow using ROP gadgets."),
        "difficulty": extra.pop("difficulty", "hard"),
        "steps": [
            {
                "id": "recon",
                "phase": "analysis",
                "title": "Check protections and leak libc",
                "action": "Run checksec and inspect ROP gadgets.",
            }
        ],
    }
    data.update(extra)
    return data


def test_metadata_filters_on_search_and_multi(tmp_path):
    store = PlaybookStore(_settings(tmp_path))
    store.save_playbook(_playbook(
        "pwn-ret2libc-verified",
        name="Ret2libc verified writeup",
        difficulty="hard",
        architecture="x86_64",
        protections=["NX", "PIE"],
        required_tools=["gdb", "pwntools"],
        source_type="verified_writeup",
        verified=True,
        technique="ret2libc",
        tags=["pwn", "rop"],
        metadata_custom="needle-token",
    ))
    store.save_playbook(_playbook(
        "pwn-ret2libc-easy",
        name="Ret2libc quick note",
        difficulty="easy",
        architecture="x86",
        protections=["NX"],
        required_tools=["python3"],
        source_type="writeup",
        verified=False,
        technique="ret2libc",
        tags=["pwn"],
    ))
    store.save_playbook(_playbook(
        "web-jwt",
        name="JWT ret2libc confusion",
        category="web",
        difficulty="hard",
        source_type="verified_writeup",
        verified=True,
    ))

    assert [doc["title"] for doc in store.search("ret2libc", filters={"difficulty": "hard"})] == [
        "Ret2libc verified writeup", "JWT ret2libc confusion"
    ]
    assert [doc["title"] for doc in store.search(
        "ret2libc", category="pwn", filters={"difficulty": "hard"}
    )] == ["Ret2libc verified writeup"]
    assert [doc["title"] for doc in store.search(
        "ret2libc", filters={"protections": ["NX", "PIE"]}
    )] == ["Ret2libc verified writeup"]
    assert [doc["title"] for doc in store.search(
        "ret2libc", filters={"required_tools": ["gdb"]}
    )] == ["Ret2libc verified writeup"]
    assert [doc["title"] for doc in store.search(
        "ret2libc", filters={"verified": True, "source_type": "verified_writeup"}
    )] == ["Ret2libc verified writeup", "JWT ret2libc confusion"]
    assert [doc["title"] for doc in store.search(
        "ret2libc", filters={"architecture": "x86_64", "technique": "ret2libc"}
    )] == ["Ret2libc verified writeup"]
    assert store.search("ret2libc", filters={"required_tools": ["nonexistent"]}) == []
    assert [doc["title"] for doc in store.search(
        "ret2libc", filters={"tags": ["rop"]}
    )] == ["Ret2libc verified writeup"]
    multi = store.search_multi(
        "ret2libc exploit", category="pwn", limit=5, filters={"difficulty": "hard"}
    )
    assert multi
    assert all(doc["metadata"].get("difficulty") == "hard" for doc in multi)
    assert multi[0]["title"] == "Ret2libc verified writeup"

    result = retrieve_for_challenge(
        _settings(tmp_path),
        {"name": "Ret2libc pwn", "description": "ROP ret2libc binary", "category": "pwn"},
        {"primary_category": "pwn", "signals": ["ret2libc"]},
        filters={"difficulty": "hard", "protections": ["NX"]},
        limit=3,
    )
    assert result["count"] >= 1
    assert all(item["title"] == "Ret2libc verified writeup" for item in result["playbooks"])


def test_metadata_matches_filters_directly():
    doc = {
        "kind": "playbook",
        "title": "RSA attack",
        "metadata": {
            "difficulty": "hard",
            "architecture": "x86_64",
            "protections": ["NX"],
            "required_tools": ["sage"],
            "validation_status": "verified",
            "tags": ["crypto"],
        },
    }
    assert metadata_matches_filters(doc, {"difficulty": "hard"})
    assert metadata_matches_filters(doc, {"min_validation": "verified"})
    assert not metadata_matches_filters(doc, {"min_validation": "partially_verified", "verified": False})
    assert metadata_matches_filters(doc, {"verified": True})
    assert not metadata_matches_filters(doc, {"protections": ["PIE"]})
    assert not metadata_matches_filters(doc, {"required_tools": ["gdb"]})


def test_tools_search_accepts_filters(tools):
    from ctf_hunter_mcp.runtime import get_runtime

    runtime = get_runtime()
    store = PlaybookStore(runtime.settings)
    store.save_playbook(_playbook(
        "filter-integration",
        name="Filter integration playbook",
        difficulty="hard",
        protections=["NX"],
        required_tools=["gdb"],
        verified=True,
        source_type="verified_writeup",
    ))
    found = tools.search_knowledge(
        "ret2libc", filters={"protections": ["NX"], "verified": True}
    )
    assert found["ok"]
    assert any(item["title"] == "Filter integration playbook" for item in found["results"])
    none = tools.search_knowledge("ret2libc", filters={"protections": ["PIE"]})
    assert none["ok"] and none["count"] == 0
    retrieved = tools.retrieve_playbooks(
        "ret2libc ROP", category="pwn", filters={"required_tools": ["gdb"]}, limit=3
    )
    assert retrieved["ok"]
    assert any(
        item["playbook"]["name"] == "Filter integration playbook"
        for item in retrieved["playbooks"]
    )
