"""Static reverse-engineering techniques and external-MCP handoffs."""

from __future__ import annotations

import dis
import marshal
import re
import struct
import types
from pathlib import Path
from typing import Any

from ..flags import strings_from_bytes
from .base import TechniqueContext, register


def _executables(ctx: TechniqueContext) -> list[tuple[dict, Path]]:
    items = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        try:
            head = path.read_bytes()[:4]
        except OSError:
            continue
        if head in (b"\x7fELF", b"MZ") or path.suffix.lower() in {".elf", ".exe", ".dll", ".so", ".bin", ".out"}:
            items.append((attachment, path))
    return items


@register(
    id="reverse.static",
    title="ELF/PE static triage",
    categories=["reverse", "pwn"],
    priority=90,
    cost=2,
    description="Headers, symbols, strings, imports, and suspicious comparison functions.",
)
def reverse_static(ctx: TechniqueContext):
    files = _executables(ctx)
    if not files:
        return ctx.result("reverse.static", status="no_signal", summary="No executable attachments.")
    candidates = []
    reports = []
    for attachment, path in files:
        report: dict = {"file": attachment["name"], "sha256": attachment.get("sha256", "")}
        header = ctx.run_command(["file", "-b", str(path)], timeout=15)
        report["file"] = header.get("stdout", "").strip()
        strings = strings_from_bytes(path.read_bytes()[: min(ctx.settings.max_analysis_mb * 1024 * 1024, 64 * 1024 * 1024)], limit=2000)
        report["strings"] = strings[:200]
        candidates.extend(ctx.scan_text("\n".join(strings), f"reverse:{attachment['name']}:strings"))
        if path.read_bytes()[:4] == b"\x7fELF":
            elf = ctx.run_command(["readelf", "-h", "-l", "-S", "-s", str(path)], timeout=60)
            report["readelf"] = elf.get("stdout", "")[:30_000]
            candidates.extend(ctx.scan_text(report["readelf"], f"reverse:{attachment['name']}:readelf"))
            suspicious = [
                line for line in report["readelf"].splitlines()
                if any(word in line.lower() for word in ("flag", "win", "check", "secret", "verify", "correct", "password"))
            ]
            report["suspicious_symbols"] = suspicious[:100]
        else:
            objdump = ctx.run_command(["objdump", "-x", str(path)], timeout=60)
            report["objdump"] = objdump.get("stdout", "")[:30_000]
            candidates.extend(ctx.scan_text(report["objdump"], f"reverse:{attachment['name']}:objdump"))
        # A packer is a strong signal to hand off rather than guess.
        packed = any(word in "\n".join(strings).lower() for word in ("upx!", "pyinstaller", "packed", "themida", "vmprotect"))
        report["packed_hint"] = packed
        ctx.add_finding("binary", attachment["name"], f"attachment:{attachment['name']}",
                        confidence=0.8, metadata={k: v for k, v in report.items() if k != "strings"})
        reports.append(report)
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "reverse.static",
        summary=f"Static-triaged {len(reports)} executable(s); {len(unique)} candidate(s).",
        output={"binaries": reports},
        candidates=list(unique.values()),
        external_handoff={
            "mcp": "ghidra-mcp",
            "reason": "decompile suspicious functions and trace the input check",
            "files": [item["name"] for item, _ in files],
        },
    )


