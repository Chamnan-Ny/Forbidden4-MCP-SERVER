"""Headless binary instrumentation: local oracle, libc hooks, gdb traces, decompile.

These are deliberately lightweight host-side helpers.  They are not a
replacement for a full debugger UI; they turn the common reversing primitives
(run this binary with this input, hook memcmp, log a function's registers, show
me the decompiled function) into single calls.
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import uuid
from pathlib import Path
from typing import Any

from .config import Settings
from .db import Database, utc_now
from .envsafe import child_env

LOG = logging.getLogger(__name__)

HOOK_FUNCTIONS = ("memcmp", "strcmp", "strncmp", "strcpy", "strncpy", "strcasecmp")


class BinaryToolError(ValueError):
    pass


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def resolve_binary(
    settings: Settings,
    challenge: dict | None,
    *,
    binary: str = "",
    relative_path: str = "",
) -> Path:
    raw = (relative_path or binary or "").strip()
    if not raw:
        raise BinaryToolError("binary or relative_path is required")
    candidate = Path(raw).expanduser()
    if not candidate.is_absolute():
        if challenge is None:
            raise BinaryToolError("relative paths require challenge_id")
        candidate = Path(challenge["workspace"]) / candidate
    candidate = candidate.resolve()
    if not candidate.is_file():
        raise BinaryToolError(f"binary not found: {candidate}")
    roots = [settings.workspace.resolve(), *settings.import_root_paths]
    if challenge is not None:
        roots.insert(0, Path(challenge["workspace"]).resolve())
    if not any(str(candidate).startswith(str(root) + os.sep) or candidate == root for root in roots):
        raise BinaryToolError(f"binary is outside allowed roots: {candidate}")
    return candidate


def _evidence_dir(settings: Settings, challenge: dict | None, kind: str) -> Path:
    if challenge is not None:
        directory = Path(challenge["workspace"]) / "evidence" / kind
    else:
        directory = settings.data_dir / "evidence" / kind
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def _truncate(text: str, limit: int) -> tuple[str, bool]:
    return (text[:limit], len(text) > limit)


def _kill_tree(proc: subprocess.Popen) -> None:
    try:
        os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
    except OSError:
        try:
            proc.kill()
        except OSError:
            pass


def _run_process(
    command: list[str],
    *,
    stdin_data: bytes = b"",
    timeout: float = 15.0,
    env: dict[str, str] | None = None,
    cwd: str | None = None,
) -> dict[str, Any]:
    started = time.monotonic()
    timed_out = False
    try:
        proc = subprocess.Popen(
            command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            start_new_session=True,
            env=env,
            cwd=cwd,
        )
    except OSError as exc:
        raise BinaryToolError(f"could not start {command[0]}: {exc}") from exc
    try:
        stdout_b, stderr_b = proc.communicate(input=stdin_data, timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        _kill_tree(proc)
        try:
            stdout_b, stderr_b = proc.communicate(timeout=5)
        except subprocess.TimeoutExpired:
            stdout_b, stderr_b = b"", b""
    return {
        "exit_code": proc.returncode,
        "timed_out": timed_out,
        "duration_ms": int((time.monotonic() - started) * 1000),
        "stdout_bytes": stdout_b,
        "stderr_bytes": stderr_b,
    }


def run_oracle(
    settings: Settings,
    challenge: dict | None,
    *,
    binary: str = "",
    relative_path: str = "",
    args: list[str] | None = None,
    stdin: str = "",
    stdin_hex: str = "",
    env: dict[str, str] | None = None,
    timeout: float = 15.0,
    cwd: str = "",
    preload: str = "",
    hook: list[str] | None = None,
    allow_execution: bool = False,
) -> dict[str, Any]:
    path = resolve_binary(settings, challenge, binary=binary, relative_path=relative_path)
    if not (settings.enable_execution or allow_execution):
        raise BinaryToolError(
            "local execution is disabled; set CTF_HUNTER_ENABLE_EXECUTION=true or pass allow_execution=true"
        )
    hook_path = preload
    hook_info: dict[str, Any] | None = None
    if hook:
        hook_info = generate_hook(
            settings, challenge, functions=hook, output_name=f"hook_{uuid.uuid4().hex[:6]}.so"
        )
        hook_path = hook_info["path"]
    if stdin_hex:
        try:
            input_bytes = bytes.fromhex(stdin_hex.strip())
        except ValueError as exc:
            raise BinaryToolError(f"stdin_hex is not valid hex: {exc}") from exc
    else:
        input_bytes = (stdin or "").encode()
    run_env = child_env(env)
    # The oracle binary frequently needs its own library path; forward only the
    # loader variables, never the credential-bearing host environment.
    for key in ("LD_LIBRARY_PATH", "LD_LIBRARY_PATH_ORIG"):
        if os.environ.get(key):
            run_env[key] = os.environ[key]
    if hook_path:
        run_env["LD_PRELOAD"] = hook_path
    command = [str(path), *(args or [])]
    result = _run_process(
        command,
        stdin_data=input_bytes,
        timeout=timeout,
        env=run_env,
        cwd=cwd or None,
    )
    cap = settings.max_output_chars
    stdout = result["stdout_bytes"][:cap].decode("utf-8", "replace")
    stderr = result["stderr_bytes"][:cap].decode("utf-8", "replace")
    hooks: list[dict[str, Any]] = []
    for line in (stdout + "\n" + stderr).splitlines():
        if not line.startswith("CTF_HOOK "):
            continue
        try:
            hooks.append(json.loads(line[len("CTF_HOOK "):]))
        except json.JSONDecodeError:
            continue
    record = {
        "ok": True,
        "binary": str(path),
        "sha256": _sha256_file(path),
        "argv": command,
        "stdin_sha256": _sha256_bytes(input_bytes),
        "exit_code": result["exit_code"],
        "timed_out": result["timed_out"],
        "duration_ms": result["duration_ms"],
        "stdout": stdout,
        "stderr": stderr,
        "stdout_truncated": len(result["stdout_bytes"]) > cap,
        "stderr_truncated": len(result["stderr_bytes"]) > cap,
        "hooks": hooks,
        "hook_library": hook_path,
        "hook_info": hook_info,
    }
    if challenge is not None:
        directory = _evidence_dir(settings, challenge, "oracle")
        stamp = time.strftime("%Y%m%d_%H%M%S")
        (directory / f"oracle_{stamp}_{uuid.uuid4().hex[:4]}.json").write_text(
            json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        try:
            db = Database(settings.db_path)
            db.add_finding(
                challenge["id"],
                kind="oracle_run",
                value=Path(path).name,
                source=f"local_oracle:{record['sha256'][:12]}",
                confidence=0.8,
                metadata={
                    "exit_code": record["exit_code"],
                    "timed_out": record["timed_out"],
                    "duration_ms": record["duration_ms"],
                    "hook_events": len(hooks),
                },
            )
        except Exception:
            LOG.exception("could not persist oracle run")
    return record


_HOOK_SOURCE = r'''
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <unistd.h>
#include <dlfcn.h>

static void ctf_log(const char *json) {
    size_t n = strlen(json);
    (void)write(2, json, n);
    (void)write(2, "\n", 1);
}

static void hex(const unsigned char *data, size_t n, char *out, size_t cap) {
    static const char *h = "0123456789abcdef";
    size_t i, p = 0;
    if (cap < 3) { out[0] = 0; return; }
    out[p++] = '"';
    for (i = 0; i < n && p + 3 < cap; i++) {
        out[p++] = h[data[i] >> 4];
        out[p++] = h[data[i] & 15];
    }
    out[p++] = '"';
    out[p] = 0;
}
'''

_HOOK_BODIES = {
    "memcmp": r'''
int memcmp(const void *a, const void *b, size_t n) {
    static int (*real)(const void *, const void *, size_t) = NULL;
    if (!real) real = dlsym(RTLD_NEXT, "memcmp");
    char ha[160], hb[160], line[512];
    size_t cap = n > 64 ? 64 : n;
    hex((const unsigned char *)a, cap, ha, sizeof(ha));
    hex((const unsigned char *)b, cap, hb, sizeof(hb));
    int r = real(a, b, n);
    snprintf(line, sizeof(line), "CTF_HOOK {\"fn\":\"memcmp\",\"n\":%zu,\"a\":%s,\"b\":%s,\"ret\":%d}", n, ha, hb, r);
    ctf_log(line);
    return r;
}
''',
    "strcmp": r'''
int strcmp(const char *a, const char *b) {
    static int (*real)(const char *, const char *) = NULL;
    if (!real) real = dlsym(RTLD_NEXT, "strcmp");
    char ha[512], hb[512], line[1100];
    hex((const unsigned char *)a, strlen(a), ha, sizeof(ha));
    hex((const unsigned char *)b, strlen(b), hb, sizeof(hb));
    int r = real(a, b);
    snprintf(line, sizeof(line), "CTF_HOOK {\"fn\":\"strcmp\",\"a\":%s,\"b\":%s,\"ret\":%d}", ha, hb, r);
    ctf_log(line);
    return r;
}
''',
    "strncmp": r'''
int strncmp(const char *a, const char *b, size_t n) {
    static int (*real)(const char *, const char *, size_t) = NULL;
    if (!real) real = dlsym(RTLD_NEXT, "strncmp");
    char ha[512], hb[512], line[1100];
    size_t ca = strlen(a); if (ca > n) ca = n;
    size_t cb = strlen(b); if (cb > n) cb = n;
    hex((const unsigned char *)a, ca, ha, sizeof(ha));
    hex((const unsigned char *)b, cb, hb, sizeof(hb));
    int r = real(a, b, n);
    snprintf(line, sizeof(line), "CTF_HOOK {\"fn\":\"strncmp\",\"n\":%zu,\"a\":%s,\"b\":%s,\"ret\":%d}", n, ha, hb, r);
    ctf_log(line);
    return r;
}
''',
    "strcpy": r'''
char *strcpy(char *dst, const char *src) {
    static char *(*real)(char *, const char *) = NULL;
    if (!real) real = dlsym(RTLD_NEXT, "strcpy");
    char hs[512], line[600];
    hex((const unsigned char *)src, strlen(src), hs, sizeof(hs));
    snprintf(line, sizeof(line), "CTF_HOOK {\"fn\":\"strcpy\",\"src\":%s}", hs);
    ctf_log(line);
    return real(dst, src);
}
''',
    "strncpy": r'''
char *strncpy(char *dst, const char *src, size_t n) {
    static char *(*real)(char *, const char *, size_t) = NULL;
    if (!real) real = dlsym(RTLD_NEXT, "strncpy");
    char hs[512], line[600];
    size_t ca = strlen(src); if (ca > n) ca = n;
    hex((const unsigned char *)src, ca, hs, sizeof(hs));
    snprintf(line, sizeof(line), "CTF_HOOK {\"fn\":\"strncpy\",\"n\":%zu,\"src\":%s}", n, hs);
    ctf_log(line);
    return real(dst, src, n);
}
''',
    "strcasecmp": r'''
int strcasecmp(const char *a, const char *b) {
    static int (*real)(const char *, const char *) = NULL;
    if (!real) real = dlsym(RTLD_NEXT, "strcasecmp");
    char ha[512], hb[512], line[1100];
    hex((const unsigned char *)a, strlen(a), ha, sizeof(ha));
    hex((const unsigned char *)b, strlen(b), hb, sizeof(hb));
    int r = real(a, b);
    snprintf(line, sizeof(line), "CTF_HOOK {\"fn\":\"strcasecmp\",\"a\":%s,\"b\":%s,\"ret\":%d}", ha, hb, r);
    ctf_log(line);
    return r;
}
''',
}


def generate_hook(
    settings: Settings,
    challenge: dict | None,
    *,
    functions: list[str] | None = None,
    output_name: str = "hook.so",
) -> dict[str, Any]:
    requested = [name.strip() for name in (functions or ["memcmp"]) if name.strip()]
    unknown = [name for name in requested if name not in _HOOK_BODIES]
    if unknown:
        raise BinaryToolError(
            f"unsupported hook function(s): {', '.join(unknown)}; choose from {', '.join(HOOK_FUNCTIONS)}"
        )
    source = _HOOK_SOURCE + "\n".join(_HOOK_BODIES[name] for name in requested)
    directory = _evidence_dir(settings, challenge, "hooks")
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", output_name or "hook.so")
    if not name.endswith(".so"):
        name += ".so"
    source_path = directory / (name + ".c")
    library_path = directory / name
    source_path.write_text(source, encoding="utf-8")
    gcc = shutil.which("gcc") or shutil.which("cc")
    if not gcc:
        return {
            "ok": False,
            "error": "gcc/cc not found",
            "source": str(source_path),
            "source_text": source,
            "functions": requested,
        }
    result = _run_process(
        [gcc, "-shared", "-fPIC", "-O2", "-o", str(library_path), str(source_path), "-ldl"],
        timeout=60,
    )
    if result["exit_code"] != 0:
        return {
            "ok": False,
            "error": result["stderr_bytes"].decode("utf-8", "replace")[-2000:],
            "source": str(source_path),
            "source_text": source,
            "functions": requested,
        }
    return {
        "ok": True,
        "path": str(library_path),
        "source": str(source_path),
        "functions": requested,
        "sha256": _sha256_file(library_path),
    }


def _gdb_script(
    binary: Path,
    *,
    breakpoints: list[dict[str, Any]],
    gdb_script: str,
    pie_base: str,
    stdin_path: Path | None,
    args: list[str],
) -> str:
    lines = [
        "set pagination off",
        "set confirm off",
        "set print pretty off",
        "set disable-randomization on",
    ]
    if gdb_script.strip():
        lines.append(gdb_script.strip())
    else:
        if pie_base:
            if pie_base == "auto":
                lines.extend([
                    "starti",
                    "python",
                    "import gdb",
                    f"target = {str(binary)!r}",
                    "out = gdb.execute('info proc mappings', to_string=True)",
                    "for line in out.splitlines():",
                    "    if target in line:",
                    "        gdb.execute('set $base = ' + line.split()[0])",
                    "        break",
                    "end",
                ])
            else:
                lines.append(f"set $base = {pie_base}")
        for entry in breakpoints:
            spec = str(entry.get("spec") or "")
            if not spec:
                continue
            lines.append(f"break {spec}")
            commands = entry.get("commands")
            if commands is None:
                commands = ["printf \"HIT %s\\n\", $pc", "bt 3", "continue"]
            if isinstance(commands, str):
                commands = commands.splitlines()
            commands = [str(item) for item in commands]
            lines.append("commands")
            if not commands or commands[0].strip() != "silent":
                lines.append("silent")
            lines.extend(commands)
            lines.append("end")
    run_line = "run"
    if stdin_path is not None:
        run_line = f"run < {stdin_path}"
    lines.append(run_line)
    return "\n".join(lines) + "\n"


def debug_trace(
    settings: Settings,
    challenge: dict | None,
    *,
    binary: str = "",
    relative_path: str = "",
    breakpoints: list[dict[str, Any]] | None = None,
    gdb_script: str = "",
    pie_base: str = "",
    args: list[str] | None = None,
    stdin: str = "",
    stdin_hex: str = "",
    timeout: float = 20.0,
    allow_execution: bool = False,
) -> dict[str, Any]:
    path = resolve_binary(settings, challenge, binary=binary, relative_path=relative_path)
    if not (settings.enable_execution or allow_execution):
        raise BinaryToolError("local execution is disabled; set CTF_HUNTER_ENABLE_EXECUTION=true")
    gdb = shutil.which("gdb")
    if not gdb:
        raise BinaryToolError("gdb not found")
    normalized = []
    for entry in breakpoints or []:
        if isinstance(entry, str):
            normalized.append({"spec": entry})
        elif isinstance(entry, dict):
            normalized.append(entry)
    directory = _evidence_dir(settings, challenge, "gdb")
    stamp = f"{time.strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:4]}"
    stdin_path: Path | None = None
    if stdin_hex:
        try:
            data = bytes.fromhex(stdin_hex.strip())
        except ValueError as exc:
            raise BinaryToolError(f"stdin_hex is not valid hex: {exc}") from exc
        stdin_path = directory / f"stdin_{stamp}.bin"
        stdin_path.write_bytes(data)
    elif stdin:
        stdin_path = directory / f"stdin_{stamp}.txt"
        stdin_path.write_text(stdin, encoding="utf-8")
    script = _gdb_script(
        path,
        breakpoints=normalized,
        gdb_script=gdb_script,
        pie_base=pie_base,
        stdin_path=stdin_path,
        args=args or [],
    )
    script_path = directory / f"trace_{stamp}.gdb"
    script_path.write_text(script, encoding="utf-8")
    command = [gdb, "-nx", "-q", "-batch", "-x", str(script_path), "--args", str(path), *(args or [])]
    result = _run_process(command, timeout=timeout)
    cap = settings.max_output_chars
    stdout = result["stdout_bytes"][:cap].decode("utf-8", "replace")
    stderr = result["stderr_bytes"][:cap].decode("utf-8", "replace")
    record = {
        "ok": result["exit_code"] == 0 and not result["timed_out"],
        "binary": str(path),
        "script": str(script_path),
        "breakpoints": normalized,
        "exit_code": result["exit_code"],
        "timed_out": result["timed_out"],
        "duration_ms": result["duration_ms"],
        "stdout": stdout,
        "stderr": stderr,
        "output": (stdout + "\n" + stderr)[:cap],
    }
    (directory / f"trace_{stamp}.json").write_text(
        json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return record


_GHIDRA_SCRIPT = r'''
import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.address.*;
import java.util.*;
public class DecompileSelected extends GhidraScript {
  private void emit(Function f, DecompInterface ifc, Set<Long> emitted) {
    if (f == null || f.isThunk()) return;
    long off = f.getEntryPoint().getOffset();
    if (!emitted.add(off)) return;
    DecompileResults result = ifc.decompileFunction(f, 60, monitor);
    println("===== FUNC " + f.getName() + " @ " + f.getEntryPoint() + " =====");
    if (result.decompileCompleted()) {
      println(result.getDecompiledFunction().getC());
    } else {
      println("DECOMPILE_FAILED " + result.getErrorMessage());
    }
  }
  public void run() throws Exception {
    String[] scriptArgs = getScriptArgs();
    String selection = scriptArgs.length > 0 ? scriptArgs[0].trim() : "ALL";
    Set<String> wantedNames = new HashSet<>();
    Set<Long> wantedAddrs = new HashSet<>();
    boolean all = selection.isEmpty() || selection.equalsIgnoreCase("ALL");
    if (!all) {
      for (String part : selection.split(",")) {
        String s = part.trim();
        if (s.isEmpty()) continue;
        String norm = s.toLowerCase();
        if (norm.startsWith("0x")) norm = norm.substring(2);
        if (norm.matches("[0-9a-f]+")) {
          try { wantedAddrs.add(Long.parseUnsignedLong(norm, 16)); } catch (Exception e) {}
        } else {
          wantedNames.add(s.toLowerCase());
        }
      }
    }
    DecompInterface ifc = new DecompInterface();
    ifc.openProgram(currentProgram);
    FunctionManager fm = currentProgram.getFunctionManager();
    AddressFactory af = currentProgram.getAddressFactory();
    Set<Long> emitted = new HashSet<>();
    int count = 0;
    if (all) {
      for (Function f : fm.getFunctions(true)) {
        emit(f, ifc, emitted);
        count++;
        if (count >= 200) break;
      }
    } else {
      for (Long addrLong : wantedAddrs) {
        Address a = af.getDefaultAddressSpace().getAddress(addrLong);
        Function f = fm.getFunctionAt(a);
        if (f == null) {
          try {
            disassemble(a);
            f = createFunction(a, "FUN_explicit_" + Long.toHexString(addrLong));
          } catch (Exception e) {
            f = null;
          }
        }
        if (f != null) { emit(f, ifc, emitted); count++; }
      }
      if (!wantedNames.isEmpty()) {
        for (Function f : fm.getFunctions(true)) {
          if (f.isThunk()) continue;
          if (!wantedNames.contains(f.getName().toLowerCase())) continue;
          emit(f, ifc, emitted);
          count++;
          if (count >= 200) break;
        }
      }
    }
    if (count == 0) println("NO_FUNCTIONS_SELECTED");
  }
}
'''


def _find_analyze_headless(settings: Settings) -> str:
    candidates = [
        os.environ.get("GHIDRA_HEADLESS", ""),
        shutil.which("analyzeHeadless") or "",
    ]
    ghidra_home = os.environ.get("GHIDRA_HOME", "")
    if ghidra_home:
        candidates.append(str(Path(ghidra_home) / "support" / "analyzeHeadless"))
    candidates.extend([
        "/root/ghidra/support/analyzeHeadless",
        "/opt/ghidra/support/analyzeHeadless",
        "/usr/local/ghidra/support/analyzeHeadless",
    ])
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return str(Path(candidate))
    return ""


def decompile(
    settings: Settings,
    challenge: dict | None,
    *,
    binary: str = "",
    relative_path: str = "",
    functions: list[str] | None = None,
    addresses: list[str] | None = None,
    timeout: float = 180.0,
    engine: str = "auto",
) -> dict[str, Any]:
    path = resolve_binary(settings, challenge, binary=binary, relative_path=relative_path)
    selection = ",".join([*(functions or []), *(addresses or [])]) or "ALL"
    if engine in ("auto", "ghidra"):
        headless = _find_analyze_headless(settings)
        if headless:
            # Ghidra rejects project paths containing hidden path elements
            # (for example ~/.cache), so use a clean temp directory.
            project_dir = Path(tempfile.mkdtemp(prefix="ctf-ghidra-"))
            script_dir = project_dir / "scripts"
            script_dir.mkdir(parents=True, exist_ok=True)
            (script_dir / "DecompileSelected.java").write_text(_GHIDRA_SCRIPT, encoding="utf-8")
            command = [
                headless,
                str(project_dir),
                "ctf_probe",
                "-import",
                str(path),
                "-scriptPath",
                str(script_dir),
                "-postScript",
                "DecompileSelected.java",
                selection,
                "-deleteProject",
            ]
            result = _run_process(command, timeout=timeout)
            text = (result["stdout_bytes"] + b"\n" + result["stderr_bytes"]).decode("utf-8", "replace")
            shutil.rmtree(project_dir, ignore_errors=True)
            functions_out = _parse_ghidra_output(text)
            if functions_out:
                return {
                    "ok": True,
                    "engine": "ghidra",
                    "binary": str(path),
                    "selection": selection,
                    "functions": functions_out,
                    "raw": text[-20000:],
                    "duration_ms": result["duration_ms"],
                }
            if engine == "ghidra":
                return {
                    "ok": False,
                    "engine": "ghidra",
                    "error": "Ghidra produced no decompiled functions",
                    "raw": text[-4000:],
                }
    rizin = shutil.which("rizin") or shutil.which("radare2")
    if rizin:
        if functions or addresses:
            commands = ";".join(f"pdf @ {item}" for item in (addresses or functions or []))
        else:
            commands = "afl;pdf @ main"
        result = _run_process(
            [rizin, "-e", "scr.color=0", "-A", "-q", "-c", commands, str(path)],
            timeout=timeout,
        )
        text = (result["stdout_bytes"] + b"\n" + result["stderr_bytes"]).decode("utf-8", "replace")
        return {
            "ok": result["exit_code"] == 0,
            "engine": "rizin",
            "binary": str(path),
            "disassembly": text[:settings.max_output_chars],
            "truncated": len(text) > settings.max_output_chars,
            "duration_ms": result["duration_ms"],
        }
    result = _run_process(["objdump", "-d", "-Mintel", str(path)], timeout=timeout)
    text = (result["stdout_bytes"] + b"\n" + result["stderr_bytes"]).decode("utf-8", "replace")
    return {
        "ok": result["exit_code"] == 0,
        "engine": "objdump",
        "binary": str(path),
        "disassembly": text[:settings.max_output_chars],
        "truncated": len(text) > settings.max_output_chars,
        "duration_ms": result["duration_ms"],
    }


def vm_triage(
    settings: Settings,
    challenge: dict | None,
    *,
    binary: str = "",
    relative_path: str = "",
    max_functions: int = 120,
) -> dict[str, Any]:
    """Heuristically locate a custom VM: dispatch loop, handlers, bytecode.

    This is a lead generator, not a proof.  It looks for indirect-jump
    dispatchers and long low-byte blobs in read-only data, then returns a
    Python emulator skeleton to fill in.
    """
    path = resolve_binary(settings, challenge, binary=binary, relative_path=relative_path)
    rizin = shutil.which("rizin") or shutil.which("radare2")
    functions: list[dict[str, Any]] = []
    dispatch: list[dict[str, Any]] = []
    if rizin:
        result = _run_process(
            [rizin, "-e", "scr.color=0", "-A", "-q", "-c", "aflj", str(path)],
            timeout=90,
        )
        text = result["stdout_bytes"].decode("utf-8", "replace")
        try:
            loaded = json.loads(text[text.find("["):] if "[" in text else text)
            functions = loaded if isinstance(loaded, list) else []
        except json.JSONDecodeError:
            functions = []
        for func in functions[:max_functions]:
            offset = func.get("offset")
            if offset is None:
                continue
            detail = _run_process(
                [rizin, "-e", "scr.color=0", "-A", "-q", "-c", f"pdf @ {offset}", str(path)],
                timeout=60,
            )
            body = detail["stdout_bytes"].decode("utf-8", "replace")
            lowered = body.lower()
            tokens = [
                token for token in (
                    "notrack jmp", "jmp rax", "jmp rdx", "jmp rcx", "jmp rbx",
                    "jmp rsi", "jmp rdi", "call rax", "switch", "jump table",
                )
                if token in lowered
            ]
            if tokens:
                dispatch.append(
                    {
                        "function": func.get("name") or hex(offset),
                        "offset": hex(offset),
                        "size": func.get("size"),
                        "indirect_tokens": tokens,
                    }
                )
    else:
        body = _objdump_disassembly(path)
        for token in ("jmp rax", "jmp rdx", "jmp rcx", "notrack jmp"):
            if token in body.lower():
                dispatch.append({"function": "objdump", "offset": "", "indirect_tokens": [token]})

    bytecode: list[dict[str, Any]] = []
    try:
        data = path.read_bytes()
    except OSError:
        data = b""
    if data:
        run_start = 0
        run_len = 0
        for index, byte in enumerate(data + b"\xff"):
            if byte < 0x20:
                if run_len == 0:
                    run_start = index
                run_len += 1
            else:
                if run_len >= 128:
                    chunk = data[run_start : run_start + run_len]
                    zeros = chunk.count(0)
                    if zeros / len(chunk) < 0.9:
                        bytecode.append(
                            {
                                "file_offset": run_start,
                                "length": run_len,
                                "zero_ratio": round(zeros / len(chunk), 3),
                                "preview_hex": chunk[:64].hex(),
                            }
                        )
                run_len = 0
        bytecode = sorted(bytecode, key=lambda item: item["length"], reverse=True)[:10]

    suspected = bool(dispatch) or any(item["length"] >= 256 for item in bytecode)
    skeleton = (
        "# Custom VM emulator skeleton (fill from the dispatcher/handlers)\n"
        "state = [0, 0, 0, 0]  # 16-byte input as four 32-bit words\n"
        "program = []  # decoded (opcode, operands) list\n"
        "for pc, (op, args) in enumerate(program):\n"
        "    if op == 'add': state[args.dst] = (state[args.dst] + args.imm) & 0xffffffff\n"
        "    elif op == 'xor': state[args.dst] ^= args.imm\n"
        "    elif op == 'rol': state[args.dst] = rol(state[args.dst], args.imm)\n"
        "    elif op == 'swap': state[args.a], state[args.b] = state[args.b], state[args.a]\n"
        "    # ... map every handler, including conditional skip / block repeat\n"
        "# Then invert the finalizer and walk the trace backward with arx_invert.\n"
    )
    return {
        "ok": True,
        "binary": str(path),
        "suspected_vm": suspected,
        "functions_scanned": len(functions),
        "dispatch_candidates": dispatch[:20],
        "bytecode_candidates": bytecode,
        "next_actions": [
            "decompile_headless the dispatch candidates",
            "map each handler to an invertible primitive",
            "decode the bytecode/program and build the emulator",
            "invert the finalizer and enumerate state-dependent branch decisions",
            "verify the recovered input with local_oracle",
        ],
        "emulator_skeleton": skeleton,
    }


def _parse_ghidra_output(text: str) -> list[dict[str, str]]:
    output: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    buffer: list[str] = []
    for raw in text.splitlines():
        line = re.sub(r"^.*?DecompileSelected\.java>\s?", "", raw)
        line = re.sub(r"\s*\(GhidraScript\)\s*$", "", line)
        match = re.match(r"^===== FUNC (.+) @ (.+) =====$", line.strip())
        if match:
            if current is not None:
                current["code"] = "\n".join(buffer).strip()
                output.append(current)
            current = {"name": match.group(1), "address": match.group(2)}
            buffer = []
            continue
        if current is not None:
            if re.match(r"^(INFO|WARN|ERROR)\s{1,}", line):
                current["code"] = "\n".join(buffer).strip()
                output.append(current)
                current = None
                break
            buffer.append(line)
    if current is not None:
        current["code"] = "\n".join(buffer).strip()
        output.append(current)
    return [item for item in output if item.get("code")]
