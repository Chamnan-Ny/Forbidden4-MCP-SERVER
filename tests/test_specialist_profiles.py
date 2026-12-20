"""Administrator-pinned specialist profile tests (ARTEX-inspired)."""

from __future__ import annotations

import json
from pathlib import Path

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.specialists import SpecialistManager, profile_env_allowed


def _settings(tmp_path: Path, *, config: Path, profile: Path = Path("")) -> Settings:
    return Settings(
        workspace=tmp_path / "workspace",
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        skills_dir=tmp_path / "skills",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        specialists_config=config,
        specialist_profile_file=str(profile) if str(profile) else "",
    )


def _base_config(tmp_path: Path) -> Path:
    config = tmp_path / "specialists.json"
    config.write_text(json.dumps({
        "specialists": {
            "alpha": {
                "name": "Alpha",
                "category": "forensics",
                "transport": "stdio",
                "command": "/bin/true",
                "args": ["--original"],
                "env": {"FROM_CONFIG": "1"},
            },
            "beta": {
                "name": "Beta",
                "category": "misc",
                "transport": "stdio",
                "command": "/bin/true",
            },
        }
    }))
    return config


def test_profile_env_name_policy():
    assert profile_env_allowed("SAFE_MODE")
    assert profile_env_allowed("REA_JADX_HEAP_MIB")
    assert not profile_env_allowed("API_KEY")
    assert not profile_env_allowed("MY_TOKEN")
    assert not profile_env_allowed("DB_PASSWORD")
    assert not profile_env_allowed("CLIENT_SECRET")
    assert not profile_env_allowed("CTF_HUNTER_CTFD_TOKEN")
    assert not profile_env_allowed("bad-name")


def test_profile_overrides_spec_and_is_reapplied_on_reload(tmp_path: Path):
    config = _base_config(tmp_path)
    profile = tmp_path / "profiles.json"
    profile.write_text(json.dumps({
        "alpha": {
            "command": "/bin/echo",
            "args": ["from-profile"],
            "env": {"SAFE_MODE": "1"},
            "cwd": str(tmp_path),
            "startup_timeout": 12,
            "call_timeout": 34,
            "enabled": True,
        }
    }))
    manager = SpecialistManager(_settings(tmp_path, config=config, profile=profile))
    assert manager.profile_status()["profiles_applied"] == 1
    alpha = manager.specs["alpha"]
    assert alpha.command == "/bin/echo"
    assert alpha.args == ["from-profile"]
    assert alpha.env == {"SAFE_MODE": "1"}
    assert alpha.cwd == str(tmp_path)
    assert alpha.startup_timeout == 12
    assert alpha.call_timeout == 34
    # A specialist without a profile keeps its config command.
    assert manager.specs["beta"].command == "/bin/true"

    manager.reload_config()
    assert manager.specs["alpha"].command == "/bin/echo"
    assert manager.profile_status()["profiles_applied"] == 1


def test_forbidden_profile_env_disables_specialist(tmp_path: Path):
    config = _base_config(tmp_path)
    profile = tmp_path / "profiles.json"
    profile.write_text(json.dumps({
        "beta": {"command": "/bin/echo", "args": ["x"], "env": {"SERVICE_TOKEN": "leak"}}
    }))
    manager = SpecialistManager(_settings(tmp_path, config=config, profile=profile))
    assert "beta" in manager.profile_errors
    assert "forbidden profile env name" in manager.profile_errors["beta"]
    assert manager.specs["beta"].enabled is False
    status = manager.status("beta")
    assert status["status"] == "profile_error"
    assert "forbidden" in status["error"]
    result = manager.connect("beta")
    assert result["status"] == "profile_error"


def test_invalid_profile_file_and_unknown_specialist_are_reported(tmp_path: Path):
    config = _base_config(tmp_path)
    missing = tmp_path / "missing.json"
    manager = SpecialistManager(_settings(tmp_path, config=config, profile=missing))
    assert "_file" in manager.profile_errors

    invalid = tmp_path / "invalid.json"
    invalid.write_text("{not json")
    manager = SpecialistManager(_settings(tmp_path, config=config, profile=invalid))
    assert "_file" in manager.profile_errors

    unknown = tmp_path / "unknown.json"
    unknown.write_text(json.dumps({"ghost": {"command": "/bin/true"}}))
    manager = SpecialistManager(_settings(tmp_path, config=config, profile=unknown))
    assert "ghost" in manager.profile_errors
    assert "unknown specialist" in manager.profile_errors["ghost"]