@register(
    id="reverse.python",
    title="Python source/bytecode inspection",
    categories=["reverse", "misc"],
    priority=80,
    cost=1,
    description="Inspect .py source and .pyc constants/bytecode for encoded flags and logic.",
)
def reverse_python(ctx: TechniqueContext):
    candidates = []
    reports = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix == ".py":
            text = path.read_text(encoding="utf-8", errors="replace")
            candidates.extend(ctx.scan_text(text, f"python:{attachment['name']}"))
            # Common "reversed string" and char-code constructions.
            literals = re.findall(r"['\"]([^'\"]{4,300})['\"]", text)
            for literal in literals:
                for value, method in (
                    (literal[::-1], "reversed"),
                    ("".join(chr(int(code)) for code in re.findall(r"\d+", literal)[:200]) if re.search(r"\d{2,}", literal) else "", "charcode"),
                ):
                    if value:
                        candidates.extend(ctx.scan_text(value, f"python:{attachment['name']}:{method}"))
            reports.append({"file": attachment["name"], "lines": len(text.splitlines()),
                            "suspicious": [line.strip() for line in text.splitlines()
                                           if any(word in line.lower() for word in ("flag", "chr(", "reverse", "base64", "xor"))][:100]})
        elif suffix == ".pyc":
            raw = path.read_bytes()
            for offset in (16, 12, 8):
                try:
                    code = marshal.loads(raw[offset:])
                except (EOFError, ValueError, TypeError):
                    continue
                if isinstance(code, types.CodeType):
                    constants = [str(item) for item in code.co_consts if isinstance(item, (str, bytes, int))]
                    text = "\n".join(constants)
                    candidates.extend(ctx.scan_text(text, f"pyc:{attachment['name']}"))
                    reports.append({"file": attachment["name"], "header_offset": offset,
                                    "constants": constants[:100], "disassembly": dis.Bytecode(code).dis()[:10_000]})
                    break
    if not reports:
        return ctx.result("reverse.python", status="no_signal", summary="No Python source/bytecode.")
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "reverse.python",
        summary=f"Inspected {len(reports)} Python artifact(s); {len(unique)} candidate(s).",
        output={"artifacts": reports[:10]},
        candidates=list(unique.values()),
    )


