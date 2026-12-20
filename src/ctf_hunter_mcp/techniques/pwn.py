"""Binary exploitation triage: mitigations, cyclic patterns, and sandboxed smoke run."""

from __future__ import annotations

import re
import shutil
import struct
import subprocess
from pathlib import Path

from ..flags import strings_from_bytes
from .base import TechniqueContext, register

PT_GNU_STACK = 0x6474E551
PT_GNU_RELRO = 0x6474E552
DT_BIND_NOW = 24
DT_FLAGS = 30
DT_FLAGS_1 = 0x6FFFFFFB
DF_BIND_NOW = 0x8
DF_1_NOW = 0x1


def _unpack(fmt: str, data: bytes, offset: int):
    size = struct.calcsize(fmt)
    if offset < 0 or offset + size > len(data):
        raise ValueError("truncated ELF")
    return struct.unpack_from(fmt, data, offset)


def elf_mitigations(data: bytes) -> dict:
    if data[:4] != b"\x7fELF" or len(data) < 52:
        return {"elf": False}
    elf_class = data[4]
    endian = "<" if data[5] == 1 else ">"
    is_64 = elf_class == 2
    e_type, e_machine = _unpack(f"{endian}HH", data, 16)
    if is_64:
        e_entry, e_phoff, _shoff, _flags, _ehsize, e_phentsize, e_phnum = _unpack(
            f"{endian}QQQIHHH", data, 24
        )
    else:
        e_entry, e_phoff, _shoff, _flags, _ehsize, e_phentsize, e_phnum = _unpack(
            f"{endian}IIIIHHH", data, 24
        )
    phdrs = []
    for index in range(min(e_phnum, 128)):
        offset = e_phoff + index * e_phentsize
        try:
            if is_64:
                p_type, p_flags, p_offset, _vaddr, _paddr, p_filesz, _memsz, _align = _unpack(
                    f"{endian}IIQQQQQQ", data, offset
                )
            else:
                p_type, p_offset, _vaddr, _paddr, p_filesz, _memsz, p_flags, _align = _unpack(
                    f"{endian}IIIIIIII", data, offset
                )
        except ValueError:
            continue
        phdrs.append({"type": p_type, "flags": p_flags, "offset": p_offset, "filesz": p_filesz})
    stack = next((item for item in phdrs if item["type"] == PT_GNU_STACK), None)
    relro = next((item for item in phdrs if item["type"] == PT_GNU_RELRO), None)
    nx = bool(stack and not (stack["flags"] & 0x1))
    pie = e_type == 3
    bind_now = False
    dynamic = next((item for item in phdrs if item["type"] == 2), None)
    if dynamic:
        offset = dynamic["offset"]
        end = offset + dynamic["filesz"]
        step = 16 if is_64 else 8
        fmt = f"{endian}qQ" if is_64 else f"{endian}iI"
        while offset + step <= min(end, len(data)):
            try:
                tag, value = _unpack(fmt, data, offset)
            except ValueError:
                break
            if tag == 0:
                break
            if tag == DT_BIND_NOW or (tag == DT_FLAGS and value & DF_BIND_NOW) or (
                tag == DT_FLAGS_1 and value & DF_1_NOW
            ):
                bind_now = True
            offset += step
    return {
        "elf": True,
        "class": "64-bit" if is_64 else "32-bit",
        "endian": "little" if endian == "<" else "big",
        "machine": hex(e_machine),
        "type": {1: "relocatable", 2: "executable", 3: "PIE/shared", 4: "core"}.get(e_type, hex(e_type)),
        "entry": hex(e_entry),
        "nx": nx,
        "pie": pie,
        "relro": "full" if relro and bind_now else ("partial" if relro else "none"),
        "canary": b"__stack_chk_fail" in data,
        "fortify": b"__chk" in data or b"_chk_fail" in data,
        "stripped": b".symtab" not in data,
        "rpath": bool(re.search(rb"/(?:usr/)?lib", data[: 8 * 1024 * 1024])),
    }


def cyclic_pattern(length: int = 128, alphabet: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ") -> str:
    """Generate a de Bruijn sequence over the chosen alphabet."""
    k = len(alphabet)
    a = [0] * (k * 4)
    sequence: list[str] = []

    def db(t: int, p: int) -> None:
        if t > 3:
            if 3 % p == 0:
                sequence.extend(alphabet[a[j]] for j in range(1, p + 1))
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, k):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return "".join(sequence)[:length]


@register(
    id="pwn.checksec",
    title="ELF mitigation analysis",
    categories=["pwn", "reverse"],
    priority=92,
    cost=1,
    description="Compute NX, PIE, RELRO, canary, and FORTIFY from ELF headers and dynamic tags.",
)
def pwn_checksec(ctx: TechniqueContext):
    binaries = []
    for attachment in ctx.attachments:
        path = ctx.attachment_path(attachment)
        if path.is_file() and path.read_bytes()[:4] == b"\x7fELF":
            binaries.append((attachment, path))
    if not binaries:
        return ctx.result("pwn.checksec", status="no_signal", summary="No ELF attachments.")
    results = []
    candidates = []
    for attachment, path in binaries:
        data = path.read_bytes()
        mitigations = elf_mitigations(data)
        mitigations["file"] = attachment["name"]
        mitigations["symbols"] = [
            item for item in strings_from_bytes(data, limit=1000)
            if any(word in item.lower() for word in ("flag", "win", "system", "/bin/sh", "gets", "scanf", "strcpy"))
        ][:100]
        results.append(mitigations)
        candidates.extend(ctx.scan_text("\n".join(mitigations["symbols"]), f"pwn:{attachment['name']}:symbols"))
        ctx.add_finding("mitigations", attachment["name"], f"attachment:{attachment['name']}",
                        confidence=0.9, metadata=mitigations)
    return ctx.result(
        "pwn.checksec",
        summary=f"Analyzed mitigations for {len(results)} ELF(s).",
        output={"binaries": results},
        candidates=candidates,
        external_handoff={
            "mcp": "hexstrike / gdb / pwntools",
            "reason": "exploit development and offset discovery",
            "next_actions": ["find crash offset", "identify win function or ROP chain", "build and test payload locally first"],
        },
    )


