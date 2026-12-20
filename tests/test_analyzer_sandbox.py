"""Sandboxed analyzer execution, path isolation, and fallback policy."""

from __future__ import annotations

import hashlib
import os
import shutil
import uuid
from pathlib import Path

import pytest

from ctf_hunter_mcp import analyzer_sandbox
from ctf_hunter_mcp.analyzer_sandbox import (
    AnalyzerSandboxError,
    analyzer_stats,
    network_for,
    reset_analyzer_stats,
    run_analyzer_command,
    sandbox_available,
)
from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.techniques.base import TechniqueContext


def _settings(tmp_path: Path, *, policy: str) -> Settings:
    workspace = tmp_path / "workspace"
    workspace.mkdir(parents=True, exist_ok=True)
    return Settings(
        workspace=workspace,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        skill_sandbox=False,
        skill_host_fallback=True,
        analyzer_sandbox=policy,
    )


def _docker_ready(settings: Settings) -> bool:
    status = sandbox_available(settings)
    return bool(status["docker"] and status["image_ready"])


def test_analyzer_auto_sandbox_reads_workspace_read_only(tmp_path):
    settings = _settings(tmp_path, policy="auto")
    if not _docker_ready(settings):
        pytest.skip("docker solver image is not available")
    workspace = settings.workspace
    target = workspace / "sample.txt"
    target.write_text("HELLO_SANDBOX_MARKER_42\n", encoding="utf-8")
    reset_analyzer_stats()
    result = run_analyzer_command(
        ["strings", "-a", str(target)],
        workspace=workspace,
        settings=settings,
        timeout=30,
    )
    assert result["returncode"] == 0, result
    assert result["mode"] == "sandbox"
    assert result["sandboxed"] is True
    assert "HELLO_SANDBOX_MARKER_42" in result["stdout"]
    stats = analyzer_stats()
    assert stats["sandboxed"] >= 1
    assert stats["by_binary"].get("strings", 0) >= 1


def test_analyzer_writable_output_directory_roundtrip(tmp_path):
    settings = _settings(tmp_path, policy="auto")
    if not _docker_ready(settings):
        pytest.skip("docker solver image is not available")
    outdir = tmp_path / "out"
    outdir.mkdir()
    result = run_analyzer_command(
        ["sh", "-c", 'printf "WRITTEN_BY_SANDBOX" > "$1/out.txt"', "sh", str(outdir)],
        writable_paths=[outdir],
        workspace=settings.workspace,
        settings=settings,
        timeout=30,
    )
    assert result["returncode"] == 0, result
    assert result["mode"] == "sandbox"
    assert (outdir / "out.txt").read_text(encoding="utf-8") == "WRITTEN_BY_SANDBOX"


def test_analyzer_auto_runs_ocr_tool_in_sandbox(tmp_path):
    settings = _settings(tmp_path, policy="auto")
    if not _docker_ready(settings):
        pytest.skip("docker solver image is not available")
    reset_analyzer_stats()
    result = run_analyzer_command(
        ["tesseract", "--version"], workspace=settings.workspace, settings=settings, timeout=30
    )
    assert result["returncode"] == 0, result
    assert result["mode"] == "sandbox"
    assert result["sandboxed"] is True
    assert analyzer_stats()["by_binary"].get("tesseract", 0) >= 1


def test_analyzer_auto_falls_back_to_host_when_binary_missing_in_image(tmp_path, monkeypatch):
    settings = _settings(tmp_path, policy="auto")
    if not _docker_ready(settings):
        pytest.skip("docker solver image is not available")
    bindir = tmp_path / "bin"
    bindir.mkdir()
    tool = bindir / "hostonly_analyzer_xyz"
    tool.write_text("#!/bin/sh\necho HOST_ONLY_OK\n", encoding="utf-8")
    tool.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bindir}:{os.environ.get('PATH', '')}")
    reset_analyzer_stats()
    first = run_analyzer_command(
        ["hostonly_analyzer_xyz"], workspace=settings.workspace, settings=settings, timeout=30
    )
    assert first["returncode"] == 0, first
    assert first["mode"] == "host_fallback"
    assert first["sandboxed"] is False
    assert "HOST_ONLY_OK" in first["stdout"]
    second = run_analyzer_command(
        ["hostonly_analyzer_xyz"], workspace=settings.workspace, settings=settings, timeout=30
    )
    assert second["returncode"] == 0
    assert second["mode"] == "host_fallback"
    stats = analyzer_stats()
    assert stats["fallbacks"].get("hostonly_analyzer_xyz", 0) >= 2