@register(
    id="reverse.stack_vm",
    title="Stack-machine bytecode extraction and symbolic solving",
    categories=["reverse", "pwn"],
    priority=94,
    cost=2,
    description=(
        "Locate stack-machine bytecode embedded in ELF sections, disassemble "
        "PUSH/XOR/ADD/CHECK instructions, and solve input constraints with Z3."
    ),
)
def reverse_stack_vm(ctx: TechniqueContext):
    from ..flags import find_flags

    try:
        from z3 import BitVec, BitVecVal, Solver, sat
    except Exception:  # noqa: BLE001
        return ctx.result(
            "reverse.stack_vm",
            status="skipped",
            summary="z3 is unavailable for symbolic stack-machine solving.",
        )

    op_lengths = {1: 2, 2: 2, 3: 1, 4: 1, 5: 2, 6: 1}

    def elf_sections(data: bytes) -> list[dict]:
        if data[:4] != b"\x7fELF" or len(data) < 52:
            return []
        endian = "<" if data[5] == 1 else ">"
        is_64 = data[4] == 2
        sections: list[dict] = []
        try:
            if is_64:
                shoff = struct.unpack_from(f"{endian}Q", data, 0x28)[0]
                shentsize, shnum, shstrndx = struct.unpack_from(f"{endian}HHH", data, 0x3A)
                fmt = f"{endian}IIQQQQIIQQ"
            else:
                shoff = struct.unpack_from(f"{endian}I", data, 0x20)[0]
                shentsize, shnum, shstrndx = struct.unpack_from(f"{endian}HHH", data, 0x2E)
                fmt = f"{endian}IIIIIIIIII"
            headers = []
            for index in range(min(shnum, 256)):
                offset = shoff + index * shentsize
                if offset + struct.calcsize(fmt) > len(data):
                    break
                headers.append(struct.unpack_from(fmt, data, offset))
            if not headers or shstrndx >= len(headers):
                return []
            strtab = headers[shstrndx]
            names = data[strtab[4]:strtab[4] + strtab[5]]
            for header in headers:
                name_offset = header[0]
                if name_offset >= len(names):
                    continue
                name = names[name_offset:].split(b"\x00", 1)[0].decode("latin-1", errors="ignore")
                sections.append({
                    "name": name,
                    "addr": header[3],
                    "offset": header[4],
                    "size": header[5],
                })
        except (struct.error, ValueError):
            return []
        return sections

    def parse_candidates(blob: bytes) -> list[dict]:
        found: list[dict] = []
        limit = len(blob)
        for start in range(max(0, limit - 4)):
            if blob[start] != 1:
                continue
            pointer = start
            instructions: list[tuple[int, int | None]] = []
            checks = 0
            has_success = False
            while pointer < limit and len(instructions) < 4096:
                opcode = blob[pointer]
                if opcode not in op_lengths:
                    break
                size = op_lengths[opcode]
                if pointer + size > limit:
                    break
                arg = blob[pointer + 1] if size == 2 else None
                instructions.append((opcode, arg))
                pointer += size
                if opcode == 5:
                    checks += 1
                if opcode == 6:
                    has_success = True
                    break
            if has_success and checks >= 2 and len(instructions) >= 5:
                found.append({
                    "start": start,
                    "end": pointer,
                    "instructions": instructions,
                    "checks": checks,
                })
        found.sort(key=lambda item: (item["checks"], len(item["instructions"])), reverse=True)
        return found

    def solve_instructions(instructions: list[tuple[int, int | None]]) -> tuple[str, int]:
        max_input = -1
        for opcode, arg in instructions:
            if opcode == 1 and arg is not None:
                max_input = max(max_input, int(arg))
        if max_input < 0 or max_input > 512:
            raise ValueError("stack-machine input index out of range")
        inputs = [BitVec(f"vm_in_{index}", 8) for index in range(max_input + 1)]
        stack: list[Any] = []  # z3 expressions
        constraints: list[Any] = []
        for opcode, arg in instructions:
            if opcode == 1:
                stack.append(inputs[int(arg or 0)])
            elif opcode == 2:
                stack.append(BitVecVal(int(arg or 0) & 0xFF, 8))
            elif opcode in (3, 4):
                if len(stack) < 2:
                    raise ValueError("stack underflow")
                right = stack.pop()
                left = stack.pop()
                stack.append(left ^ right if opcode == 3 else left + right)
            elif opcode == 5:
                if not stack:
                    raise ValueError("stack underflow at CHECK")
                constraints.append(stack.pop() == BitVecVal(int(arg or 0) & 0xFF, 8))
            elif opcode == 6:
                break
        if not constraints:
            raise ValueError("no constraints found")
        solver = Solver()
        solver.add(constraints)
        if solver.check() != sat:
            raise ValueError("constraints are unsatisfiable")
        model = solver.model()
        values = []
        for variable in inputs:
            evaluated = model.eval(variable, model_completion=True).as_long() & 0xFF
            values.append(evaluated)
        return bytes(values).decode("latin-1", errors="ignore"), len(constraints)

    candidates: list[dict] = []
    reports: list[dict] = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        try:
            data = path.read_bytes()[: min(ctx.settings.max_analysis_mb * 1024 * 1024, 16 * 1024 * 1024)]
        except OSError:
            continue
        if data[:4] != b"\x7fELF":
            continue
        sections = elf_sections(data)
        blobs: list[tuple[str, bytes]] = []
        for section in sections:
            if section["name"] in {".rodata", ".data", ".text"} and section["size"] > 0:
                start = int(section["offset"])
                end = start + int(section["size"])
                if start < len(data) and end > start:
                    blobs.append((section["name"], data[start:min(end, len(data))]))
        if not blobs:
            blobs.append(("raw", data))
        best = None
        for section_name, blob in blobs:
            parsed = parse_candidates(blob)
            if parsed:
                candidate = parsed[0]
                if best is None or candidate["checks"] > best[0]["checks"]:
                    best = (candidate, section_name)
        if best is None:
            continue
        candidate, section_name = best
        try:
            solved_text, constraint_count = solve_instructions(candidate["instructions"])
        except ValueError as exc:
            reports.append({
                "file": attachment["name"],
                "section": section_name,
                "error": str(exc),
                "checks": candidate["checks"],
            })
            continue
        source = f"stack-vm:{attachment['name']}:{section_name}+0x{candidate['start']:x}"
        found = ctx.scan_text(solved_text, source, decode=False)
        if not found:
            for flagged in find_flags(
                solved_text, ctx.flag_regex, source, extra_patterns=ctx.extra_flag_patterns
            ):
                ctx.add_candidate(
                    flagged["value"],
                    source=source,
                    method="stack_vm_symbolic",
                    confidence=0.85,
                    evidence=[{"type": "artifact", "source": attachment["name"], "stack_vm": True}],
                )
                found.append(flagged)
        reports.append({
            "file": attachment["name"],
            "section": section_name,
            "bytecode_offset": candidate["start"],
            "bytecode_end": candidate["end"],
            "instructions": len(candidate["instructions"]),
            "checks": constraint_count,
            "solved": solved_text[:300],
            "preview_printable": sum(char.isprintable() for char in solved_text) / max(1, len(solved_text)),
        })
        ctx.add_finding(
            "stack_vm",
            solved_text[:300],
            source,
            confidence=0.88 if found else 0.6,
            metadata={
                "file": attachment["name"],
                "section": section_name,
                "checks": constraint_count,
                "instructions": len(candidate["instructions"]),
            },
        )
        candidates.extend(found)
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "reverse.stack_vm",
        status="ok" if reports else "no_signal",
        summary=f"Analyzed {len(reports)} stack-machine candidate(s); {len(unique)} candidate(s).",
        output={"candidates": reports[:10]},
        candidates=list(unique.values()),
    )


