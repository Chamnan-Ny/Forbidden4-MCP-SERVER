"""Sandboxed execution for trusted analyzer binaries.

Challenge artifacts are untrusted.  Analyzer binaries (``tshark``, ``binwalk``,
SleuthKit, ``readelf``, ``zsteg``, ``volatility3``, document/PDF tools, ...)
should not parse hostile bytes directly on the MCP host when a disposable
container is available.  This module runs those commands inside the configured
solver image with:

* ``--network none`` by default (per-call opt-in),
* a read-only root filesystem and dropped capabilities,
* challenge/workspace paths mounted read-only,
* explicitly requested output directories mounted read-write,
* resource limits and a hard timeout.

Policy is controlled by ``CTF_HUNTER_ANALYZER_SANDBOX``:

* ``auto`` (default) - try the sandbox, fall back to the host only when Docker
  is unavailable or the binary is not present in the solver image.
* ``strict`` - never execute on the host; fail loudly instead.
* ``off`` - legacy host-only execution.
"""

from __future__ import annotations

import logging
import os
import re
import shutil
import subprocess
import threading
import time
import uuid
from pathlib import Path
from typing import Any, Sequence

from .config import Settings, get_settings

LOG = logging.getLogger(__name__)

NETWORK_MODES = {"none", "bridge", "host"}
NETWORK_TOOLS = {
    "whois", "dig", "nslookup", "host", "curl", "wget", "nmap", "openssl",
    "git", "pip", "pip3", "npm",
}
_SAFE_ARG = re.compile(r"^[A-Za-z0-9_.-]+$")
_ENV_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
_MAX_OUTPUT_BYTES = 32 * 1024 * 1024


class AnalyzerSandboxError(RuntimeError):
    """Raised when strict analyzer isolation cannot be honoured."""


_STATS_LOCK = threading.Lock()
_STATS: dict[str, Any] = {
    "calls": 0,
    "sandboxed": 0,
    "host": 0,
    "host_fallbacks": 0,
    "strict_failures": 0,
    "by_binary": {},
    "fallbacks": {},
}

_IMAGE_CACHE: dict[str, tuple[float, bool]] = {}
_IMAGE_LOCK = threading.Lock()
_MISSING_BINARIES: dict[tuple[str, str], float] = {}


def _stats_bump(key: str, binary: str = "", *, fallback: bool = False) -> None:
    with _STATS_LOCK:
        _STATS[key] = int(_STATS.get(key, 0)) + 1
        if binary:
            bucket = "fallbacks" if fallback else "by_binary"
            values = _STATS.setdefault(bucket, {})
            values[binary] = int(values.get(binary, 0)) + 1


def analyzer_stats() -> dict[str, Any]:
    """Return a snapshot of analyzer execution mode counters."""
    with _STATS_LOCK:
        return {
            "calls": _STATS["calls"],
            "sandboxed": _STATS["sandboxed"],
            "host": _STATS["host"],
            "host_fallbacks": _STATS["host_fallbacks"],
            "strict_failures": _STATS["strict_failures"],
            "by_binary": dict(sorted(_STATS["by_binary"].items())),
            "fallbacks": dict(sorted(_STATS["fallbacks"].items())),
        }


def reset_analyzer_stats() -> None:
    with _STATS_LOCK:
        for key, value in list(_STATS.items()):
            if isinstance(value, dict):
                value.clear()
            else:
                _STATS[key] = 0


def _image_ready(docker: str, image: str) -> bool:
    now = time.monotonic()
    with _IMAGE_LOCK:
        cached = _IMAGE_CACHE.get(image)
        if cached is not None and now - cached[0] < 60.0:
            return cached[1]
    try:
        proc = subprocess.run(
            [docker, "image", "inspect", image],
            capture_output=True,
            timeout=12,
            check=False,
        )
        ready = proc.returncode == 0
    except (OSError, subprocess.SubprocessError):
        ready = False
    with _IMAGE_LOCK:
        _IMAGE_CACHE[image] = (now, ready)
    return ready


def sandbox_available(settings: Settings | None = None) -> dict[str, Any]:
    settings = settings or get_settings()
    docker = shutil.which("docker")
    return {
        "policy": settings.analyzer_sandbox,
        "docker": docker or "",
        "image": settings.solver_image,
        "image_ready": bool(docker and _image_ready(docker, settings.solver_image)),
    }


def _normalize_path(value: str) -> str:
    return os.path.normpath(value)


