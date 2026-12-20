from __future__ import annotations

import json
import sys
from pathlib import Path

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.planner import strategy
from ctf_hunter_mcp.specialists import SpecialistManager, static_recommendations

FIXTURE = Path(__file__).parent / "fixtures" / "echo_specialist.py"


def _settings(tmp_path: Path) -> Settings:
    return Settings(
        workspace=tmp_path / "workspace",
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )


def _manager(tmp_path: Path) -> SpecialistManager:
    settings = _settings(tmp_path)
    settings.ensure_directories()
    config = tmp_path / "specialists.json"
    config.write_text(json.dumps({
        "specialists": {
            "echo": {
                "name": "Echo specialist",
                "description": "test",
                "category": "misc",
                "categories": ["misc", "crypto"],
                "transport": "stdio",
                "command": sys.executable,
                "args": [str(FIXTURE)],
                "enabled": True,
                "priority": 50,
            }
        }
    }))
    return SpecialistManager(settings, config_path=config)


def test_specialist_connect_search_and_call(tmp_path):
    manager = _manager(tmp_path)
    try:
        status = manager.connect("echo")
        assert status["status"] == "connected", status
        assert status["tools"] == 2
        found = manager.search(query="echo", limit=5)
        assert found["count"] >= 1
        assert found["tools"][0]["qualified_name"] == "echo::echo"
        called = manager.call("echo", {"text": "hello"}, server="echo")
        assert called["ok"] is True
        assert "hello" in called["text"]
        added = manager.call("add", {"left": 2, "right": 3}, server="echo")
        assert added["ok"] is True
        assert "5" in added["text"]
        health = manager.status("echo")
        assert health["status"] == "connected"
    finally:
        manager.close()


def test_missing_env_is_graceful(tmp_path):
    manager = _manager(tmp_path)
    try:
        manager.specs["echo"].requires_env = ["DEFINITELY_NOT_SET_FOR_TEST"]
        status = manager.status("echo")
        assert status["status"] == "missing_env"
        result = manager.connect("echo")
        assert result["status"] == "missing_env"
    finally:
        manager.close()


def test_static_category_recommendations():
    routes = static_recommendations("stego", ["lsb"], [{"tools": ["img_detect"]}])
    assert any(item["server"] == "steganography" for item in routes)
    assert routes[0]["playbook_tool_hints"] == ["img_detect"]


def test_strategy_contains_specialist_recommendations(tmp_path, monkeypatch):
    monkeypatch.setenv("CTF_HUNTER_DATA_DIR", str(tmp_path / "data"))
    monkeypatch.setenv("CTF_HUNTER_WORKSPACE", str(tmp_path / "workspace"))
    monkeypatch.setenv("CTF_HUNTER_CHALLENGES_DIR", str(tmp_path / "challenges"))
    monkeypatch.setenv("CTF_HUNTER_REPORTS_DIR", str(tmp_path / "reports"))
    monkeypatch.setenv("CTF_HUNTER_KNOWLEDGE_DIR", str(tmp_path / "knowledge"))
    from ctf_hunter_mcp.config import get_settings
    from ctf_hunter_mcp.db import Database
    from ctf_hunter_mcp.models import SolveBudget

    settings = get_settings()
    settings.ensure_directories()
    db = Database(settings.db_path)
    result = strategy(
        settings,
        db,
        challenge={"description": "hidden LSB image", "category": "stego"},
        attachments=[{"name": "x.png", "kind": "image", "size": 100, "sha256": "a"}],
        classification={"primary": "stego", "secondary": [], "signals": ["lsb"], "confidence": 0.9},
        budget=SolveBudget(),
    )
    assert "specialist_recommendations" in result
    assert any(item["server"] == "steganography" for item in result["specialist_recommendations"])


def test_specialist_result_cache_avoids_duplicate_calls(tmp_path):
    manager = _manager(tmp_path)
    try:
        manager.connect("echo")
        first = manager.call("echo", {"text": "cached"}, server="echo")
        second = manager.call("echo", {"text": "cached"}, server="echo")
        assert first["ok"] and second["ok"]
        assert second.get("cached") is True
        assert manager.cache_stats()["entries"] >= 1
        cleared = manager.clear_cache()
        assert cleared["removed"] >= 1
    finally:
        manager.close()


