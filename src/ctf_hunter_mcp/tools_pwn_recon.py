"""MCP tools for pwn recon: seccomp, libc profiling/cache, heap planning,
ORW chain building, crash triage, and the pwn playbook planner."""

from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import shutil
import time
from pathlib import Path
from typing import Any

from .app import mcp
from .pwn_ops import PwnError, resolve_remote_libc, session_manager, triage_binary
from .pwn_recon import (
    build_orw_chain,
    crash_preload_source,
    decode_seccomp,
    find_main_return_offset,
    guess_profiles,
    heap_sim,
    list_profiles,
    load_profile,
    parse_crash_report,
    profile_from_file,
    profile_from_reader,
    save_profile,
    find_main_return_in_file,
    heap_trace_source,
    parse_heap_log,
    scan_gadgets_from_file,
    scan_gadgets_from_memory_image,
)
from .tools_pwn import _pick_binary
from .playbooks import PlaybookStore
from .runtime import get_runtime
from .solver import SolverRunner


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _as_int(value: Any, name: str = "value") -> int:
    if isinstance(value, int):
        return value
    text = str(value or "").strip().replace("_", "")
    try:
        return int(text, 0)
    except ValueError as exc:
        raise PwnError(f"{name} must be an integer: {value!r}") from exc


def _session(session_id: str):
    return session_manager().get(session_id)


def _challenge(runtime: Any, challenge_id: str) -> dict:
    challenge = runtime.db.get_challenge(challenge_id) if challenge_id else None
    if not challenge:
        raise ValueError(f"challenge not found: {challenge_id}")
    return challenge


def _gadget_filter(profile: dict[str, Any], needs: list[str] | None) -> dict[str, Any]:
    table = profile.get("gadget_table") or {}
    summary = profile.get("gadgets") or {}
    if not needs:
        return {"summary": summary, "table": {k: v[:5] for k, v in table.items()}}
    wanted = [need.lower() for need in needs]
    out = {}
    for name, items in table.items():
        if any(need in name.lower() for need in wanted):
            out[name] = items[:8]
    return {"summary": summary, "table": out}


# ================================================================ seccomp
@mcp.tool()
def pwn_seccomp(
    challenge_id: str = "",
    binary: str = "",
    attachment: str = "",
    bpf_hex: str = "",
    seccomp_tools_output: str = "",
    timeout: float = 15.0,
) -> dict[str, Any]:
    """Decode a seccomp-BPF allow-list and recommend an exploitation strategy.

    Resolution order: ``seccomp_tools_output``, ``bpf_hex``, then the challenge
    binary (run through ``seccomp-tools dump``) or a raw scan of the binary's
    BPF program. Returns the allowed syscall names, the default action, and
    concrete next steps (ORW / SROP / sendfile / shellcode).
    """
    try:
        runtime = get_runtime()
        path = Path(binary).expanduser() if binary else None
        if path is None and challenge_id:
            challenge = _challenge(runtime, challenge_id)
            path = _pick_binary(runtime, challenge, attachment)
        result = decode_seccomp(
            binary=path,
            bpf_hex=bpf_hex,
            seccomp_tools_output=seccomp_tools_output,
            timeout=timeout,
        )
        if challenge_id and result.get("ok"):
            runtime.db.add_finding(
                challenge_id,
                kind="pwn_seccomp",
                value=",".join(result.get("allowed_names", []))[:2000],
                source="pwn_seccomp",
                confidence=0.9,
                metadata={
                    "default_action": result.get("default_action"),
                    "allowed_count": result.get("allowed_count"),
                    "strategy": result.get("strategy", []),
                    "binary": str(path or ""),
                },
            )
        return result
    except Exception as exc:  # noqa: BLE001
        return _error("pwn_seccomp_failed", f"{type(exc).__name__}: {exc}")


