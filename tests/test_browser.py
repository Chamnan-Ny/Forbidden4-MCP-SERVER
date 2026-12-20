"""Tests for the headless browser runner."""

from __future__ import annotations

import shutil
import subprocess

import pytest

from ctf_hunter_mcp.browser import BrowserError, BrowserRunner
from ctf_hunter_mcp.config import Settings


def _settings(tmp_path):
    return Settings(
        workspace=tmp_path,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )


def test_empty_browser_script_rejected(tmp_path):
    runner = BrowserRunner(_settings(tmp_path))
    with pytest.raises(BrowserError):
        runner.run({"workspace": str(tmp_path), "id": "ch_test"}, code="")


def test_bad_browser_network_rejected(tmp_path):
    runner = BrowserRunner(_settings(tmp_path))
    with pytest.raises(BrowserError):
        runner.run(
            {"workspace": str(tmp_path), "id": "ch_test"},
            code="print('x')",
            network="internet",
        )


def test_browser_image_runs(tmp_path):
    if not shutil.which("docker"):
        pytest.skip("docker is not installed")
    image = "ctf-hunter-browser:latest"
    check = subprocess.run(
        ["docker", "image", "inspect", image], capture_output=True, check=False
    )
    if check.returncode != 0:
        pytest.skip(f"{image} is not built")

    runner = BrowserRunner(_settings(tmp_path))
    result = runner.run(
        {"workspace": str(tmp_path), "id": "ch_test"},
        code=(
            "from browser_kit import launch, page_for\n"
            "pw, browser = launch()\n"
            "page = page_for(browser)\n"
            "page.goto('data:text/html,<title>Browser OK</title>"
            "<h1 id=\"x\">hello</h1>')\n"
            "print(page.title())\n"
            "print(page.inner_text('#x'))\n"
            "page.screenshot(path='/work/test.png')\n"
            "browser.close()\n"
            "pw.stop()\n"
        ),
        timeout_seconds=90,
        network="none",
    )
    assert result["exit_code"] == 0
    assert result["timed_out"] is False
    assert "Browser OK" in result["stdout"]
    assert "hello" in result["stdout"]
    assert any(item["path"] == "test.png" for item in result["artifacts"])
