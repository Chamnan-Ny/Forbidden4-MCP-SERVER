"""Regression tests for the security boundaries added in the audit fixes.

Every test here maps to a concrete finding: scope enforcement, dangerous
defaults, credential inheritance, sandbox downgrade, and decompression bombs.
"""

from __future__ import annotations

import gzip
import inspect
from pathlib import Path

import pytest

from ctf_hunter_mcp import envsafe, scope
from ctf_hunter_mcp.config import Settings


# --------------------------------------------------------------- target scope
def test_scope_accepts_matching_target():
    info = scope.enforce("http://127.0.0.1:8080", "http://127.0.0.1:8080/FUZZ")
    assert info["scope"] == "challenge_target"
    assert info["port"] == 8080


def test_scope_treats_default_ports_as_equivalent():
    info = scope.enforce("https://example.test", "http://example.test/login")
    assert info["scope"] == "challenge_target"


def test_scope_rejects_foreign_host():
    with pytest.raises(scope.ScopeError) as excinfo:
        scope.enforce("http://example.test:8080", "http://evil.test:8080/FUZZ")
    assert excinfo.value.code == "out_of_scope"


def test_scope_rejects_foreign_port():
    with pytest.raises(scope.ScopeError) as excinfo:
        scope.enforce("http://example.test:8080", "http://example.test:9090/")
    assert excinfo.value.code == "out_of_scope"


def test_scope_always_blocks_metadata():
    for host in ("169.254.169.254", "metadata.google.internal", "[fd00:ec2::254]"):
        with pytest.raises(scope.ScopeError) as excinfo:
            scope.enforce("", f"http://{host}/latest/meta-data", allow_unlisted=True)
        assert excinfo.value.code == "blocked_host"


def test_scope_blocks_private_pivot_from_public_target():
    with pytest.raises(scope.ScopeError) as excinfo:
        scope.enforce("https://challenge.example", "http://127.0.0.1:8000/")
    assert excinfo.value.code in {"out_of_scope", "blocked_host"}


def test_scope_unlisted_private_requires_opt_in():
    with pytest.raises(scope.ScopeError):
        scope.enforce("", "http://127.0.0.1:8000/", allow_unlisted=True)
    info = scope.enforce(
        "", "http://127.0.0.1:8000/", allow_unlisted=True, allow_private=True
    )
    assert info["private_target"] is True


def test_scope_rejects_non_http_scheme():
    with pytest.raises(scope.ScopeError) as excinfo:
        scope.enforce("", "file:///etc/passwd", allow_unlisted=True)
    assert excinfo.value.code == "invalid_url"


# --------------------------------------------------- web tools fail closed
def test_web_fuzz_requires_network_permission(tools):
    from ctf_hunter_mcp import tools_web_scan

    result = tools_web_scan.web_fuzz(url="http://example.test/FUZZ")
    assert result["ok"] is False
    assert result["error"]["code"] == "network_not_authorized"


def test_web_fuzz_rejects_out_of_scope_url(tools):
    from ctf_hunter_mcp import tools_web_scan

    submitted = tools.submit_challenge(
        name="scope test",
        description="",
        category="web",
        target="http://127.0.0.1:8000",
    )
    result = tools_web_scan.web_fuzz(
        url="http://evil.test/FUZZ",
        challenge_id=submitted["challenge_id"],
        allow_network=True,
    )
    assert result["ok"] is False
    assert result["error"]["code"] == "out_of_scope"


def test_sqlmap_scan_rejects_unknown_challenge(tools):
    from ctf_hunter_mcp import tools_web_scan

    result = tools_web_scan.sqlmap_scan(
        url="http://example.test/", challenge_id="ch_missing", allow_network=True
    )
    assert result["ok"] is False
    assert result["error"]["code"] == "unknown_challenge"


# --------------------------------------------------------- dangerous defaults
def test_ssti_exploit_is_off_by_default():
    from ctf_hunter_mcp import tools_web_scan, web_scan

    assert inspect.signature(tools_web_scan.ssti_probe).parameters["exploit"].default is False
    assert inspect.signature(web_scan.ssti_probe).parameters["exploit"].default is False


def test_browser_defaults_to_offline():
    from ctf_hunter_mcp import tools
    from ctf_hunter_mcp.browser import BrowserRunner

    assert inspect.signature(tools.browser_automation).parameters["network"].default == "none"
    assert inspect.signature(BrowserRunner.run).parameters["network"].default == "none"
    assert inspect.signature(tools.run_playbook_step).parameters["network"].default == "none"
    # run_solver was already correct; keep it locked in.
    assert inspect.signature(tools.run_solver).parameters["network"].default == "none"