@register(
    id="reverse.transform_strings",
    title="String transform sweep",
    categories=["reverse", "crypto", "misc"],
    priority=70,
    cost=1,
    description="Reverse, ROT13, base64-decode, and XOR common strings found in a binary.",
)
def reverse_transform_strings(ctx: TechniqueContext):
    candidates = []
    samples = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file() or path.stat().st_size > 64 * 1024 * 1024:
            continue
        strings = strings_from_bytes(path.read_bytes()[: 8 * 1024 * 1024], limit=400)
        for value in strings:
            if len(value) < 6 or len(value) > 300:
                continue
            variants = [("reversed", value[::-1])]
            for shift in (13, 1, 3):
                import codecs

                if shift == 13:
                    variants.append(("rot13", codecs.decode(value, "rot_13")))
            for method, transformed in variants:
                if transformed == value:
                    continue
                found = ctx.scan_text(transformed, f"string-transform:{attachment['name']}:{method}")
                if found:
                    candidates.extend(found)
                    samples.append({"file": attachment["name"], "method": method, "input": value[:120], "candidates": found})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "reverse.transform_strings",
        status="ok" if samples else "no_signal",
        summary=f"Transformed strings; {len(unique)} candidate(s).",
        output={"hits": samples[:20]},
        candidates=list(unique.values()),
    )


@register(
    id="reverse.external_handoff",
    title="Route binary analysis to specialist MCPs",
    categories=["reverse", "pwn"],
    priority=40,
    cost=1,
    description="When static triage is insufficient, hand decompilation/dynamic analysis to Ghidra/IDA/x64dbg.",
)
def reverse_external_handoff(ctx: TechniqueContext):
    files = _executables(ctx)
    if not files:
        return ctx.result("reverse.external_handoff", status="no_signal", summary="No binary for handoff.")
    return ctx.result(
        "reverse.external_handoff",
        summary="Prepared specialist-MCP handoff for binary analysis.",
        output={
            "ghidra-mcp": "Open the binary with GhidraMCP, list functions, decompile main/check functions, and inspect xrefs.",
            "ida-pro-mcp": "If IDA Pro is installed, use the official Hex-Rays IDA MCP server; decompile the comparison path.",
            "x64dbg": "On a Windows analysis host, use x64dbg Automate MCP for breakpoints, registers, and memory.",
        },
        external_handoff={
            "mcp": "ghidra-mcp",
            "fallback_mcp": ["ida-pro-mcp", "x64dbg"],
            "reason": "Static strings/headers are not enough to recover the validation logic.",
            "files": [item["name"] for item, _ in files],
            "next_actions": [
                "list functions and find main/check/verify symbols",
                "decompile the function that references the success/failure strings",
                "record the exact comparison or transformation as a finding",
            ],
        },
    )
