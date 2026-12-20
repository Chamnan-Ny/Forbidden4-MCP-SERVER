"""Approved tool installation: dry-run, gating, argv safety, verification."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from ctf_hunter_mcp import capabilities
from ctf_hunter_mcp.capabilities import CapabilityManager
from ctf_hunter_mcp.config import Settings


def _settings(tmp_path: Path, *, allow: bool = False) -> Settings:
    return Settings(
        workspace=tmp_path / "workspace",
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        allow_tool_install=allow,
    )


def _fake_manager(tmp_path: Path, monkeypatch, *, allow: bool):
    monkeypatch.setitem(
        capabilities.INSTALL_RECIPES,
        "zz-fake-tool",
        {"manager": "pip", "package": "zz-fake-package"},
    )
    manager = CapabilityManager(_settings(tmp_path, allow=allow))
    state = {"installed": False, "calls": []}

    def fake_check(name: str, *, force: bool = False):
        installed = bool(state["installed"]) and name == "zz-fake-tool"
        return {
            "requested": name,
            "normalized": name,
            "kind": "binary",
            "available": installed,
            "path": str(tmp_path / "bin" / name) if installed else "",
            "version": "1.2.3" if installed else "",
            "alternatives": [],
            "alternatives_detail": [],
        }

    def fake_run(argv, *, timeout=300):
        state["calls"].append({"argv": list(argv), "timeout": timeout})
        state["installed"] = True
        return {
            "exit_code": 0,
            "stdout": "installed",
            "stderr": "",
            "duration_ms": 42,
        }

    monkeypatch.setattr(manager, "check_tool", fake_check)
    monkeypatch.setattr(manager, "_run_install", fake_run)
    return manager, state


def test_install_tool_dry_run_and_approval_gates(tmp_path, monkeypatch):
    manager, state = _fake_manager(tmp_path, monkeypatch, allow=False)
    dry = manager.install_tool("zz-fake-tool")
    assert dry["ok"] is True and dry["dry_run"] is True
    assert dry["manager"] == "pip"
    assert dry["argv"][:3] == [sys.executable, "-m", "pip"]
    assert "zz-fake-package" in dry["argv"]
    assert state["calls"] == []

    unapproved = manager.install_tool("zz-fake-tool", dry_run=False, approve=False)
    assert unapproved["ok"] is False
    assert unapproved["error"] == "approval_required"
    assert state["calls"] == []

    disabled = manager.install_tool("zz-fake-tool", dry_run=False, approve=True)
    assert disabled["ok"] is False
    assert disabled["error"] == "tool_install_disabled"
    assert state["calls"] == []

    unknown = manager.install_tool("zz-unknown-tool")
    assert unknown["ok"] is False and unknown["error"] == "no_approved_recipe"


def test_install_tool_executes_allowlisted_recipe_and_verifies(tmp_path, monkeypatch):
    manager, state = _fake_manager(tmp_path, monkeypatch, allow=True)
    result = manager.install_tool("zz-fake-tool", dry_run=False, approve=True, timeout=60)
    assert result["ok"] is True
    assert result["verified"] is True
    assert result["available"] is True
    assert result["recorded"] is True
    assert result["path"].endswith("zz-fake-tool")
    assert result["version"] == "1.2.3"
    assert state["calls"] and state["calls"][0]["argv"][-1] == "zz-fake-package"
    log_path = tmp_path / "data" / "installed_tools.json"
    assert log_path.is_file()
    history = json.loads(log_path.read_text(encoding="utf-8"))
    assert history and history[-1]["tool"] == "zz-fake-tool"
    assert history[-1]["verified"] is True

    again = manager.install_tool("zz-fake-tool", dry_run=False, approve=True)
    assert again["ok"] is True
    assert again["already_installed"] is True
    assert len(state["calls"]) == 1


def test_install_tool_failed_command_and_verification(tmp_path, monkeypatch):
    manager, state = _fake_manager(tmp_path, monkeypatch, allow=True)

    def fail_run(argv, *, timeout=300):
        state["calls"].append(list(argv))
        return {"exit_code": 100, "stdout": "", "stderr": "network error", "duration_ms": 5}

    monkeypatch.setattr(manager, "_run_install", fail_run)
    failed = manager.install_tool("zz-fake-tool", dry_run=False, approve=True)
    assert failed["ok"] is False
    assert failed["error"] == "install_failed"
    assert failed["verified"] is False

    manager2, state2 = _fake_manager(tmp_path / "second", monkeypatch, allow=True)

    def noop_run(argv, *, timeout=300):
        state2["calls"].append(list(argv))
        return {"exit_code": 0, "stdout": "ok", "stderr": "", "duration_ms": 5}

    monkeypatch.setattr(manager2, "_run_install", noop_run)
    not_verified = manager2.install_tool("zz-fake-tool", dry_run=False, approve=True)
    assert not_verified["ok"] is False
    assert not_verified["error"] == "verification_failed"
    assert not_verified["verified"] is False