def test_tool_argument_inference_from_challenge_context():
    from ctf_hunter_mcp.tools_specialists import _tool_arguments

    tool = {
        "input_schema": {
            "type": "object",
            "properties": {"query": {"type": "string"}, "path": {"type": "string"}},
            "required": ["query"],
        }
    }
    args, missing = _tool_arguments(
        tool,
        {"query": "pcap dns exfiltration", "path": "/tmp/a.pcap"},
        {},
    )
    assert args["query"] == "pcap dns exfiltration"
    assert args["path"] == "/tmp/a.pcap"
    assert missing == []


def test_orchestrate_specialists_selects_and_invokes(tmp_path, monkeypatch):
    from ctf_hunter_mcp import tools_specialists

    manager = _manager(tmp_path)
    try:
        manager.connect("echo")
        monkeypatch.setattr(tools_specialists, "_manager", lambda: manager)
        monkeypatch.setattr(tools_specialists, "get_runtime", lambda: object())
        dry = tools_specialists.orchestrate_specialists(
            query="echo",
            category="misc",
            tool_names=["echo::echo"],
            arguments={"text": "hello"},
            dry_run=True,
        )
        assert dry["ok"] and dry["selected"]
        live = tools_specialists.orchestrate_specialists(
            query="echo",
            category="misc",
            tool_names=["echo::echo"],
            arguments={"text": "hello"},
            dry_run=False,
        )
        assert live["ok"]
        assert "hello" in live["combined_text"]
    finally:
        manager.close()


def test_map_playbook_steps_dedupes_and_executes(tmp_path):
    from ctf_hunter_mcp.specialists import (
        execute_mapped_steps,
        map_playbook_steps,
    )

    manager = _manager(tmp_path)
    try:
        manager.connect("echo")
        playbook = {
            "category": "misc",
            "when": {"signals": ["echo test"]},
            "steps": [
                {
                    "id": "first",
                    "order": 1,
                    "title": "Echo once",
                    "action": "Call the echo tool.",
                    "tools": ["echo"],
                },
                {
                    "id": "second",
                    "order": 2,
                    "title": "Echo again",
                    "action": "Call the same tool again.",
                    "tools": ["echo"],
                },
                {
                    "id": "third",
                    "order": 3,
                    "title": "Unknown tool",
                    "action": "No matching specialist tool exists.",
                    "tools": ["definitely_not_a_tool"],
                },
            ],
        }
        mapping = map_playbook_steps(playbook, manager)
        assert mapping["steps"][0]["candidates"][0]["qualified_name"] == "echo::echo"
        assert mapping["steps"][1]["candidates"][0].get("skip") is True
        assert mapping["steps"][2]["candidates"][0]["tool"] == ""
        dry = execute_mapped_steps(
            mapping,
            manager,
            arguments_by_step={"first": {"text": "hello"}, "second": {"text": "hello"}},
            dry_run=True,
        )
        assert len(dry["selected"]) == 1
        live = execute_mapped_steps(
            mapping,
            manager,
            arguments_by_step={"first": {"text": "hello"}, "second": {"text": "hello"}},
            dry_run=False,
        )
        assert live["ok"] is True
        assert "hello" in live["results"][0]["result"]["text"]
    finally:
        manager.close()


def test_map_playbook_steps_records_tool_errors(tmp_path, monkeypatch):
    from ctf_hunter_mcp.specialists import (
        execute_mapped_steps,
        map_playbook_steps,
    )

    manager = _manager(tmp_path)
    try:
        manager.connect("echo")
        mapping = map_playbook_steps(
            {
                "category": "misc",
                "steps": [
                    {
                        "id": "first",
                        "title": "Echo",
                        "action": "Call echo.",
                        "tools": ["echo"],
                    }
                ],
            },
            manager,
        )
        monkeypatch.setattr(
            manager,
            "call",
            lambda *args, **kwargs: (_ for _ in ()).throw(RuntimeError("boom")),
        )
        result = execute_mapped_steps(
            mapping,
            manager,
            arguments_by_step={"first": {"text": "hello"}},
            dry_run=False,
        )
        assert result["ok"] is False
        assert result["errors"][0]["error"].startswith("RuntimeError")
    finally:
        manager.close()