@register(
    id="pwn.cyclic_markers",
    title="Cyclic offset preparation",
    categories=["pwn"],
    priority=60,
    cost=1,
    description="Generate de Bruijn patterns and scan binary strings for crash offset clues.",
)
def pwn_cyclic_markers(ctx: TechniqueContext):
    pattern = cyclic_pattern(256)
    artifact = ctx.save_artifact("cyclic-256.txt", pattern.encode())
    clues = []
    for attachment in ctx.attachments:
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        text = path.read_bytes()[: 4 * 1024 * 1024].decode("latin-1", errors="ignore")
        for marker in re.findall(r"[A-Za-z]{8,}", text):
            offset = pattern.find(marker)
            if 0 <= offset < 256:
                clues.append({"file": attachment["name"], "marker": marker, "offset": offset})
    return ctx.result(
        "pwn.cyclic_markers",
        summary=f"Generated cyclic pattern; {len(clues)} offset clue(s).",
        output={"pattern_preview": pattern, "artifact": str(artifact), "offset_clues": clues[:20]},
        external_handoff={"tool": "gdb", "reason": "confirm offset against the real crash"},
    )


@register(
    id="pwn.sandbox_smoke",
    title="Sandboxed binary smoke run",
    categories=["pwn", "reverse", "misc"],
    priority=46,
    cost=4,
    requires_execution=True,
    description="Run the binary once in Docker with no network and capture banners/flag output.",
)
def pwn_sandbox_smoke(ctx: TechniqueContext):
    if not ctx.budget.get("allow_execution"):
        return ctx.result("pwn.sandbox_smoke", status="skipped",
                          summary="Binary execution is disabled for this run.",
                          external_handoff={"tool": "docker", "reason": "sandboxed execution requires allow_execution=true"})
    if not shutil.which("docker"):
        return ctx.result("pwn.sandbox_smoke", status="skipped", summary="Docker is not installed.")
    binaries = []
    for attachment in ctx.attachments:
        path = ctx.attachment_path(attachment)
        if not path.is_file() or not path.is_relative_to(ctx.workspace):
            continue
        if path.read_bytes()[:4] == b"\x7fELF":
            binaries.append((attachment, path))
    if not binaries:
        return ctx.result("pwn.sandbox_smoke", status="no_signal", summary="No executable ELF in the workspace.")
    results = []
    candidates = []
    for attachment, path in binaries[:3]:
        try:
            image_check = subprocess.run(
                ["docker", "image", "inspect", ctx.settings.docker_image],
                capture_output=True, timeout=20, check=False,
            )
        except (OSError, subprocess.SubprocessError):
            image_check = None
        if image_check is None or image_check.returncode != 0:
            return ctx.result(
                "pwn.sandbox_smoke", status="skipped",
                summary=f"Docker image {ctx.settings.docker_image} is not available.",
                external_handoff={"tool": "docker", "reason": "build the ctf sandbox image first"},
            )
        relative = path.relative_to(ctx.workspace)
        command = [
            "docker", "run", "--rm", "-i", "--network", "none",
            "--memory", f"{ctx.settings.docker_memory_mb}m",
            "--cpus", str(ctx.settings.docker_cpus),
            "--pids-limit", "128", "--read-only",
            "--tmpfs", "/tmp:rw,noexec,nosuid,size=64m",
            "--security-opt", "no-new-privileges",
            "-v", f"{ctx.workspace}:/work:ro", "-w", "/work",
            ctx.settings.docker_image, f"/work/{relative}",
        ]
        try:
            proc = subprocess.run(
                command, input=b"", capture_output=True,
                timeout=ctx.settings.docker_timeout_seconds, check=False,
            )
            stdout = proc.stdout[: ctx.settings.max_output_chars].decode("utf-8", errors="replace")
            stderr = proc.stderr[:20_000].decode("utf-8", errors="replace")
            candidates.extend(ctx.scan_text(stdout + "\n" + stderr, f"run:{attachment['name']}"))
            results.append({
                "file": attachment["name"], "returncode": proc.returncode,
                "stdout": stdout[:20_000], "stderr": stderr[:5000],
            })
        except subprocess.TimeoutExpired as exc:
            results.append({"file": attachment["name"], "timeout": True,
                            "stdout": (exc.stdout or b"").decode("utf-8", errors="replace")[:5000]})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "pwn.sandbox_smoke",
        summary=f"Ran {len(results)} binary/binaries in the sandbox; {len(unique)} candidate(s).",
        output={"runs": results},
        candidates=list(unique.values()),
    )
