"""General solver sandbox: run AI-written code against challenge artifacts.

This is deliberately more capable than the old binary smoke test. The code may
be a custom parser, a pwntools exploit, a z3 model, a crypto script, or any
other program needed to close the solve loop. It runs only inside Docker.

The challenge workspace is mounted read-only at /challenge. A per-run directory
is mounted writable at /work. The container root filesystem is read-only; /tmp
is a writable tmpfs. Network mode is selected per call.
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

# Image profiles built from docker/solver/Dockerfile. "base" is the compact
# default (ctf-hunter-solver:latest); the others are optional tags with heavier
# toolchains. Profile images keep the same repository name and change the tag.
SOLVER_PROFILES = ("base", "blockchain", "mobile", "audio", "forensics", "sage", "full")
SOLVER_PROFILE_SIGNALS: dict[str, tuple[str, ...]] = {
    "sage": (
        r"\b(?:from|import)\s+sage\b",
        r"\bsage\s+[-./\w]",
        r"\bqemu-(?:system|user|arm|aarch64|mips|riscv|i386|ppc|sparc)\b",
        r"\bfrom\s+sage\.all\b",
    ),
    "blockchain": (
        r"\b(?:from|import)\s+(?:web3|eth_account|solcx)\b",
        r"\bsolcx\b",
        r"\b(?:forge|anvil)\s+(?:build|test|script|create|install|init|remappings)\b",
        r"\bcast\s+(?:call|send|abi-|wallet|block|tx|balance|storage|code|4byte)\b",
        r"\bweb3\.(?:Web3|HTTPProvider|IPCProvider)\b",
    ),
    "mobile": (
        r"\b(?:jadx|ilspycmd|dotnet|frida|apktool|baksmali|smali|javap)\b",
        r"\bmono\s+[\w./-]+\.exe\b",
        r"\b(?:from|import)\s+frida\b",
    ),
    "audio": (
        r"\bfaster[_-]whisper\b",
        r"\bWhisperModel\b",
        r"\bwhisper-transcribe\b",
    ),
    "forensics": (
        r"\b(?:from|import)\s+(?:cv2|scipy|matplotlib)\b",
        r"\b(?:cv2|scipy|matplotlib)\.(?:imread|imwrite|VideoCapture|ndimage|signal|pyplot)\b",
    ),
}


class SolverError(ValueError):
    """Raised for invalid solver requests."""


def _safe_filename(value: str, default: str) -> str:
    name = os.path.basename((value or "").strip()) or default
    name = _SAFE_NAME.sub("_", name).strip("._-") or default
    return name[:80]


def profile_image_repository(base_image: str) -> str:
    """Return the repository part of an image reference (drop tag/digest)."""
    image = (base_image or "").split("@", 1)[0]
    slash = image.rfind("/")
    colon = image.rfind(":")
    if colon > slash:
        return image[:colon]
    return image


def resolve_solver_image(base_image: str, profile: str = "base") -> str:
    """Map a solver profile name to its Docker image tag.

    ``base`` (and empty/``latest``/``default``) keeps the configured image
    unchanged; other profiles use the same repository with the profile as tag,
    e.g. ``ctf-hunter-solver:latest`` -> ``ctf-hunter-solver:audio``.
    """
    normalized = (profile or "base").strip().lower()
    if normalized in {"", "base", "latest", "default"}:
        return base_image
    if normalized not in SOLVER_PROFILES:
        raise SolverError(
            f"unknown solver profile {profile!r}; choose one of: "
            + ", ".join(SOLVER_PROFILES)
            + ", auto"
        )
    return f"{profile_image_repository(base_image)}:{normalized}"


def detect_solver_profile(code: str) -> str:
    """Conservatively pick an optional profile from imports/commands in code.

    Returns ``base`` when no heavy-profile signal is present, the single
    matching profile when exactly one matches, or ``full`` when multiple
    optional toolchains are referenced.
    """
    text = code or ""
    matched: list[str] = []
    for profile, patterns in SOLVER_PROFILE_SIGNALS.items():
        if any(re.search(pattern, text, re.I | re.M) for pattern in patterns):
            matched.append(profile)
    if not matched:
        return "base"
    if len(matched) == 1:
        return matched[0]
    return "full"


def whisper_cache_mount(settings: Settings) -> list[str]:
    """Mount the host Whisper model cache read-only at /opt/whisper if present."""
    cache = Path(getattr(settings, "cache_dir", "")) / "whisper"
    try:
        exists = cache.is_dir()
    except OSError:
        exists = False
    if not exists:
        return []
    return ["-v", f"{cache.resolve()}:/opt/whisper:ro"]


class SolverRunner:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def _docker(self) -> str:
        docker = shutil.which("docker")
        if not docker:
            raise SolverError("docker is not installed")
        return docker

    def _image_ready(self, image: str = "") -> bool:
        image = image or self.settings.solver_image
        docker = self._docker()
        proc = subprocess.run(
            [docker, "image", "inspect", image],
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
        language: str = "python",
        filename: str = "",
        timeout_seconds: int = 0,
        network: str = "none",
        profile: str = "auto",
        extra_mounts: list[tuple[str, str, bool]] | None = None,
        environment: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        code = code or ""
        if not code.strip():
            raise SolverError("solver code is empty")
        if len(code) > self.settings.solver_max_code_chars:
            raise SolverError(
                f"solver code is too large ({len(code)} chars; max "
                f"{self.settings.solver_max_code_chars})"
            )

        language = (language or "python").strip().lower()
        if language in {"py", "python3"}:
            language = "python"
        if language not in {"python", "bash", "sh"}:
            raise SolverError("language must be python or bash")
        if language == "sh":
            language = "bash"
        default_name = "solver.py" if language == "python" else "solver.sh"
        filename = _safe_filename(filename, default_name)
        if language == "python" and not filename.endswith(".py"):
            filename += ".py"
        if language == "bash" and not filename.endswith((".sh", ".bash")):
            filename += ".sh"

        network = (network or "none").strip().lower()
        if network not in _NETWORK_MODES:
            raise SolverError("network must be one of: none, bridge, host")
        if self.settings.solver_allow_network and network == "none":
            network = "bridge"

        timeout = int(timeout_seconds or self.settings.solver_timeout_seconds)
        timeout = max(1, min(timeout, 3600))

        requested_profile = (profile or "auto").strip().lower()
        if requested_profile in {"", "auto"}:
            resolved_profile = detect_solver_profile(code)
        else:
            resolved_profile = requested_profile
        image = resolve_solver_image(self.settings.solver_image, resolved_profile)

        docker = self._docker()
        if not self._image_ready(image):
            build_hint = (
                "docker/solver/build.sh"
                if resolved_profile == "base"
                else f"docker/solver/build.sh {resolved_profile}"
            )
            raise SolverError(
                f"solver image {image!r} (profile {resolved_profile!r}) is not built; "
                f"run {build_hint}"
            )

        workspace = Path(challenge["workspace"]).resolve()
        run_id = f"sol_{time.strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"
        run_dir = workspace / "solver" / run_id
        run_dir.mkdir(parents=True, exist_ok=True)
        os.chmod(run_dir, 0o777)
        code_path = run_dir / filename
        code_path.write_text(code, encoding="utf-8")
        os.chmod(code_path, 0o644)

        container_name = f"ctf-solver-{uuid.uuid4().hex[:12]}"
        command = [
            docker,
            "run",
            "--rm",
            "--name",
            container_name,
            "--network",
            network,
            "--memory",
            f"{self.settings.solver_memory_mb}m",
            "--cpus",
            str(self.settings.solver_cpus),
            "--pids-limit",
            str(self.settings.solver_pids_limit),
            "--read-only",
            "--tmpfs",
            "/tmp:rw,exec,nosuid,size=256m",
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
            "-v",
            f"{workspace}:/challenge:ro",
            "-v",
            f"{run_dir}:/work:rw",
        ]
        wordlists = Path("/usr/share/wordlists")
        if wordlists.is_dir():
            command.extend(["-v", f"{wordlists}:/wordlists:ro"])
        command.extend(whisper_cache_mount(self.settings))
        for host_path, container_path, read_only in extra_mounts or []:
            source = str(Path(host_path).expanduser().resolve())
            mode = "ro" if read_only else "rw"
            command.extend(["-v", f"{source}:{container_path}:{mode}"])
        for key, value in (environment or {}).items():
            command.extend(["-e", f"{key}={value}"])
        command.extend(["-w", "/work", image])
        use_sage_python = (
            language == "python"
            and resolved_profile == "sage"
            and bool(re.search(r"\b(?:from|import)\s+sage\b|\bfrom\s+sage\.all\b", code))
        )
        if language == "python":
            if use_sage_python:
                command.extend(["sage", "-python", f"/work/{filename}"])
            else:
                command.extend(["python3", f"/work/{filename}"])
        else:
            command.extend(["bash", f"/work/{filename}"])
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
            raise SolverError(f"could not start Docker: {exc}") from exc
        duration_ms = int((time.monotonic() - started) * 1000)

        cap = self.settings.max_output_chars
        stdout = stdout_b[:cap].decode("utf-8", errors="replace")
        stderr = stderr_b[:cap].decode("utf-8", errors="replace")

        result = {
            "run_id": run_id,
            "image": image,
            "profile": resolved_profile,
            "language": language,
            "filename": filename,
            "network": network,
            "timeout_seconds": timeout,
            "timed_out": timed_out,
            "exit_code": returncode,
            "duration_ms": duration_ms,
            "stdout": stdout,
            "stderr": stderr,
            "run_dir": str(run_dir),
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
            "solver %s finished exit=%s timed_out=%s duration=%sms",
            run_id,
            returncode,
            timed_out,
            duration_ms,
        )
        return result
