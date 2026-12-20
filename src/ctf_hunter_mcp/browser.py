"""Headless browser sandbox for web challenges.

The model supplies a Playwright Python script. It runs in a dedicated Docker
image with Chromium, the challenge workspace mounted at /challenge (read-only),
and a writable /work directory for screenshots, downloads, and extracted data.
"""

from __future__ import annotations

import json
import logging
import os
import re
import shutil
import subprocess
import time
import uuid
from pathlib import Path
from typing import Any

from .config import Settings

LOG = logging.getLogger(__name__)

_SAFE_NAME = re.compile(r"[^A-Za-z0-9._-]+")
_NETWORK_MODES = {"none", "bridge", "host"}


class BrowserError(ValueError):
    """Raised for invalid browser requests."""


def _safe_filename(value: str, default: str = "browser.py") -> str:
    name = os.path.basename((value or "").strip()) or default
    name = _SAFE_NAME.sub("_", name).strip("._-") or default
    if not name.endswith(".py"):
        name += ".py"
    return name[:80]


class BrowserRunner:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def _docker(self) -> str:
        docker = shutil.which("docker")
        if not docker:
            raise BrowserError("docker is not installed")
        return docker

    def _image_ready(self) -> bool:
        docker = self._docker()
        proc = subprocess.run(
            [docker, "image", "inspect", self.settings.browser_image],
            capture_output=True,
            timeout=20,
            check=False,
        )
        return proc.returncode == 0

    def run(
        self,
        challenge: dict,
        *,
        code: str,
        filename: str = "",
        timeout_seconds: int = 0,
        network: str = "none",
        env: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        code = code or ""
        if not code.strip():
            raise BrowserError("browser script is empty")
        if len(code) > self.settings.browser_max_code_chars:
            raise BrowserError(
                f"browser script is too large ({len(code)} chars; max "
                f"{self.settings.browser_max_code_chars})"
            )

        filename = _safe_filename(filename)
        network = (network or "host").strip().lower()
        if network not in _NETWORK_MODES:
            raise BrowserError("network must be one of: none, bridge, host")

        timeout = int(timeout_seconds or self.settings.browser_timeout_seconds)
        timeout = max(1, min(timeout, 1800))

        docker = self._docker()
        if not self._image_ready():
            raise BrowserError(
                f"browser image {self.settings.browser_image!r} is not built; "
                "run docker/browser/build.sh"
            )

        workspace = Path(challenge["workspace"]).resolve()
        run_id = f"web_{time.strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"
        run_dir = workspace / "browser" / run_id
        run_dir.mkdir(parents=True, exist_ok=True)
        os.chmod(run_dir, 0o777)
        code_path = run_dir / filename
        code_path.write_text(code, encoding="utf-8")
        os.chmod(code_path, 0o644)

        container_name = f"ctf-browser-{uuid.uuid4().hex[:12]}"
        command = [
            docker,
            "run",
            "--rm",
            "--init",
            "--name",
            container_name,
            "--network",
            network,
            "--shm-size",
            "1g",
            "--memory",
            f"{self.settings.browser_memory_mb}m",
            "--cpus",
            str(self.settings.browser_cpus),
            "--pids-limit",
            str(self.settings.browser_pids_limit),
            "--read-only",
            "--tmpfs",
            "/tmp:rw,exec,nosuid,size=512m",
            "--security-opt",
            "no-new-privileges",
            "--cap-drop",
            "ALL",
            "-e",
            "HOME=/tmp",
            "-e",
            "PYTHONUNBUFFERED=1",
            "-e",
            "PYTHONDONTWRITEBYTECODE=1",
            "-e",
            "PLAYWRIGHT_BROWSERS_PATH=/ms-playwright",
        ]
        for key, value in (env or {}).items():
            if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key or ""):
                command.extend(["-e", f"{key}={value}"])
        command.extend(
            [
                "-v",
                f"{workspace}:/challenge:ro",
                "-v",
                f"{run_dir}:/work:rw",
                "-w",
                "/work",
                self.settings.browser_image,
                "python3",
                f"/work/{filename}",
            ]
        )

        started = time.monotonic()
        timed_out = False
        try:
            proc = subprocess.Popen(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                start_new_session=True,
            )
            try:
                stdout_b, stderr_b = proc.communicate(timeout=timeout)
            except subprocess.TimeoutExpired:
                timed_out = True
                try:
                    os.killpg(os.getpgid(proc.pid), 9)
                except OSError:
                    proc.kill()
                try:
                    subprocess.run(
                        [docker, "kill", container_name],
                        capture_output=True,
                        timeout=10,
                        check=False,
                    )
                except (OSError, subprocess.SubprocessError):
                    pass
                stdout_b, stderr_b = proc.communicate(timeout=10)
            returncode = proc.returncode
        except OSError as exc:
            raise BrowserError(f"could not start Docker: {exc}") from exc

        duration_ms = int((time.monotonic() - started) * 1000)
        cap = self.settings.max_output_chars
        stdout = stdout_b[:cap].decode("utf-8", errors="replace")
        stderr = stderr_b[:cap].decode("utf-8", errors="replace")

        artifacts = []
        for path in sorted(run_dir.rglob("*")):
            if not path.is_file() or path.name in {filename, "stdout.txt", "stderr.txt", "run.json"}:
                continue
            try:
                artifacts.append(
                    {
                        "path": str(path.relative_to(run_dir)),
                        "size": path.stat().st_size,
                    }
                )
            except OSError:
                continue

        result = {
            "run_id": run_id,
            "image": self.settings.browser_image,
            "filename": filename,
            "network": network,
            "timeout_seconds": timeout,
            "timed_out": timed_out,
            "exit_code": returncode,
            "duration_ms": duration_ms,
            "stdout": stdout,
            "stderr": stderr,
            "run_dir": str(run_dir),
            "artifacts": artifacts[:100],
            "challenge_mount": f"{workspace}:/challenge:ro",
        }
        (run_dir / "stdout.txt").write_text(stdout, encoding="utf-8")
        (run_dir / "stderr.txt").write_text(stderr, encoding="utf-8")
        (run_dir / "run.json").write_text(
            json.dumps(
                {k: v for k, v in result.items() if k not in {"stdout", "stderr"}},
                indent=2,
            ),
            encoding="utf-8",
        )
        LOG.info(
            "browser %s finished exit=%s timed_out=%s duration=%sms artifacts=%d",
            run_id,
            returncode,
            timed_out,
            duration_ms,
            len(artifacts),
        )
        return result
