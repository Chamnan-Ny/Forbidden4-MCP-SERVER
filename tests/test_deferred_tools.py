"""Deferred tool profile: compact advertised surface + searchable/invokable proxy."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest
from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

PROJECT = Path(__file__).resolve().parents[1]


@pytest.mark.asyncio
async def test_deferred_profile_mcp_proxy_and_search(tmp_path):
    env = dict(os.environ)
    env.update({
        "CTF_HUNTER_DATA_DIR": str(tmp_path / "data"),
        "CTF_HUNTER_WORKSPACE": str(tmp_path / "workspace"),
        "CTF_HUNTER_CHALLENGES_DIR": str(tmp_path / "challenges"),
        "CTF_HUNTER_REPORTS_DIR": str(tmp_path / "reports"),
        "CTF_HUNTER_IMPORT_ROOTS": str(tmp_path / "input"),
        "CTF_HUNTER_TOOL_PROFILE": "deferred",
    })
    (tmp_path / "input").mkdir(exist_ok=True)
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "ctf_hunter_mcp"],
        cwd=str(PROJECT),
        env=env,
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listed = await session.list_tools()
            names = {tool.name for tool in listed.tools}
            assert "get_server_status" in names
            assert "search_tool_catalog" in names
            assert "call_deferred_tool" in names
            assert "rsa_attack" not in names
            assert "payload_library" not in names
            # The deferred profile must be dramatically smaller than full (319).
            assert len(names) == 103  # 102 core tools + validated gateway

            status = await session.call_tool("get_server_status", {})
            status_data = json.loads(status.content[0].text)
            assert status_data["ok"] is True
            assert status_data["tool_catalog"]["profile"] == "deferred"
            assert status_data["tool_catalog"]["deferred_count"] > 150
            assert status_data["tool_catalog"]["invoke_deferred"] == "call_deferred_tool"

            searched = await session.call_tool(
                "search_tool_catalog", {"query": "payload_library", "limit": 10}
            )
            searched_data = json.loads(searched.content[0].text)
            match = next(
                item for item in searched_data["tools"] if item["name"] == "payload_library"
            )
            assert match["deferred"] is True
            assert match["invoke_with"] == "call_deferred_tool"

            called = await session.call_tool(
                "call_deferred_tool",
                {
                    "name": "payload_library",
                    "arguments": {"category": "sqli", "limit": 1},
                },
            )
            called_data = json.loads(called.content[0].text)
            assert called_data["ok"] is True
            assert called_data["count"] >= 1

            invalid = await session.call_tool(
                "call_deferred_tool",
                {"name": "get_server_status", "arguments": {}},
            )
            invalid_data = json.loads(invalid.content[0].text)
            assert invalid_data["ok"] is False
            assert "not deferred" in invalid_data["error"]

            bad_args = await session.call_tool(
                "call_deferred_tool",
                {"name": "payload_library", "arguments": {"unexpected_kw": 1}},
            )
            bad_data = json.loads(bad_args.content[0].text)
            assert bad_data["ok"] is False
            assert "error" in bad_data


@pytest.mark.asyncio
async def test_lite_profile_mcp_proxy_and_search(tmp_path):
    env = dict(os.environ)
    env.update({
        "CTF_HUNTER_DATA_DIR": str(tmp_path / "data"),
        "CTF_HUNTER_WORKSPACE": str(tmp_path / "workspace"),
        "CTF_HUNTER_CHALLENGES_DIR": str(tmp_path / "challenges"),
        "CTF_HUNTER_REPORTS_DIR": str(tmp_path / "reports"),
        "CTF_HUNTER_IMPORT_ROOTS": str(tmp_path / "input"),
        "CTF_HUNTER_TOOL_PROFILE": "lite",
    })
    (tmp_path / "input").mkdir(exist_ok=True)
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "ctf_hunter_mcp"],
        cwd=str(PROJECT),
        env=env,
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listed = await session.list_tools()
            names = {tool.name for tool in listed.tools}
            assert "start_autonomous_solve" in names
            assert "attack_tree_plan" in names
            assert "call_deferred_tool" in names
            assert "rsa_attack" not in names
            assert "pwn_plan" not in names
            assert len(names) == 46  # 45 workflow essentials + validated gateway

            status = await session.call_tool("get_server_status", {})
            status_data = json.loads(status.content[0].text)
            assert status_data["ok"] is True
            assert status_data["tool_catalog"]["profile"] == "lite"
            assert status_data["tool_catalog"]["deferred_count"] > 200

            called = await session.call_tool(
                "call_deferred_tool",
                {"name": "rsa_attack", "arguments": {"p": 61, "q": 53, "e": 17, "n": 3233}},
            )
            called_data = json.loads(called.content[0].text)
            assert called_data.get("ok") is not False