# ------------------------------------------------------- environment hygiene
def test_child_env_drops_credentials(monkeypatch):
    monkeypatch.setenv("PATH", "/usr/bin")
    monkeypatch.setenv("CTFD_TOKEN", "secret-ctfd")
    monkeypatch.setenv("GITHUB_TOKEN", "ghp_secret")
    monkeypatch.setenv("NEO4J_PASSWORD", "hunter2")
    monkeypatch.setenv("BURP_MCP_TOKEN", "burp")
    monkeypatch.setenv("OPENAI_API_KEY", "sk-secret")
    monkeypatch.setenv("CTF_HUNTER_ECDH_WORDS", "desk-tag")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "aws")
    env = envsafe.child_env()
    assert env["PATH"] == "/usr/bin"
    assert env["CTF_HUNTER_ECDH_WORDS"] == "desk-tag"
    for key in ("CTFD_TOKEN", "GITHUB_TOKEN", "NEO4J_PASSWORD", "BURP_MCP_TOKEN",
                "OPENAI_API_KEY", "AWS_SECRET_ACCESS_KEY"):
        assert key not in env


def test_child_env_keep_cannot_reintroduce_secret(monkeypatch):
    monkeypatch.setenv("CTFD_TOKEN", "secret-ctfd")
    env = envsafe.child_env(keep=["CTFD_TOKEN"])
    assert "CTFD_TOKEN" not in env


def test_child_env_accepts_explicit_extra(monkeypatch):
    monkeypatch.setenv("SECRET", "x")
    env = envsafe.child_env({"FIELD_WRAP": "aa"})
    assert env["FIELD_WRAP"] == "aa"
    assert "SECRET" not in env


# ------------------------------------------------------- sandbox downgrade
def test_skill_refuses_host_fallback_by_default(tmp_path, monkeypatch):
    from ctf_hunter_mcp.db import Database
    from ctf_hunter_mcp.models import SolveBudget
    from ctf_hunter_mcp.skills import Skill, run_skill
    from ctf_hunter_mcp.techniques.base import TechniqueContext

    settings = Settings(
        workspace=tmp_path / "workspace",
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        skills_dir=tmp_path / "skills",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        skill_sandbox=True,
        skill_host_fallback=False,
        solver_image="definitely-not-built:test",
    )
    db = Database(settings.data_dir / "hunter.db")
    challenge = db.create_challenge(
        name="fallback",
        description="",
        category="misc",
        flag_regex="",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=settings.workspace,
    )
    skill = Skill(
        id="test/host-fallback",
        name="host fallback",
        description="",
        category="misc",
        auto=True,
        trusted=True,
        sandbox=True,
        body="## step\n\n```bash\ntouch should-not-exist\n```\n",
        path=str(tmp_path / "skill.md"),
    )
    context = TechniqueContext(
        settings=settings,
        db=db,
        challenge=challenge,
        attachments=[],
        classification={},
        run_id="run_test",
        budget=SolveBudget().model_dump(),
    )
    result = run_skill(skill, context)
    assert result.status in {"failed", "no_signal"}
    assert "host fallback refused" in result.error
    assert not (settings.workspace / "should-not-exist").exists()


# ---------------------------------------------------------- decompression bomb
def test_gzip_bomb_is_refused(tmp_path, monkeypatch):
    from ctf_hunter_mcp import workspace as workspace_module

    monkeypatch.setattr(workspace_module, "MAX_ARCHIVE_BYTES", 64 * 1024)
    source = tmp_path / "bomb.txt.gz"
    with gzip.open(source, "wb") as handle:
        handle.write(b"A" * (256 * 1024))
    destination = tmp_path / "out"
    with pytest.raises(ValueError):
        workspace_module.safe_extract(source, destination)
    # The partial file must not survive.
    assert not any(path.is_file() for path in destination.rglob("*") if path.suffix != ".gz")


def test_zip_member_size_is_enforced_from_bytes(tmp_path, monkeypatch):
    import zipfile

    from ctf_hunter_mcp import workspace as workspace_module

    monkeypatch.setattr(workspace_module, "MAX_ARCHIVE_BYTES", 64 * 1024)
    source = tmp_path / "bomb.zip"
    with zipfile.ZipFile(source, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("big.bin", b"B" * (256 * 1024))
    with pytest.raises(ValueError):
        workspace_module.safe_extract(source, tmp_path / "out")