def _under(path: str, root: str) -> bool:
    if not path or not root:
        return False
    if path == root:
        return True
    prefix = root.rstrip("/") + "/"
    return path.startswith(prefix)


def _extract_paths(arg: str) -> list[str]:
    """Return absolute path-looking substrings in ``arg``."""
    found: list[str] = []
    if arg.startswith("/"):
        candidate = arg.rstrip("\"'")
        if candidate and candidate not in found:
            found.append(candidate)
    for match in re.finditer(r"(?:^|[=,:])(/[^\s,:=]+)", arg):
        candidate = match.group(1).rstrip("\"'")
        if candidate and candidate not in found:
            found.append(candidate)
    return found


def _rewrite_arg(arg: str, mappings: list[tuple[str, str, bool]]) -> str:
    """Rewrite host paths in ``arg`` using ``(host, container, is_prefix)``.

    All mappings are applied in a single pass (longest host first). A
    sequential replace would re-match an earlier substitution when its
    container path itself starts with another mapped host (for example
    ``/tmp/file`` rewritten to ``/tmp/ctfin/0/file`` and then matched again by
    the ``/tmp`` mapping).
    """
    if not arg or not mappings:
        return arg
    ordered = sorted(mappings, key=lambda item: (-len(item[0]), not item[2]))
    alternatives: list[str] = []
    containers: dict[str, str] = {}
    for index, (host, container, is_prefix) in enumerate(ordered):
        if not host or (is_prefix and host == "/"):
            continue
        suffix = r"(?=$|[/\s,:=])" if is_prefix else r"(?=$|[\s,:=])"
        group = f"ctfmap{index}"
        alternatives.append(f"(?P<{group}>{re.escape(host)}{suffix})")
        containers[group] = container
    if not alternatives:
        return arg
    pattern = re.compile("|".join(alternatives))

    def _replace(match: re.Match[str]) -> str:
        for name, value in match.groupdict().items():
            if value is not None:
                return containers[name]
        return match.group(0)

    return pattern.sub(_replace, arg)


