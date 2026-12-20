from __future__ import annotations

from pathlib import Path

import pytest


@pytest.fixture(autouse=True)
def isolated_runtime(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("CTF_HUNTER_DATA_DIR", str(tmp_path / "data"))
    monkeypatch.setenv("CTF_HUNTER_WORKSPACE", str(tmp_path / "workspace"))
    monkeypatch.setenv("CTF_HUNTER_CHALLENGES_DIR", str(tmp_path / "challenges"))
    monkeypatch.setenv("CTF_HUNTER_REPORTS_DIR", str(tmp_path / "reports"))
    monkeypatch.setenv("CTF_HUNTER_KNOWLEDGE_DIR", str(tmp_path / "knowledge"))
    monkeypatch.setenv("CTF_HUNTER_SKILLS_DIR", str(tmp_path / "skills"))
    monkeypatch.setenv("CTF_HUNTER_CACHE_DIR", str(tmp_path / "cache"))
    monkeypatch.setenv("CTF_HUNTER_IMPORT_ROOTS", str(tmp_path / "input"))
    monkeypatch.setenv("CTF_HUNTER_ALLOW_NETWORK", "false")
    monkeypatch.setenv("CTF_HUNTER_ENABLE_EXECUTION", "false")
    monkeypatch.setenv("CTF_HUNTER_SKILL_SANDBOX", "false")
    # Tests run without Docker, so the suite must explicitly opt in to host
    # execution; production defaults to refusing the fallback.
    monkeypatch.setenv("CTF_HUNTER_SKILL_HOST_FALLBACK", "true")
    (tmp_path / "input").mkdir()
    (tmp_path / "skills").mkdir()
    from ctf_hunter_mcp.runtime import reset_runtime

    reset_runtime()
    yield
    reset_runtime()


@pytest.fixture
def tools():
    from ctf_hunter_mcp import tools as module

    return module