# ================================================================ libc profile
@mcp.tool()
def pwn_libc_profile(
    session_id: str,
    leak: str,
    read_code: str,
    names: list[str] | None = None,
    initial_span: int = 0x400000,
    force: bool = False,
    save: bool = True,
) -> dict[str, Any]:
    """Resolve the exact remote libc, dump its image, and build a gadget profile.

    ``read_code`` must define ``read(addr, n) -> bytes`` using the injected
    ``s`` session (same contract as ``pwn_libc_resolve``). Before dumping, the
    tool checks the cross-challenge libc cache for a profile whose known arena
    delta matches the leak's low 12 bits and verifies the candidate base with
    an ELF-magic read; this avoids re-dumping a build seen in another challenge.

    The returned profile contains base/delta, build id, version, normalized
    symbol offsets, gadgets (pop rdi/rsi/rdx/rax, syscall;ret, xchg, ...),
    ``main_return_candidates`` (the saved return address of main), and the
    saved image path for later gadget scans.
    """
    try:
        runtime = get_runtime()
        session = _session(session_id)
        leak_value = _as_int(leak, "leak")
        # Build a minimal namespace for the read callback.
        from .pwn_ops import pwn_py_namespace

        namespace = pwn_py_namespace(session)
        exec(compile(read_code or "", "<libc_read>", "exec"), namespace, namespace)
        read = namespace.get("read")
        if not callable(read):
            return _error(
                "libc_read_missing",
                "read_code did not define a callable read(addr, n)",
                "Define read(addr, n) using s.send/s.recv_until/s.recv_exact.",
            )
        cache_hits = []
        if not force:
            for entry in guess_profiles(runtime.settings, leak_value):
                base = int(entry["candidate_base"])
                try:
                    if read(base, 4) == b"\x7fELF":
                        cached = load_profile(runtime.settings, entry["key"])
                        if cached:
                            cached["base"] = base
                            cached["delta"] = leak_value - base
                            cached["cache_hit"] = True
                            cached["cache_reason"] = entry.get("reason", "")
                            cache_hits.append(cached)
                except Exception:
                    continue
            if cache_hits:
                best = cache_hits[0]
                return {
                    **best,
                    "cache_hits": cache_hits,
                    "next": "Use pwn_orw_chain with this profile, or force=True to re-dump.",
                }
        profile = profile_from_reader(
            read,
            leak_value,
            names=names or None,
            initial_span=max(0x1000, int(initial_span)),
        )
        if not profile.get("ok"):
            return {"ok": False, "error": profile.get("error", "libc profile failed"), **profile}
        image = profile.pop("image", b"")
        profile["image_bytes"] = len(image)
        if save:
            stored = {**profile, "image": image}
            save_profile(runtime.settings, stored)
            profile["image_path"] = stored.get("image_path", "")
            profile["cache_key"] = stored.get("cache_key", "")
        if session.challenge_id:
            runtime.db.add_finding(
                session.challenge_id,
                kind="pwn_libc_profile",
                value=profile.get("build_id") or profile.get("image_sha256", "")[:16],
                source=f"pwn_libc_profile:{session.id}",
                confidence=0.95,
                metadata={
                    "base": profile.get("base"),
                    "delta": profile.get("delta"),
                    "version": profile.get("version"),
                    "image_path": profile.get("image_path"),
                    "main_return_candidates": profile.get("main_return_candidates", [])[:5],
                    "gadgets": sorted(profile.get("gadgets", {})),
                },
            )
        return profile
    except Exception as exc:  # noqa: BLE001
        return _error("libc_profile_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_libc_cache(query: str = "", leak: str = "", limit: int = 50) -> dict[str, Any]:
    """List cached libc profiles, or guess a profile from a leaked pointer.

    ``leak`` matches cached profiles by the low 12 bits of their known
    arena delta and returns page-aligned candidate bases. Verify a candidate
    with an ELF-magic read before trusting it.
    """
    try:
        runtime = get_runtime()
        if leak:
            return {
                "ok": True,
                "leak": _as_int(leak, "leak"),
                "candidates": guess_profiles(runtime.settings, _as_int(leak, "leak")),
            }
        return {
            "ok": True,
            "count": len(list_profiles(runtime.settings, query, limit=max(1, int(limit)))),
            "profiles": list_profiles(runtime.settings, query, limit=max(1, int(limit))),
        }
    except Exception as exc:  # noqa: BLE001
        return _error("libc_cache_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_gadgets(
    libc_path: str = "",
    profile_key: str = "",
    needs: list[str] | None = None,
    memory_image: bool = False,
) -> dict[str, Any]:
    """Scan a libc file/memory image or a cached profile for ROP gadgets.

    ``needs`` filters by substring (for example ``["pop rdi", "syscall"]``).
    For a raw memory image (offsets equal virtual addresses), set
    ``memory_image=True``.
    """
    try:
        if profile_key:
            runtime = get_runtime()
            profile = load_profile(runtime.settings, profile_key)
            if not profile:
                return _error("profile_not_found", f"no cached profile {profile_key!r}")
            return {"ok": True, "profile_key": profile_key, **_gadget_filter(profile, needs)}
        path = Path(libc_path).expanduser()
        if not path.is_file():
            return _error("libc_not_found", f"not a file: {path}")
        if memory_image:
            image = path.read_bytes()
            table = scan_gadgets_from_memory_image(image)
            profile = {"gadget_table": table, "gadgets": {
                name: {"offset": items[0]["offset"], "extra": items[0].get("extra", 0), "count": len(items)}
                for name, items in table.items() if items
            }}
        else:
            profile = profile_from_file(path)
        result = _gadget_filter(profile, needs)
        if not memory_image:
            image_data = path.read_bytes()
            from .pwn_ops import ELFImage

            elf = ELFImage.from_file(path)
            main_returns = find_main_return_in_file(image_data, elf.phdrs)[:10]
        else:
            main_returns = find_main_return_offset(path.read_bytes())[:10]
        result.update(
            {
                "ok": True,
                "path": str(path),
                "main_return_candidates": main_returns,
            }
        )
        return result
    except Exception as exc:  # noqa: BLE001
        return _error("gadgets_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_orw_chain(
    profile_key: str = "",
    libc_path: str = "",
    memory_image: bool = False,
    paths: list[str] | None = None,
    chain_addr: str = "",
    data_addr: str = "",
    read_len: int = 0x200,
    write_fd: int = 1,
    target_fd: int = 3,
    close_between: bool = True,
    align: bool = True,
) -> dict[str, Any]:
    """Build a seccomp-safe open/read/write ROP chain from a libc profile.

    Use ``profile_key`` from ``pwn_libc_profile`` or ``libc_path`` for a local
    libc. ``chain_addr`` is the address where the chain blob will be written;
    paths and the read buffer are appended after it. ``data_addr`` places them
    at a separate writable address instead. The result includes the chain with
    per-qword notes, the blob hex, and the data layout.
    """
    try:
        if profile_key:
            runtime = get_runtime()
            profile = load_profile(runtime.settings, profile_key)
            if not profile:
                return _error("profile_not_found", f"no cached profile {profile_key!r}")
        else:
            path = Path(libc_path).expanduser()
            if not path.is_file():
                return _error("libc_not_found", f"not a file: {path}")
            if memory_image:
                table = scan_gadgets_from_memory_image(path.read_bytes())
                profile = {
                    "gadget_table": table,
                    "gadgets": {
                        name: {"offset": items[0]["offset"], "extra": items[0].get("extra", 0)}
                        for name, items in table.items() if items
                    },
                }
            else:
                profile = profile_from_file(path)
        result = build_orw_chain(
            profile,
            paths or ["flag", "/flag", "flag.txt"],
            chain_addr=_as_int(chain_addr, "chain_addr") if chain_addr else None,
            data_addr=_as_int(data_addr, "data_addr") if data_addr else None,
            read_len=max(1, int(read_len)),
            write_fd=int(write_fd),
            target_fd=int(target_fd),
            close_between=bool(close_between),
            align=bool(align),
        )
        return result
    except Exception as exc:  # noqa: BLE001
        return _error("orw_chain_failed", f"{type(exc).__name__}: {exc}")


# ================================================================ heap
@mcp.tool()
def pwn_heap_sim(
    ops: list[dict[str, Any]],
    base: str = "0x555555559000",
    include_tcache_struct: bool = True,
) -> dict[str, Any]:
    """Simulate malloc/free order and return the resulting glibc heap layout.

    Each op is ``{"op": "malloc", "size": 0x1000, "id": "C0"}`` or
    ``{"op": "free", "id": "C0"}``. The model covers tcache bins, fastbins,
    unsorted-bin splitting, small-bin exact fits, top consolidation, and
    adjacent user-address deltas. Use it to check offsets before running an
    exploit (for example whether a victim object lands at U+0x30 or U+0x40).
    """
    try:
        result = heap_sim(
            ops,
            base=_as_int(base, "base"),
            include_tcache_struct=bool(include_tcache_struct),
        )
        return {"ok": True, **result}
    except Exception as exc:  # noqa: BLE001
        return _error("heap_sim_failed", f"{type(exc).__name__}: {exc}")


# ================================================================ crash triage
@mcp.tool()
def pwn_crash_triage(
    challenge_id: str,
    exploit_code: str = "",
    input_hex: str = "",
    binary: str = "",
    attachment: str = "",
    libc_dir: str = "",
    auto_libc: bool = True,
    timeout: float = 180.0,
    extra_env: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Run an exploit locally with a SIGSEGV/SIGSYS handler and parse the crash.

    Provide ``exploit_code`` (Python; may use pwntools) or a static
    ``input_hex`` payload. The tool preloads a small signal handler into the
    challenge process; on SIGSEGV/SIGABRT/SIGILL/SIGSYS it writes registers
    and the fault address to ``/work/crash.txt``. The returned diagnosis flags
    common chain bugs: raw gadget offsets missing the libc/PIE base, null
    return addresses, seccomp SIGSYS, and heap corruption SIGABRT.

    If ``exploit_code`` is given, it receives ``CTF_BINARY``,
    ``CTF_INPUT``, ``CTF_LIBC_DIR``, ``CTF_LIBC_LD``, and ``CTF_LOADER`` in
    the environment. It must launch the challenge itself (pwntools
    ``process``/``remote`` is fine).
    """
    try:
        runtime = get_runtime()
        challenge = _challenge(runtime, challenge_id)
        executable = _pick_binary(runtime, challenge, attachment)
        rel = executable.relative_to(Path(challenge["workspace"]))
        libc_mount = ""
        ld_name = ""
        auto_used = False
        if not libc_dir and auto_libc:
            host_lib = Path("/lib/x86_64-linux-gnu")
            host_ld = host_lib / "ld-linux-x86-64.so.2"
            if host_ld.is_file():
                libc_mount = str(host_lib)
                ld_name = host_ld.name
                auto_used = True
        if libc_dir:
            folder = Path(libc_dir).expanduser().resolve()
            libc = next(iter(folder.glob("libc.so.6")), None) or next(iter(folder.glob("**/libc.so.6")), None)
            ld = next(iter(folder.glob("ld-linux*.so*")), None) or next(iter(folder.glob("**/ld-linux*.so*")), None)
            if libc and ld:
                libc_mount = str(folder)
                ld_name = ld.name
        payload_b64 = base64.b64encode(bytes.fromhex(re.sub(r"[^0-9a-fA-F]", "", input_hex))).decode()
        code_b64 = base64.b64encode((exploit_code or "").encode()).decode()
        preload_b64 = base64.b64encode(crash_preload_source().encode()).decode()
        env = {
            "CTF_BINARY": f"/challenge/{rel}",
            "CTF_INPUT": "/work/input.bin",
            "CTF_LIBC_DIR": "/libc" if libc_mount else "",
            "CTF_LIBC_LD": ld_name,
            "CTF_LOADER": f"/libc/{ld_name}" if libc_mount and ld_name else "",
        }
        env.update({str(k): str(v) for k, v in (extra_env or {}).items()})
        env_exports = "export " + " ".join(
            f"{key}={shlex_quote(value)}" for key, value in env.items()
        )
        script = f"""
set -u
mkdir -p /work
python3 - <<'PY'
import base64
open('/work/input.bin','wb').write(base64.b64decode({payload_b64!r}))
open('/work/crash.c','wb').write(base64.b64decode({preload_b64!r}))
open('/work/exploit.py','wb').write(base64.b64decode({code_b64!r}))
PY
gcc -shared -fPIC -O0 -o /work/crash.so /work/crash.c 2>/work/gcc.err || {{ cat /work/gcc.err; exit 3; }}
export LD_PRELOAD=/work/crash.so
{env_exports}
if [ -n "$CTF_LOADER" ]; then
  export CTF_RUN="$CTF_LOADER --library-path /libc $CTF_BINARY"
else
  export CTF_RUN="$CTF_BINARY"
fi
if [ -s /work/exploit.py ]; then
  timeout {max(5, int(timeout))} python3 /work/exploit.py 2>/work/exploit.err || true
  echo '===EXPLOIT_STDERR==='
  tail -c 20000 /work/exploit.err || true
else
  timeout {max(5, int(timeout))} /bin/sh -c "$CTF_RUN < $CTF_INPUT" 2>/work/run.err || true
  echo '===RUN_STDERR==='
  tail -c 20000 /work/run.err || true
fi
echo '===CRASH==='
cat /work/crash.txt 2>/dev/null || echo 'no crash report'
"""
        mounts = []
        if libc_mount:
            mounts.append((libc_mount, "/libc", True))
        runner = SolverRunner(runtime.settings)
        result = runner.run(
            challenge,
            code=script,
            language="bash",
            filename="triage.sh",
            timeout_seconds=int(max(10, timeout + 30)),
            network="none",
            extra_mounts=mounts,
        )
        text = (result.get("stdout") or "") + "\n" + (result.get("stderr") or "")
        crash_text = ""
        if "===CRASH===" in text:
            crash_text = text.split("===CRASH===", 1)[1]
        parsed = parse_crash_report(crash_text)
        parsed["run"] = {
            "exit_code": result.get("exit_code"),
            "timed_out": result.get("timed_out"),
            "stdout_tail": (result.get("stdout") or "")[-4000:],
            "stderr_tail": (result.get("stderr") or "")[-4000:],
        }
        if challenge_id:
            runtime.db.add_finding(
                challenge_id,
                kind="pwn_crash_triage",
                value="crash" if parsed.get("ok") else "no-crash",
                source="pwn_crash_triage",
                confidence=0.8,
                metadata={
                    "signal": parsed.get("signal"),
                    "registers": parsed.get("registers"),
                    "diagnosis": parsed.get("diagnosis"),
                },
            )
        return parsed
    except Exception as exc:  # noqa: BLE001
        return _error("crash_triage_failed", f"{type(exc).__name__}: {exc}")




@mcp.tool()
def pwn_heap_replay(
    challenge_id: str,
    input_hex: str = "",
    exploit_code: str = "",
    binary: str = "",
    attachment: str = "",
    libc_dir: str = "",
    auto_libc: bool = True,
    timeout: float = 120.0,
    extra_env: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Run a local challenge and log every malloc/free/calloc/realloc.

    The solver compiles an ``LD_PRELOAD`` logger and runs either a static
    ``input_hex`` payload or ``exploit_code`` (Python, pwntools allowed). It
    returns the real allocation order, live chunks, request/chunk sizes, and
    adjacent user-address deltas. Use it to validate ``pwn_heap_sim`` against
    the binary's actual menu sequence (for example the victim object at
    ``U+0x30``).

    ``exploit_code`` receives the same ``CTF_*`` environment as
    ``pwn_crash_triage`` and must launch the challenge itself.
    """
    try:
        runtime = get_runtime()
        challenge = _challenge(runtime, challenge_id)
        executable = _pick_binary(runtime, challenge, attachment)
        rel = executable.relative_to(Path(challenge["workspace"]))
        libc_mount = ""
        ld_name = ""
        auto_used = False
        if not libc_dir and auto_libc:
            host_lib = Path("/lib/x86_64-linux-gnu")
            host_ld = host_lib / "ld-linux-x86-64.so.2"
            if host_ld.is_file():
                libc_mount = str(host_lib)
                ld_name = host_ld.name
                auto_used = True
        if libc_dir:
            folder = Path(libc_dir).expanduser().resolve()
            libc = next(iter(folder.glob("libc.so.6")), None) or next(iter(folder.glob("**/libc.so.6")), None)
            ld = next(iter(folder.glob("ld-linux*.so*")), None) or next(iter(folder.glob("**/ld-linux*.so*")), None)
            if libc and ld:
                libc_mount = str(folder)
                ld_name = ld.name
        payload_b64 = base64.b64encode(bytes.fromhex(re.sub(r"[^0-9a-fA-F]", "", input_hex))).decode()
        code_b64 = base64.b64encode((exploit_code or "").encode()).decode()
        logger_b64 = base64.b64encode(heap_trace_source().encode()).decode()
        env = {
            "CTF_BINARY": f"/challenge/{rel}",
            "CTF_INPUT": "/work/input.bin",
            "CTF_LIBC_DIR": "/libc" if libc_mount else "",
            "CTF_LIBC_LD": ld_name,
            "CTF_LOADER": f"/libc/{ld_name}" if libc_mount and ld_name else "",
            "CTF_HEAP_TARGET": Path(rel).name[:15],
        }
        env.update({str(k): str(v) for k, v in (extra_env or {}).items()})
        env_exports = "export " + " ".join(
            f"{key}={shlex_quote(value)}" for key, value in env.items()
        )
        script = f"""
set -u
mkdir -p /work
python3 - <<'PY'
import base64
open('/work/input.bin','wb').write(base64.b64decode({payload_b64!r}))
open('/work/heap_log.c','wb').write(base64.b64decode({logger_b64!r}))
open('/work/exploit.py','wb').write(base64.b64decode({code_b64!r}))
PY
gcc -shared -fPIC -O0 -o /work/heap_log.so /work/heap_log.c 2>/work/gcc.err || {{ cat /work/gcc.err; exit 3; }}
export LD_PRELOAD=/work/heap_log.so
{env_exports}
if [ -n "$CTF_LOADER" ]; then
  export CTF_RUN="$CTF_LOADER --library-path /libc $CTF_BINARY"
else
  export CTF_RUN="$CTF_BINARY"
fi
if [ -s /work/exploit.py ]; then
  timeout {max(5, int(timeout))} python3 /work/exploit.py 2>/work/exploit.err || true
  echo '===EXPLOIT_STDERR==='
  tail -c 10000 /work/exploit.err || true
else
  timeout {max(5, int(timeout))} /bin/sh -c "$CTF_RUN < $CTF_INPUT" 2>/work/run.err || true
  echo '===RUN_STDERR==='
  tail -c 10000 /work/run.err || true
fi
echo '===COMM==='
cat /work/heap_comm.log 2>/dev/null || true
echo
echo '===HEAP==='
cat /work/heap.log 2>/dev/null || echo 'no heap log'
"""
        mounts = []
        if libc_mount:
            mounts.append((libc_mount, "/libc", True))
        runner = SolverRunner(runtime.settings)
        result = runner.run(
            challenge,
            code=script,
            language="bash",
            filename="heap_replay.sh",
            timeout_seconds=int(max(10, timeout + 30)),
            network="none",
            extra_mounts=mounts,
        )
        text = (result.get("stdout") or "") + "\n" + (result.get("stderr") or "")
        heap_text = ""
        if "===HEAP===" in text:
            heap_text = text.split("===HEAP===", 1)[1]
        comm = ""
        if "===COMM===" in text:
            comm = text.split("===COMM===", 1)[1].split("===HEAP===", 1)[0].strip()
        parsed = parse_heap_log(heap_text)
        parsed["comm"] = comm
        parsed["run"] = {
            "exit_code": result.get("exit_code"),
            "timed_out": result.get("timed_out"),
            "stdout_tail": (result.get("stdout") or "")[-4000:],
            "stderr_tail": (result.get("stderr") or "")[-4000:],
        }
        if challenge_id:
            runtime.db.add_finding(
                challenge_id,
                kind="pwn_heap_replay",
                value=f"{parsed.get('event_count', 0)} events",
                source="pwn_heap_replay",
                confidence=0.85,
                metadata={
                    "live": parsed.get("live", [])[:40],
                    "adjacent": parsed.get("adjacent", [])[:40],
                },
            )
        return parsed
    except Exception as exc:  # noqa: BLE001
        return _error("heap_replay_failed", f"{type(exc).__name__}: {exc}")


def shlex_quote(value: str) -> str:
    import shlex

    return shlex.quote(str(value))


# ================================================================ pwn planner
_PWN_QUERIES = [
    "remote libc unknown base in-memory ELF dynsym build id arena delta leak",
    "heap UAF tcache unsorted bin struct overlap arbitrary read write menu",
    "seccomp allow-list openat read write ORW SROP ROP chain",
    "environ stack leak saved return address main ret2libc PIE",
    "glibc safe linking tcache poisoning heap overflow adjacent object",
]


@mcp.tool()
def pwn_plan(
    challenge_id: str,
    attachment: str = "",
    search: bool = True,
    limit: int = 8,
) -> dict[str, Any]:
    """Fingerprint a pwn challenge and retrieve the most relevant techniques.

    Combines pwn triage (protections, menu strings, free/UAF hints), seccomp
    decoding, and multi-query playbook retrieval. Use this before choosing an
    exploit path; the returned ``pipeline`` suggests the primitive order and
    the matching tools.
    """
    try:
        runtime = get_runtime()
        challenge = _challenge(runtime, challenge_id)
        executable = _pick_binary(runtime, challenge, attachment)
        output = Path(challenge["workspace"]) / "analysis"
        features: dict[str, Any] = {"binary": str(executable)}
        try:
            triage = triage_binary(executable, output)
            features["protections"] = triage.get("protections")
            features["menu_strings"] = triage.get("menu_strings", [])[:30]
            features["uaf_hints"] = triage.get("uaf_hints", [])[:20]
            features["free_contexts"] = triage.get("free_contexts", [])[:5]
        except Exception as exc:  # noqa: BLE001
            features["triage_error"] = f"{type(exc).__name__}: {exc}"
        seccomp = {}
        try:
            seccomp = decode_seccomp(binary=executable, timeout=10)
        except Exception as exc:  # noqa: BLE001
            seccomp = {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        features["seccomp"] = {
            key: seccomp.get(key)
            for key in ("ok", "allowed_count", "default_action", "allowed_names", "strategy")
        }
        terms = set()
        description = str(challenge.get("description") or "").lower()
        terms.update(re.findall(r"[a-z][a-z0-9_]{3,}", description)[:20])
        for text in features.get("menu_strings", []) + features.get("uaf_hints", []):
            terms.update(re.findall(r"[a-z][a-z0-9_]{3,}", str(text).lower())[:10])
        queries = [" ".join(sorted(terms))[:300]] + _PWN_QUERIES
        if seccomp.get("ok"):
            queries.append("seccomp " + " ".join(seccomp.get("allowed_names", [])))
        merged: dict[str, dict[str, Any]] = {}
        store = PlaybookStore(runtime.settings) if search else None
        if store:
            for query in queries:
                if not query.strip():
                    continue
                try:
                    docs = store.search_multi(query, category="pwn", limit=max(3, int(limit)))
                except Exception:
                    docs = store.search(query, limit=max(3, int(limit)))
                for rank, doc in enumerate(docs):
                    doc_id = str(doc.get("doc_id", ""))
                    if not doc_id:
                        continue
                    item = merged.setdefault(
                        doc_id,
                        {
                            "doc_id": doc_id,
                            "title": doc.get("title", ""),
                            "category": doc.get("category", ""),
                            "validation": doc.get("validation", ""),
                            "snippet": str(doc.get("body", ""))[:300],
                            "hits": 0,
                            "top_of_query": False,
                            "queries": [],
                        },
                    )
                    item["hits"] += 1
                    if rank == 0:
                        item["top_of_query"] = True
                    item["queries"].append(query[:80])
        results = sorted(
            merged.values(),
            key=lambda item: (bool(item.get("top_of_query")), item["hits"]),
            reverse=True,
        )[: max(1, int(limit))]
        pipeline = [
            "1. pwn_triage -> map object structs, menu frees, and the alias/edit primitive.",
            "2. pwn_seccomp -> confirm the allow-list and pick ORW/SROP/FSOP.",
            "3. pwn_libc_profile -> resolve the exact remote libc and cache gadgets.",
            "4. pwn_heap_sim -> plan the tcache/unsorted choreography before running it.",
            "5. pwn_orw_chain -> build the seccomp-safe chain; pwn_crash_triage on failure.",
            "6. record_artifact_recovery when the target file is read by the chain.",
        ]
        if seccomp.get("ok") and "execve" in (seccomp.get("allowed_names") or []):
            pipeline[1] = "2. seccomp allows execve: a shell or one_gadget is viable."
        runtime.db.add_finding(
            challenge_id,
            kind="pwn_plan",
            value=str(features.get("protections", ""))[:500],
            source="pwn_plan",
            confidence=0.75,
            metadata={
                "seccomp": features["seccomp"],
                "results": [item["doc_id"] for item in results],
                "menu_strings": features.get("menu_strings", [])[:10],
            },
        )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "features": features,
            "queries": queries,
            "playbooks": results,
            "pipeline": pipeline,
            "next_tools": [
                "pwn_libc_profile",
                "pwn_orw_chain",
                "pwn_heap_sim",
                "pwn_crash_triage",
            ],
        }
    except Exception as exc:  # noqa: BLE001
        return _error("pwn_plan_failed", f"{type(exc).__name__}: {exc}")


# ================================================================ evidence
@mcp.tool()
def record_artifact_recovery(
    challenge_id: str,
    candidate: str,
    session_id: str = "",
    technique: str = "",
    evidence: str = "",
    confirm: bool = False,
) -> dict[str, Any]:
    """Record a flag read from the target artifact as strong evidence.

    This never marks a flag platform-verified. It stores a candidate with
    status ``strong_candidate``, links the session transcript (if any), and
    writes a verification record explaining that the value was recovered by
    the exploit from the target's own file. Use ``verify_flag`` or CTFd for
    actual platform acceptance.
    """
    try:
        runtime = get_runtime()
        challenge = _challenge(runtime, challenge_id)
        value = (candidate or "").strip()
        if not value:
            return _error("empty_candidate", "candidate is empty")
        if not re.fullmatch(r"[A-Za-z0-9_]+\{[^\r\n]{1,512}\}", value):
            return _error(
                "bad_format",
                "candidate does not look like a flag",
                "format is PREFIX{body}",
            )
        refs: list[dict[str, Any]] = []
        transcript_sha = ""
        transcript_path = ""
        if session_id:
            session = _session(session_id)
            text = session.transcript_text()
            transcript_sha = hashlib.sha256(text.encode("latin-1", "replace")).hexdigest()
            if session.log_path:
                transcript_path = str(session.log_path)
            refs.append(
                {
                    "type": "pwn_session",
                    "source": f"session:{session.id}",
                    "sha256": transcript_sha,
                    "host": session.host,
                    "port": session.port,
                    "tls": session.tls,
                }
            )
        if evidence:
            refs.append({"type": "artefact", "source": "operator_note", "value": evidence[:2000]})
        runtime.db.add_candidate(
            challenge_id,
            value=value,
            source=f"artifact_recovery:{session_id or 'manual'}",
            method=technique or "orw_read",
            confidence=0.95,
            evidence=refs,
        )
        runtime.db.add_verification(
            challenge_id,
            candidate=value,
            status="strong_candidate",
            reason=(
                "Recovered from the target's own file by the exploit chain "
                f"({technique or 'ORW read'}); not platform-verified."
            ),
            confidence=0.95,
            source=f"artifact_recovery:{session_id or 'manual'}",
            method=technique or "orw_read",
            evidence=refs,
        )
        runtime.db.add_finding(
            challenge_id,
            kind="artifact_recovery",
            value=value,
            source=f"artifact_recovery:{session_id or 'manual'}",
            confidence=0.95,
            metadata={
                "technique": technique,
                "evidence": evidence[:2000],
                "transcript_path": transcript_path,
                "transcript_sha256": transcript_sha,
                "confirmed": bool(confirm),
                "verification": "strong_candidate",
            },
        )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "candidate": value,
            "status": "strong_candidate",
            "verified": False,
            "reason": "artifact recovery is strong evidence, not platform acceptance",
            "transcript_path": transcript_path,
            "transcript_sha256": transcript_sha,
        }
    except Exception as exc:  # noqa: BLE001
        return _error("artifact_recovery_failed", f"{type(exc).__name__}: {exc}")