def _prepare_sandbox(
    argv: list[str],
    *,
    workspace: Path | None,
    cwd: Path | None,
    writable_paths: Sequence[Path],
) -> tuple[list[str], list[str], str]:
    """Build rewritten argv, docker ``-v`` specs, and container workdir."""
    mounts: list[str] = []
    mappings: list[tuple[str, str, bool]] = []
    used_targets: set[str] = set()
    mapped_roots: list[tuple[str, str]] = []
    counter = {"in": 0, "out": 0}

    def add_mount(host: Path, container: str, *, writable: bool) -> None:
        if container in used_targets:
            return
        used_targets.add(container)
        mode = "rw" if writable else "ro"
        mounts.append(f"{host}:{container}:{mode}")

    writable_roots: list[Path] = []
    for raw in writable_paths:
        path = Path(raw).expanduser()
        if not path.is_absolute():
            path = (workspace or Path.cwd()) / path
        path = Path(_normalize_path(str(path)))
        try:
            path.mkdir(parents=True, exist_ok=True)
        except OSError:
            pass
        if path.is_file():
            path = path.parent
        if path not in writable_roots:
            writable_roots.append(path)

    workspace_norm: str | None = None
    if workspace is not None:
        try:
            ws = Path(workspace).expanduser().resolve()
        except OSError:
            ws = Path(workspace).expanduser().absolute()
        if ws.is_dir():
            workspace_norm = str(ws)
            add_mount(ws, "/tmp/ctfws", writable=False)
            mappings.append((workspace_norm, "/tmp/ctfws", True))
            mapped_roots.append((workspace_norm, "/tmp/ctfws"))

    for index, root in enumerate(writable_roots):
        target = f"/tmp/ctfout/{index}"
        add_mount(root, target, writable=True)
        root_s = str(root)
        mappings.append((root_s, target, True))
        mapped_roots.append((root_s, target))

    # Auto-mount host paths referenced by arguments (read-only).
    auto_files: dict[str, str] = {}
    auto_dirs: dict[str, str] = {}
    for arg in argv[1:]:
        for raw in _extract_paths(arg):
            norm = _normalize_path(raw)
            if any(_under(norm, root) for root, _target in mapped_roots):
                continue
            candidate = Path(norm)
            if not candidate.exists():
                continue
            try:
                resolved = candidate.resolve()
            except OSError:
                resolved = candidate
            if resolved.is_dir():
                key = str(resolved)
                if key not in auto_dirs:
                    target = f"/tmp/ctfin/{counter['in']}"
                    counter["in"] += 1
                    add_mount(resolved, target, writable=False)
                    auto_dirs[key] = target
                    mappings.append((key, target, True))
                    if key != norm:
                        mappings.append((norm, target, True))
            elif resolved.is_file():
                parent = resolved.parent
                key = str(parent)
                if key not in auto_dirs:
                    target = f"/tmp/ctfin/{counter['in']}"
                    counter["in"] += 1
                    add_mount(parent, target, writable=False)
                    auto_dirs[key] = target
                    mappings.append((key, target, True))
                mapped_file = f"{auto_dirs[key]}/{resolved.name}"
                auto_files[str(resolved)] = mapped_file
                if norm != str(resolved):
                    auto_files[norm] = mapped_file
                mappings.append((str(resolved), mapped_file, False))
                if norm not in (str(resolved),):
                    mappings.append((norm, mapped_file, False))

    # Mount paths in specially structured arguments such as
    # ``--export-objects http,/path/to/out`` as writable.
    for index, arg in enumerate(argv):
        if arg == "--export-objects" and index + 1 < len(argv) and "," in argv[index + 1]:
            target = argv[index + 1].split(",", 1)[1]
            if target.startswith("/"):
                path = Path(_normalize_path(target))
                try:
                    path.mkdir(parents=True, exist_ok=True)
                except OSError:
                    pass
                if path.is_dir() and not any(
                    _under(str(path), root) for root, _target in mapped_roots
                ):
                    name = f"/tmp/ctfout/{len(writable_roots)}"
                    add_mount(path, name, writable=True)
                    mappings.append((str(path), name, True))
                    mapped_roots.append((str(path), name))

    # Longest prefixes first so nested mappings win.
    mappings.sort(key=lambda item: (-len(item[0]), not item[2]))
    rewritten = [argv[0], *[_rewrite_arg(arg, mappings) for arg in argv[1:]]]

    container_workdir = "/tmp"
    if cwd is not None:
        cwd_s = _normalize_path(str(Path(cwd).expanduser().resolve()))
        work = _rewrite_arg(cwd_s, mappings)
        if work.startswith("/tmp/ctf"):
            container_workdir = work
        else:
            try:
                if cwd.is_dir():
                    add_mount(Path(cwd_s), "/tmp/ctfwork", writable=False)
                    container_workdir = "/tmp/ctfwork"
            except OSError:
                pass
    elif workspace_norm is not None and any(
        mapping[1] == "/tmp/ctfws" for mapping in mappings
    ):
        # The workspace is read-only; keep /tmp writable as the default cwd.
        container_workdir = "/tmp"

    return rewritten, mounts, container_workdir


def _decode(value: bytes | str | None, *, text: bool) -> str | bytes:
    if value is None:
        return "" if text else b""
    if isinstance(value, str):
        result: str | bytes = value if text else value.encode("utf-8", errors="replace")
    else:
        raw = value[-_MAX_OUTPUT_BYTES:]
        result = raw.decode("utf-8", errors="replace") if text else raw
    return result


def _host_env(env: dict[str, str] | None = None) -> dict[str, str]:
    clean = {
        "PATH": "/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
        "HOME": "/tmp",
        "LANG": "C.UTF-8",
        "LC_ALL": "C.UTF-8",
        "TMPDIR": "/tmp",
    }
    clean.update(env or {})
    return clean


def _run_host(
    argv: list[str],
    *,
    timeout: float,
    text: bool,
    cwd: Path | None,
    input_data: bytes | None,
    env: dict[str, str] | None,
) -> dict[str, Any]:
    executable = argv[0]
    if not os.path.isabs(executable) or not os.path.exists(executable):
        resolved = shutil.which(executable)
        if not resolved:
            return {
                "returncode": 127,
                "stdout": "" if text else b"",
                "stderr": f"{executable} not installed",
                "timed_out": False,
                "elapsed": 0.0,
                "mode": "missing",
                "sandboxed": False,
            }
        executable = resolved
    started = time.monotonic()
    command = [executable, *argv[1:]]
    try:
        proc = subprocess.run(
            command,
            cwd=str(cwd) if cwd else None,
            input=input_data,
            capture_output=True,
            timeout=max(1.0, float(timeout)),
            env=_host_env(env),
            check=False,
        )
        return {
            "returncode": proc.returncode,
            "stdout": _decode(proc.stdout, text=text),
            "stderr": _decode(proc.stderr, text=text),
            "timed_out": False,
            "elapsed": round(time.monotonic() - started, 3),
            "mode": "host",
            "sandboxed": False,
        }
    except subprocess.TimeoutExpired as exc:
        return {
            "returncode": -9,
            "stdout": _decode(exc.stdout, text=text),
            "stderr": "timeout",
            "timed_out": True,
            "elapsed": round(time.monotonic() - started, 3),
            "mode": "host",
            "sandboxed": False,
        }
    except OSError as exc:
        return {
            "returncode": -1,
            "stdout": "" if text else b"",
            "stderr": str(exc),
            "timed_out": False,
            "elapsed": round(time.monotonic() - started, 3),
            "mode": "host",
            "sandboxed": False,
        }