def test_analyzer_strict_never_falls_back(tmp_path):
    settings = _settings(tmp_path, policy="strict")
    if not _docker_ready(settings):
        pytest.skip("docker solver image is not available")
    missing = run_analyzer_command(
        ["definitely_missing_analyzer_binary_xyz"],
        workspace=settings.workspace,
        settings=settings,
        timeout=15,
    )
    assert missing["mode"] == "sandbox"
    assert missing["returncode"] == 127

    original_which = analyzer_sandbox.shutil.which
    analyzer_sandbox.shutil.which = lambda name: None if name == "docker" else original_which(name)
    try:
        with pytest.raises(AnalyzerSandboxError):
            run_analyzer_command(
                ["strings", "--version"],
                workspace=settings.workspace,
                settings=settings,
                timeout=15,
            )
    finally:
        analyzer_sandbox.shutil.which = original_which


def test_analyzer_policy_off_uses_host_and_missing_docker_auto_falls_back(tmp_path, monkeypatch):
    settings_off = _settings(tmp_path / "off", policy="off")
    target = settings_off.workspace / "x.txt"
    target.write_text("HOST_MODE_TOKEN\n", encoding="utf-8")
    result = run_analyzer_command(
        ["strings", "-a", str(target)], workspace=settings_off.workspace, settings=settings_off
    )
    assert result["mode"] == "host"
    assert result["sandboxed"] is False
    assert "HOST_MODE_TOKEN" in result["stdout"]

    settings_auto = _settings(tmp_path / "auto", policy="auto")
    original_which = analyzer_sandbox.shutil.which
    monkeypatch.setattr(
        analyzer_sandbox.shutil,
        "which",
        lambda name: None if name == "docker" else original_which(name),
    )
    fallback = run_analyzer_command(
        ["strings", "-a", str(target)], workspace=settings_auto.workspace, settings=settings_auto
    )
    assert fallback["mode"] == "host_fallback"
    assert "HOST_MODE_TOKEN" in fallback["stdout"]
    assert network_for("tshark", allow_network=False) == "none"
    assert network_for("whois", allow_network=True) == "bridge"
    assert network_for("tshark", allow_network=True) == "none"


def test_analyzer_tmp_file_path_is_rewritten_once(tmp_path):
    from ctf_hunter_mcp.analyzer_sandbox import _prepare_sandbox

    target = Path("/tmp") / f"ctf-sandbox-path-{uuid.uuid4().hex[:10]}.txt"
    target.write_text("SANDBOX_TMP_MARKER\n", encoding="utf-8")
    try:
        rewritten, _mounts, _workdir = _prepare_sandbox(
            ["strings", "-a", str(target)],
            workspace=None,
            cwd=None,
            writable_paths=[],
        )
        mapped = rewritten[2]
        assert mapped.startswith("/tmp/ctfin/")
        assert mapped.endswith(target.name)
        assert mapped.count("/tmp/ctfin/") == 1
        assert "/tmp/ctfin/0/tmp/ctfin" not in mapped
        settings = _settings(tmp_path, policy="auto")
        if _docker_ready(settings):
            result = run_analyzer_command(
                ["strings", "-a", str(target)],
                settings=settings,
                timeout=30,
            )
            assert result["returncode"] == 0, result
            assert result["mode"] == "sandbox"
            assert "SANDBOX_TMP_MARKER" in result["stdout"]
    finally:
        target.unlink(missing_ok=True)


def test_technique_context_run_command_reports_sandbox_execution(tmp_path):
    settings = _settings(tmp_path, policy="auto")
    if not _docker_ready(settings):
        pytest.skip("docker solver image is not available")
    workspace = settings.workspace
    (workspace / "attachments").mkdir(parents=True)
    target = workspace / "attachments" / "token.txt"
    target.write_text("CTX_SANDBOX_FLAG\n", encoding="utf-8")
    db = Database(settings.db_path)
    challenge = db.create_challenge(
        name="sandbox context",
        description="test",
        category="misc",
        flag_regex=r"flag\{[^}]+\}",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=workspace,
        challenge_id="ch-sandbox-ctx",
    )
    attachments = [{
        "name": "token.txt",
        "stored_path": "attachments/token.txt",
        "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
        "size": target.stat().st_size,
        "kind": "text",
    }]
    context = TechniqueContext(
        settings=settings,
        db=db,
        challenge=challenge,
        attachments=attachments,
        classification={"primary": "misc", "secondary": []},
        run_id="run-sandbox-ctx",
        budget={"allow_network": False, "allow_execution": False},
    )
    result = context.run_command(["strings", "-a", str(target)], timeout=30)
    assert result["ok"] is True, result
    assert result["sandboxed"] is True
    assert result["execution_mode"] == "sandbox"
    assert "CTX_SANDBOX_FLAG" in result["stdout"]
