"""Tests for the persistent GitHub ingestion source registry."""

from __future__ import annotations

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.playbooks import PlaybookStore
from ctf_hunter_mcp.sources import add_source, list_sources, remove_source


def settings(tmp_path):
    return Settings(
        workspace=tmp_path,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )


def test_source_registry_add_list_remove(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    added = add_source(
        store,
        "https://github.com/Gems52/deadface-ctf-2026-writeups",
        limit=5,
    )
    assert added["action"] == "added"
    assert added["source"]["kind"] == "repo"
    listed = list_sources(store)
    assert listed["count"] == 1
    assert listed["sources"][0]["source_id"] == added["source"]["source_id"]
    removed = remove_source(store, added["source"]["source_id"])
    assert removed["removed"] == added["source"]["source_id"]
    assert list_sources(store)["count"] == 0


def test_source_registry_updates_existing(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    first = add_source(store, "hax1ng", limit=3)
    second = add_source(store, "hax1ng", limit=7)
    assert second["action"] == "updated"
    assert second["source"]["source_id"] == first["source"]["source_id"]
    assert second["source"]["limit"] == 7
    assert list_sources(store)["count"] == 1