def _run_sandbox(
    docker: str,
    settings: Settings,
    argv: list[str],
    *,
    timeout: float,
    text: bool,
    cwd: Path | None,
    workspace: Path | None,
    writable_paths: Sequence[Path],
    network: str,
    input_data: bytes | None,
    env: dict[str, str] | None,
) -> dict[str, Any]:
    container_argv, mounts, workdir = _prepare_sandbox(
        argv,
        workspace=workspace,
        cwd=cwd,
        writable_paths=writable_paths,
    )
    executable = Path(container_argv[0]).name if os.path.isabs(container_argv[0]) else container_argv[0]
    container_argv[0] = executable
    container_name = f"ctf-analyzer-{uuid.uuid4().hex[:12]}"
    command = [
        docker, "run", "--rm",
        "--name", container_name,
        "--network", network if network in NETWORK_MODES else "none",
        "--memory", "768m",
        "--cpus", "1.0",
        "--pids-limit", "256",
        "--read-only",
        "--tmpfs", "/tmp:rw,exec,nosuid,size=256m",
        "--security-opt", "no-new-privileges",
        "--cap-drop", "ALL",
        "-e", "HOME=/tmp",
        "-e", "LANG=C.UTF-8",
        "-e", "LC_ALL=C.UTF-8",
    ]
    if input_data is not None:
        command.append("-i")
    for mount in mounts:
        command.extend(["-v", mount])
    for key, value in (env or {}).items():
        if _ENV_NAME.match(str(key)):
            command.extend(["-e", f"{key}={value}"])
    command.extend(["-w", workdir, settings.solver_image])
    command.extend(container_argv)
    started = time.monotonic()
    try:
        proc = subprocess.run(
            command,
            input=input_data,
            capture_output=True,
            timeout=max(1.0, float(timeout)),
            check=False,
        )
        stdout = _decode(proc.stdout, text=text)
        stderr = _decode(proc.stderr, text=text)
        return {
            "returncode": proc.returncode,
            "stdout": stdout,
            "stderr": stderr,
            "timed_out": False,
            "elapsed": round(time.monotonic() - started, 3),
            "mode": "sandbox",
            "sandboxed": True,
        }
    except subprocess.TimeoutExpired as exc:
        try:
            subprocess.run(
                [docker, "rm", "-f", container_name],
                capture_output=True,
                timeout=10,
                check=False,
            )
        except (OSError, subprocess.SubprocessError):
            pass
        return {
            "returncode": -9,
            "stdout": _decode(exc.stdout, text=text),
            "stderr": "timeout",
            "timed_out": True,
            "elapsed": round(time.monotonic() - started, 3),
            "mode": "sandbox",
            "sandboxed": True,
        }
    except OSError as exc:
        return {
            "returncode": -1,
            "stdout": "" if text else b"",
            "stderr": str(exc),
            "timed_out": False,
            "elapsed": round(time.monotonic() - started, 3),
            "mode": "sandbox_error",
            "sandboxed": False,
        }


def _infrastructure_failure(result: dict[str, Any]) -> bool:
    stderr = result.get("stderr") or ""
    if isinstance(stderr, bytes):
        stderr = stderr.decode("utf-8", errors="replace")
    lowered = stderr.lower()
    if result.get("mode") == "sandbox_error":
        return True
    if result.get("returncode") not in {125, 126}:
        return False
    return any(
        needle in lowered
        for needle in (
            "unable to find image",
            "cannot connect to the docker daemon",
            "docker daemon",
            "permission denied",
            "docker",
        )
    )


