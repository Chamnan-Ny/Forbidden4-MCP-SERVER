"""Live tool catalog hygiene: names, deprecation metadata, generated docs."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _catalog():
    import ctf_hunter_mcp.server  # noqa: F401  (registers every tool module)
    from ctf_hunter_mcp.tool_catalog import catalog_entries

    return catalog_entries()


def test_catalog_deprecates_aliases_and_lists_status_tool():
    entries = _catalog()
    names = {entry["name"] for entry in entries}
    assert "get_server_status" in names
    assert "search_tool_catalog" in names
    assert "ingest_writeup_batch" in names
    assert "prune_writeup_duplicates" in names
    assert "_skill_status" not in names  # internal helper hidden by default
    alias = next(entry for entry in entries if entry["name"] == "record_execution")
    assert alias["deprecated"] is True
    assert alias["replaced_by"] == "record_playbook_outcome"
    assert "[DEPRECATED" in alias["description"]
    # Every registered tool is unique and has a non-empty summary.
    assert len(names) == len(entries)
    assert all(entry["summary"] for entry in entries)


def test_generated_catalog_matches_live_registration():
    from ctf_hunter_mcp.tool_catalog import render_catalog_markdown

    generated = (ROOT / "docs" / "TOOL_CATALOG.generated.md").read_text(encoding="utf-8")
    assert generated == render_catalog_markdown()
    assert "record_execution" in generated and "deprecated -> `record_playbook_outcome`" in generated


def test_docs_tool_references_resolve():
    from ctf_hunter_mcp.tool_catalog import audit_markdown_references

    names = {entry["name"] for entry in _catalog()}
    for kind, relpath in (("tools", "docs/TOOLS.md"), ("agents", "AGENTS.md")):
        text = (ROOT / relpath).read_text(encoding="utf-8")
        audit = audit_markdown_references(text, names, kind=kind)
        assert audit["referenced"] > 0, relpath
        assert audit["missing"] == [], relpath


def test_tool_visibility_policy(monkeypatch):
    from ctf_hunter_mcp.tool_catalog import hidden_by_policy

    monkeypatch.delenv("CTF_HUNTER_EXPOSE_INTERNAL_TOOLS", raising=False)
    monkeypatch.delenv("CTF_HUNTER_HIDE_TOOLS", raising=False)
    monkeypatch.delenv("CTF_HUNTER_HIDE_TOOL_PATTERNS", raising=False)
    assert hidden_by_policy("_skill_status") == "internal"
    assert hidden_by_policy("get_server_status") == ""
    monkeypatch.setenv("CTF_HUNTER_EXPOSE_INTERNAL_TOOLS", "1")
    assert hidden_by_policy("_skill_status") == ""
    monkeypatch.setenv("CTF_HUNTER_HIDE_TOOLS", "get_server_status, list_ingest_jobs")
    assert hidden_by_policy("list_ingest_jobs") == "CTF_HUNTER_HIDE_TOOLS"
    monkeypatch.setenv("CTF_HUNTER_HIDE_TOOL_PATTERNS", "pwn_*,geo_*")
    assert hidden_by_policy("pwn_plan") == "CTF_HUNTER_HIDE_TOOL_PATTERNS"
    assert hidden_by_policy("geo_ocr") == "CTF_HUNTER_HIDE_TOOL_PATTERNS"
    assert hidden_by_policy("submit_challenge") == ""


def test_deferred_profile_exposes_gateway_and_hides_long_tail(monkeypatch):
    from ctf_hunter_mcp.tool_catalog import hidden_by_policy

    monkeypatch.delenv("CTF_HUNTER_HIDE_TOOLS", raising=False)
    monkeypatch.delenv("CTF_HUNTER_HIDE_TOOL_PATTERNS", raising=False)
    monkeypatch.setenv("CTF_HUNTER_TOOL_PROFILE", "deferred")
    assert hidden_by_policy("get_server_status") == ""
    assert hidden_by_policy("search_tool_catalog") == ""
    assert hidden_by_policy("call_deferred_tool") == ""
    assert hidden_by_policy("rsa_attack") == "profile:deferred"
    assert hidden_by_policy("pwn_plan") == "profile:deferred"
    # Explicit hide patterns still win over the deferred profile.
    monkeypatch.setenv("CTF_HUNTER_HIDE_TOOL_PATTERNS", "pwn_*")
    assert hidden_by_policy("pwn_plan") == "CTF_HUNTER_HIDE_TOOL_PATTERNS"
    monkeypatch.delenv("CTF_HUNTER_HIDE_TOOL_PATTERNS", raising=False)
    monkeypatch.setenv("CTF_HUNTER_TOOL_PROFILE", "core")
    assert hidden_by_policy("rsa_attack") == "profile:core"
    assert hidden_by_policy("call_deferred_tool") == "profile:core"


def test_lite_profile_exposes_workflow_surface_and_gateway(monkeypatch):
    from ctf_hunter_mcp.tool_catalog import hidden_by_policy

    monkeypatch.delenv("CTF_HUNTER_HIDE_TOOLS", raising=False)
    monkeypatch.delenv("CTF_HUNTER_HIDE_TOOL_PATTERNS", raising=False)
    monkeypatch.setenv("CTF_HUNTER_TOOL_PROFILE", "lite")
    assert hidden_by_policy("get_server_status") == ""
    assert hidden_by_policy("start_autonomous_solve") == ""
    assert hidden_by_policy("attack_tree_plan") == ""
    assert hidden_by_policy("call_deferred_tool") == ""
    assert hidden_by_policy("rsa_attack") == "profile:lite"
    assert hidden_by_policy("pwn_plan") == "profile:lite"
    monkeypatch.setenv("CTF_HUNTER_TOOL_PROFILE", "full")
    assert hidden_by_policy("pwn_plan") == ""


def test_core_profile_and_core_names_exist(monkeypatch):
    from ctf_hunter_mcp.tool_catalog import CORE_TOOL_NAMES, hidden_by_policy

    names = {entry["name"] for entry in _catalog()}
    assert CORE_TOOL_NAMES <= names, sorted(CORE_TOOL_NAMES - names)
    monkeypatch.setenv("CTF_HUNTER_TOOL_PROFILE", "core")
    assert hidden_by_policy("get_server_status") == ""
    assert hidden_by_policy("analyze_challenge") == ""
    assert hidden_by_policy("pwn_plan") == "profile:core"
    assert hidden_by_policy("geo_ocr") == "profile:core"
    monkeypatch.setenv("CTF_HUNTER_TOOL_PROFILE", "full")
    assert hidden_by_policy("pwn_plan") == ""
