"""Tests for the general solver runner."""

from __future__ import annotations

import shutil
import subprocess

import pytest

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.solver import (
    SolverError,
    SolverRunner,
    detect_solver_profile,
    resolve_solver_image,
    whisper_cache_mount,
)


def _settings(tmp_path):
    return Settings(
        workspace=tmp_path,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )


def test_empty_code_rejected(tmp_path):
    runner = SolverRunner(_settings(tmp_path))
    with pytest.raises(SolverError):
        runner.run({"workspace": str(tmp_path), "id": "ch_test"}, code="")


def test_bad_network_rejected(tmp_path):
    runner = SolverRunner(_settings(tmp_path))
    with pytest.raises(SolverError):
        runner.run(
            {"workspace": str(tmp_path), "id": "ch_test"},
            code="print('x')",
            network="internet",
        )


def test_unknown_profile_rejected_before_docker(tmp_path):
    runner = SolverRunner(_settings(tmp_path))
    with pytest.raises(SolverError, match="unknown solver profile"):
        runner.run(
            {"workspace": str(tmp_path), "id": "ch_test"},
            code="print('x')",
            profile="not-a-profile",
        )


def test_resolve_solver_image_profiles():
    base = "ctf-hunter-solver:latest"
    assert resolve_solver_image(base, "base") == base
    assert resolve_solver_image(base, "") == base
    assert resolve_solver_image(base, "audio") == "ctf-hunter-solver:audio"
    assert resolve_solver_image(base, "sage") == "ctf-hunter-solver:sage"
    assert (
        resolve_solver_image("localhost:5000/team/solver:latest", "blockchain")
        == "localhost:5000/team/solver:blockchain"
    )
    assert (
        resolve_solver_image("registry.example/ns/solver@sha256:abcd", "full")
        == "registry.example/ns/solver:full"
    )
    with pytest.raises(SolverError):
        resolve_solver_image(base, "bogus")


def test_detect_solver_profile_from_code():
    assert detect_solver_profile("import z3\nprint(1)\n") == "base"
    assert detect_solver_profile("from sage.all import *\n") == "sage"
    assert detect_solver_profile("from web3 import Web3\n") == "blockchain"
    assert detect_solver_profile("import faster_whisper\n") == "audio"
    assert detect_solver_profile("import cv2\n") == "forensics"
    assert detect_solver_profile("import subprocess\nsubprocess.run(['jadx', 'x'])\n") == "mobile"
    # Multiple optional signal families require the union image.
    assert detect_solver_profile("import cv2\nfrom sage.all import *\n") == "full"


def test_whisper_cache_mount_only_when_cache_exists(tmp_path):
    settings = _settings(tmp_path)
    assert whisper_cache_mount(settings) == []
    cache = settings.cache_dir / "whisper"
    cache.mkdir(parents=True)
    (cache / "base.en").mkdir()
    mount = whisper_cache_mount(settings)
    assert mount[:1] == ["-v"]
    assert mount[1].endswith(":/opt/whisper:ro")
    assert str(cache.resolve()) in mount[1]


def test_docker_solver_runs(tmp_path):
    if not shutil.which("docker"):
        pytest.skip("docker is not installed")
    image = "ctf-hunter-solver:latest"
    check = subprocess.run(
        ["docker", "image", "inspect", image], capture_output=True, check=False
    )
    if check.returncode != 0:
        pytest.skip(f"{image} is not built")

    attachments = tmp_path / "attachments"
    attachments.mkdir()
    (attachments / "data.txt").write_text("hello solver", encoding="utf-8")
    runner = SolverRunner(_settings(tmp_path))
    result = runner.run(
        {"workspace": str(tmp_path), "id": "ch_test"},
        code=(
            "from pathlib import Path\n"
            "print(Path('/challenge/attachments/data.txt').read_text())\n"
            "print('flag{unit_solver}')\n"
        ),
        timeout_seconds=60,
        network="none",
    )
    assert result["exit_code"] == 0
    assert result["timed_out"] is False
    assert "hello solver" in result["stdout"]
    assert "flag{unit_solver}" in result["stdout"]