def _binary_missing(result: dict[str, Any]) -> bool:
    if result.get("returncode") != 127:
        return False
    stderr = result.get("stderr") or ""
    if isinstance(stderr, bytes):
        stderr = stderr.decode("utf-8", errors="replace")
    return "not found" in stderr.lower() or "no such file" in stderr.lower()


def run_analyzer_command(
    argv: Sequence[str],
    *,
    timeout: float = 120.0,
    text: bool = True,
    cwd: Path | None = None,
    workspace: Path | None = None,
    writable_paths: Sequence[Path] | None = None,
    network: str = "none",
    input_data: bytes | str | None = None,
    env: dict[str, str] | None = None,
    settings: Settings | None = None,
) -> dict[str, Any]:
    """Run an analyzer command, preferring an isolated Docker worker.

    The returned mapping is stable across sandbox/host execution::

        {returncode, stdout, stderr, timed_out, elapsed, mode, sandboxed}

    ``mode`` is one of ``sandbox``, ``host``, ``host_fallback``, ``missing``.
    """
    if not argv:
        raise ValueError("empty analyzer argv")
    argv_list = [str(item) for item in argv]
    binary = Path(argv_list[0]).name
    settings = settings or get_settings()
    policy = str(getattr(settings, "analyzer_sandbox", "auto") or "auto").lower()
    if policy not in {"auto", "strict", "off"}:
        policy = "auto"
    writable = list(writable_paths or [])
    passthrough_env = dict(env or {})
    if isinstance(input_data, str):
        input_bytes: bytes | None = input_data.encode("utf-8")
    else:
        input_bytes = input_data

    with _STATS_LOCK:
        _STATS["calls"] = int(_STATS.get("calls", 0)) + 1

    if policy != "off":
        docker = shutil.which("docker")
        ready = bool(docker and _image_ready(docker, settings.solver_image))
        missing_key = (settings.solver_image, binary)
        known_missing = missing_key in _MISSING_BINARIES
        if ready and docker and not (policy == "auto" and known_missing):
            result = _run_sandbox(
                docker,
                settings,
                argv_list,
                timeout=timeout,
                text=text,
                cwd=cwd,
                workspace=workspace,
                writable_paths=writable,
                network=network,
                input_data=input_bytes,
                env=passthrough_env,
            )
            if policy == "strict":
                if _infrastructure_failure(result):
                    _stats_bump("strict_failures", binary)
                    raise AnalyzerSandboxError(
                        str(result.get("stderr") or "analyzer sandbox failed")[:1000]
                    )
                if result.get("returncode") not in (125, 126, 127):
                    _stats_bump("sandboxed", binary)
                    return result
                # In strict mode a missing binary is reported as a command
                # failure (127), never downgraded to the host.
                _stats_bump("sandboxed", binary)
                return result
            if _binary_missing(result) or _infrastructure_failure(result):
                if _binary_missing(result):
                    _MISSING_BINARIES[missing_key] = time.monotonic()
                LOG.warning(
                    "analyzer %s unavailable in sandbox image (%s); falling back to host",
                    binary,
                    str(result.get("stderr") or "")[:160].strip(),
                )
                _stats_bump("host_fallbacks", binary, fallback=True)
            else:
                _stats_bump("sandboxed", binary)
                return result
        elif policy == "strict":
            _stats_bump("strict_failures", binary)
            reason = "docker is not installed" if not docker else (
                f"solver image {settings.solver_image!r} is not available"
            )
            raise AnalyzerSandboxError(reason)
        else:
            _stats_bump("host_fallbacks", binary, fallback=True)

    result = _run_host(
        argv_list,
        timeout=timeout,
        text=text,
        cwd=cwd,
        input_data=input_bytes,
        env=passthrough_env,
    )
    result["mode"] = "host_fallback" if policy == "auto" else result["mode"]
    _stats_bump("host", binary)
    return result


def network_for(binary: str, *, allow_network: bool) -> str:
    """Choose container network mode for an analyzer binary."""
    if str(binary).lower() in NETWORK_TOOLS and allow_network:
        return "bridge"
    return "none"


def run_analyzer_text(argv: Sequence[str], **kwargs: Any) -> dict[str, Any]:
    kwargs.setdefault("text", True)
    return run_analyzer_command(argv, **kwargs)


def run_analyzer_bytes(argv: Sequence[str], **kwargs: Any) -> dict[str, Any]:
    kwargs.setdefault("text", False)
    return run_analyzer_command(argv, **kwargs)
