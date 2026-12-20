"""Tool capability inventory, alternatives, and adaptive resource budgets."""

from __future__ import annotations

from pathlib import Path

from ctf_hunter_mcp.capabilities import (
    CapabilityManager,
    recommended_budget,
    resource_snapshot,
)
from ctf_hunter_mcp.config import Settings


def _settings(tmp_path: Path) -> Settings:
    return Settings(
        workspace=tmp_path / "workspace",
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        max_parallel=6,
    )


def test_inventory_reports_actual_availability_and_versions(tmp_path):
    settings = _settings(tmp_path)
    manager = CapabilityManager(settings)
    inventory = manager.inventory(force=True)
    assert inventory["count"] >= 20
    entries = {item["name"]: item for item in inventory["tools"]}
    # python3 and cryptography are present in the project environment.
    assert entries["python3"]["available"] is True
    assert entries["python3"]["path"]
    assert entries["python3"]["version"]
    assert entries["cryptography"]["available"] is True
    assert entries["cryptography"]["kind"] == "python"
    assert manager.check_tool("cryptography")["available"] is True
    assert manager.check_tool("PIL")["available"] is True
    assert manager.missing_for_tools(["python3", "cryptography", "PIL"]) == []
    # Nonsense tool entries are not fabricated.
    assert "definitely-not-a-real-tool" not in entries
    missing = manager.missing_for_tools(["python3", "definitely-missing-tool-xyz"])
    assert len(missing) == 1
    assert missing[0]["tool"] == "definitely-missing-tool-xyz"
    assert "alternatives" in missing[0]
    # Cached inventory avoids re-probing but stays structurally identical.
    cached = manager.inventory(force=False)
    assert cached["available_count"] == inventory["available_count"]


def test_alternatives_and_guidance(tmp_path):
    settings = _settings(tmp_path)
    manager = CapabilityManager(settings)
    detail = manager.alternatives_for("binwalk")
    assert detail["tool"] == "binwalk"
    alternatives = {item["name"] for item in detail["alternatives"]}
    assert {"foremost", "scalpel", "python-carve"} & alternatives
    assert detail["guidance"]
    if not detail["available"]:
        assert all("available" in item for item in detail["alternatives"])
    unknown = manager.check_tool("python3")
    assert unknown["available"] is True
    alias = manager.check_tool("pwntools")
    assert alias["normalized"] in {"pwnlib", "pwntools"}


def test_resource_snapshot_and_adaptive_budgets(tmp_path):
    settings = _settings(tmp_path)
    snapshot = resource_snapshot(settings)
    assert snapshot["cpu_count"] >= 1
    assert snapshot["disk"]["total_mb"] >= 0
    assert "memory_available_mb" in snapshot
    easy = recommended_budget(
        {"complexity": "easy"}, attachments=[], artifact_count=1,
        resources=snapshot, settings=settings,
    )
    expert = recommended_budget(
        {"complexity": "expert"}, attachments=[{"name": "a"}] * 20,
        artifact_count=80, resources=snapshot, settings=settings,
    )
    assert expert["max_techniques"] > easy["max_techniques"]
    assert expert["time_budget_seconds"] > easy["time_budget_seconds"]
    assert 1 <= easy["max_parallel"] <= 4
    low_memory = recommended_budget(
        {"complexity": "hard"},
        resources={"cpu_count": 8, "memory_available_mb": 256,
                   "disk": {"free_mb": 20000}},
        settings=settings,
    )
    assert low_memory["max_parallel"] == 1
    assert any("low memory" in item for item in low_memory["rationale"])
    low_disk = recommended_budget(
        {"complexity": "medium"},
        resources={"cpu_count": 4, "memory_available_mb": 4096,
                   "disk": {"free_mb": 100}},
        settings=settings,
    )
    assert low_disk["max_parallel"] == 1
    assert any("low disk" in item for item in low_disk["rationale"])
    assert low_disk["allow_network"] is False
    assert low_disk["allow_execution"] is False
