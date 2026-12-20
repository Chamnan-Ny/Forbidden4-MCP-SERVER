"""Miscellaneous decoders, esolangs, and structured-data review."""

from __future__ import annotations

import base64
import binascii
import codecs
import gzip
import html
import json
import re
import urllib.parse

from ..flags import (
    BASE64_TOKEN_RE,
    FALSE_PREFIXES,
    compile_flag_regexes,
    decode_text,
    find_flags,
)
from .base import TechniqueContext, register, text_sources


def _brainfuck(source: str, max_steps: int = 2_000_000, max_output: int = 200_000) -> str:
    code = [char for char in source if char in "><+-.,[]"]
    if not code:
        return ""
    stack: list[int] = []
    jumps: dict[int, int] = {}
    for index, char in enumerate(code):
        if char == "[":
            stack.append(index)
        elif char == "]":
            if not stack:
                raise ValueError("unmatched ]")
            start = stack.pop()
            jumps[start] = index
            jumps[index] = start
    if stack:
        raise ValueError("unmatched [")
    tape = [0] * 30_000
    pointer = 0
    instruction = 0
    output: list[str] = []
    steps = 0
    while instruction < len(code) and steps < max_steps:
        char = code[instruction]
        if char == ">":
            pointer = (pointer + 1) % len(tape)
        elif char == "<":
            pointer = (pointer - 1) % len(tape)
        elif char == "+":
            tape[pointer] = (tape[pointer] + 1) % 256
        elif char == "-":
            tape[pointer] = (tape[pointer] - 1) % 256
        elif char == ".":
            output.append(chr(tape[pointer]))
        elif char == ",":
            tape[pointer] = 0
        elif char == "[" and tape[pointer] == 0:
            instruction = jumps[instruction]
        elif char == "]" and tape[pointer] != 0:
            instruction = jumps[instruction]
        instruction += 1
        steps += 1
        if len(output) >= max_output:
            break
    return "".join(output)


def _to_brainfuck_ook(source: str) -> str:
    tokens = re.findall(r"[A-Za-z]+|[.!?]", source)
    mapping = {
        "Ook.": "+", "Ook?": "-", "Ook!": ".", "Ook!!": ",",
        ".Ook": ">", "?Ook": "<", "!Ook": "[", "!!Ook": "]",
    }
    return "".join(mapping.get(token, "") for token in tokens)


@register(
    id="misc.encodings",
    title="Broad encoding sweep",
    categories=["misc", "crypto", "web", "all"],
    priority=86,
    cost=1,
    always=True,
    description="Base85/Base64/Base32/Base58/hex/binary/decimal/URL/HTML/Morse decoding and rescans.",
)
def misc_encodings(ctx: TechniqueContext):
    candidates = []
    outputs = []
    for source, text in text_sources(ctx)[:6]:
        sample = text[:50_000]
        variants: list[tuple[str, str]] = []
        compact = "".join(sample.split())
        for name, decoder in (
            ("base64", lambda value: base64.b64decode(value + "=" * ((4 - len(value) % 4) % 4)).decode("latin-1")),
            ("base32", lambda value: base64.b32decode(value.upper() + "=" * ((8 - len(value) % 8) % 8)).decode("latin-1")),
            ("base85", lambda value: base64.b85decode(value).decode("latin-1")),
            ("base64url", lambda value: base64.urlsafe_b64decode(value + "=" * ((4 - len(value) % 4) % 4)).decode("latin-1")),
            ("hex", lambda value: bytes.fromhex(value).decode("latin-1")),
            ("url", urllib.parse.unquote),
            ("html", html.unescape),
            ("rot13", lambda value: codecs.decode(value, "rot_13")),
        ):
            try:
                if name in ("base64", "base32", "base85", "base64url", "hex"):
                    if len(compact) < 8:
                        continue
                    decoded = decoder(compact)
                else:
                    decoded = decoder(sample)
            except (ValueError, binascii.Error, UnicodeDecodeError, TypeError):
                continue
            if decoded and decoded != sample:
                variants.append((name, decoded))
        decimal = re.findall(r"\b(?:1[0-2][0-9]|[3-9][0-9]|12[0-6])\b", sample[:5000])
        if len(decimal) >= 8:
            try:
                variants.append(("decimal", "".join(chr(int(item)) for item in decimal[:5000])))
            except ValueError:
                pass
        binary = "".join(re.findall(r"[01]+", sample[:20_000]))
        if len(binary) >= 16 and len(binary) % 8 == 0:
            variants.append(("binary", "".join(chr(int(binary[i:i + 8], 2)) for i in range(0, len(binary), 8))))
        for method, value in variants:
            candidates.extend(ctx.scan_text(value, f"misc:{source}:{method}"))
            for item in decode_text(value[:20_000], depth=1)[:10]:
                candidates.extend(ctx.scan_text(item["value"], f"misc:{source}:{method}:{item['chain']}"))
            outputs.append({"source": source, "method": method, "preview": value[:1000]})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "misc.encodings",
        status="ok" if outputs else "no_signal",
        summary=f"Swept encodings; {len(unique)} candidate(s).",
        output={"variants": outputs[:50]},
        candidates=list(unique.values()),
    )


@register(
    id="misc.split_flag_assembly",
    title="Split flag reassembly across comments and encodings",
    categories=["misc", "web", "forensics", "crypto", "all"],
    priority=96,
    cost=1,
    description=(
        "Combine partial flag prefixes (for example in HTML/JS comments) with "
        "base64/hex-decoded or raw suffixes found in the same artifact."
    ),
)
def misc_split_flag_assembly(ctx: TechniqueContext):
    import tarfile
    import zipfile

    patterns = compile_flag_regexes(ctx.flag_regex, ctx.extra_flag_patterns)

    def matches(value: str) -> bool:
        return any(pattern.fullmatch(value) for pattern in patterns)

    sources: list[tuple[str, str]] = []
    seen_sources: set[str] = set()

    def add_source(label: str, text: str) -> None:
        if not text or len(text) > 4 * 1024 * 1024 or label in seen_sources:
            return
        # Skip mostly-binary blobs; decoded printable payloads are gathered
        # separately.
        sample = text[:4000]
        control = sum(
            1 for char in sample
            if (ord(char) < 32 and char not in "\r\n\t") or 127 <= ord(char) <= 159
        )
        if sample and control / len(sample) > 0.15:
            return
        seen_sources.add(label)
        sources.append((label, text))

    for source, text in text_sources(ctx)[:10]:
        if source == "description":
            continue
        add_source(source, text)
    for attachment in ctx.all_files()[:20]:
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        try:
            if zipfile.is_zipfile(path):
                with zipfile.ZipFile(path) as archive:
                    for info in archive.infolist()[:100]:
                        if info.is_dir() or info.file_size > 1024 * 1024:
                            continue
                        try:
                            member = archive.read(info)
                        except (KeyError, RuntimeError, zipfile.BadZipFile):
                            continue
                        add_source(
                            f"{attachment.get('name')}!{info.filename}",
                            member.decode("utf-8", errors="replace"),
                        )
            elif tarfile.is_tarfile(path):
                with tarfile.open(path, "r:*") as archive:
                    for member in archive.getmembers()[:100]:
                        if not member.isfile() or member.size > 1024 * 1024:
                            continue
                        handle = archive.extractfile(member)
                        if handle is None:
                            continue
                        with handle:
                            add_source(
                                f"{attachment.get('name')}!{member.name}",
                                handle.read().decode("utf-8", errors="replace"),
                            )
        except (OSError, tarfile.TarError, zipfile.BadZipFile):
            continue

    head_re = re.compile(
        r"(?<![A-Za-z0-9_])([A-Za-z][A-Za-z0-9_]{1,30})\{([^}\r\n]{1,400})"
    )
    tail_re = re.compile(
        r"([A-Za-z0-9_!@#$%^&*()\-+=:;,.?/\\\[\]<>|~]{4,300})\}"
    )
    candidates: list[dict] = []
    pairs: list[dict] = []
    for source, text in sources:
        heads: list[dict] = []
        for match in head_re.finditer(text):
            prefix, raw_content = match.group(1), match.group(2)
            # A complete flag matches the regex directly and is handled by the
            # normal scanners; only incomplete heads belong here.
            if match.end() < len(text) and text[match.end()] == "}":
                continue
            if prefix.lower() in FALSE_PREFIXES:
                continue
            content = re.split(r"-->|</|[<>\"'\s]|//|/\*|\*/", raw_content, 1)[0]
            content = content.rstrip("-").strip()
            if len(content) < 2:
                continue
            heads.append({
                "prefix": prefix,
                "content": content,
                "source": source,
                "offset": match.start(),
            })
        if not heads:
            continue
        suffixes: list[tuple[str, str]] = []
        for match in BASE64_TOKEN_RE.finditer(text):
            token = match.group(0)
            for label, raw in (("b64", token), ("b64url", token)):
                try:
                    if label == "b64url":
                        decoded = base64.urlsafe_b64decode(
                            raw + "=" * (-len(raw) % 4)
                        ).decode("utf-8", errors="ignore")
                    else:
                        decoded = base64.b64decode(
                            raw + "=" * (-len(raw) % 4), validate=False
                        ).decode("utf-8", errors="ignore")
                except (ValueError, binascii.Error):
                    continue
                cleaned = decoded.strip()
                if (
                    "}" in cleaned
                    and "{" not in cleaned
                    and len(cleaned) <= 300
                    and sum(char.isprintable() for char in cleaned) / max(1, len(cleaned)) >= 0.8
                ):
                    suffixes.append((f"base64:{token[:24]}", cleaned))
        for match in re.finditer(r"\b[0-9A-Fa-f]{16,512}\b", text):
            token = match.group(0)
            if len(token) % 2:
                continue
            try:
                decoded = bytes.fromhex(token).decode("utf-8", errors="ignore").strip()
            except ValueError:
                continue
            if "}" in decoded and "{" not in decoded and len(decoded) <= 300:
                suffixes.append((f"hex:{token[:24]}", decoded))
        for match in tail_re.finditer(text):
            value = match.group(1)
            if "{" not in value and not value.startswith(("http", "function")):
                suffixes.append((f"raw:{value[:24]}", value + "}"))
        for head in heads:
            for label, suffix in suffixes[:400]:
                cleaned_suffix = suffix.lstrip("{").strip()
                if not cleaned_suffix:
                    continue
                candidate = f"{head['prefix']}{{{head['content']}{cleaned_suffix}"
                if not matches(candidate):
                    continue
                if any(item["value"] == candidate for item in candidates):
                    continue
                found = ctx.scan_text(
                    candidate,
                    f"split-flag:{head['source']}+{label}",
                    decode=False,
                )
                for item in found:
                    candidates.append(item)
                pairs.append({
                    "value": candidate,
                    "prefix": f"{head['prefix']}{{{head['content']}",
                    "suffix_source": label,
                    "source": head["source"],
                })
                if len(pairs) >= 20:
                    break
            if len(pairs) >= 20:
                break
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "misc.split_flag_assembly",
        status="ok" if pairs else "no_signal",
        summary=(
            f"Assembled {len(unique)} split-flag candidate(s) from "
            f"{len(sources)} artifact text source(s)."
            if pairs
            else f"No split-flag candidates across {len(sources)} artifact source(s)."
        ),
        output={"pairs": pairs[:20], "sources": len(sources)},
        candidates=list(unique.values()),
    )


@register(
    id="misc.esolang",
    title="Esoteric language execution",
    categories=["misc"],
    priority=74,
    cost=2,
    description="Interpret Brainfuck/Ook with a step limit and scan the output for flags.",
)
def misc_esolang(ctx: TechniqueContext):
    candidates = []
    runs = []
    for source, text in text_sources(ctx)[:5]:
        candidates_source = text
        programs = [("brainfuck", text)]
        if re.search(r"\bOok[.!?]", text):
            try:
                programs.append(("ook", _to_brainfuck_ook(text)))
            except Exception:
                pass
        for label, program in programs:
            try:
                output = _brainfuck(program[:200_000])
            except ValueError as exc:
                runs.append({"source": source, "language": label, "error": str(exc)})
                continue
            if output:
                candidates.extend(ctx.scan_text(output, f"esolang:{source}:{label}"))
                runs.append({"source": source, "language": label, "output": output[:5000]})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "misc.esolang",
        status="ok" if runs else "no_signal",
        summary=f"Interpreted {len(runs)} candidate program(s); {len(unique)} candidate(s).",
        output={"runs": runs[:20]},
        candidates=list(unique.values()),
    )


@register(
    id="misc.json_secrets",
    title="Structured data secret review",
    categories=["misc", "web", "forensics"],
    priority=68,
    cost=1,
    description="Recursively inspect JSON/YAML-like values for flags, tokens, and credentials.",
)
def misc_json_secrets(ctx: TechniqueContext):
    candidates = []
    reports = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file() or path.suffix.lower() not in {".json", ".jsonl", ".yaml", ".yml", ".env", ".ini"}:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")[: 8 * 1024 * 1024]
        candidates.extend(ctx.scan_text(text, f"json:{attachment['name']}"))
        found = []

        def walk(value, path_parts=()):
            if isinstance(value, dict):
                for key, item in value.items():
                    walk(item, (*path_parts, str(key)))
            elif isinstance(value, list):
                for index, item in enumerate(value[:200]):
                    walk(item, (*path_parts, str(index)))
            elif isinstance(value, str):
                lowered = ".".join(path_parts).lower()
                if any(word in lowered for word in ("flag", "token", "secret", "password", "key", "admin")):
                    found.append({"path": ".".join(path_parts), "value": value[:2000]})
                    candidates.extend(ctx.scan_text(value, f"json:{attachment['name']}:{'.'.join(path_parts)}"))

        try:
            walk(json.loads(text))
        except json.JSONDecodeError:
            for line in text.splitlines():
                if "=" in line and any(word in line.lower() for word in ("flag", "token", "secret", "password")):
                    found.append({"line": line[:500]})
        reports.append({"file": attachment["name"], "sensitive": found[:100]})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "misc.json_secrets",
        status="ok" if reports else "no_signal",
        summary=f"Reviewed {len(reports)} structured file(s).",
        output={"files": reports},
        candidates=list(unique.values()),
    )


@register(
    id="misc.archive_metadata",
    title="Compression metadata review",
    categories=["misc", "forensics"],
    priority=62,
    cost=1,
    description="Review archive comments, filenames, and timestamps for clues.",
)
def misc_archive_metadata(ctx: TechniqueContext):
    reports = []
    candidates = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        if path.suffix.lower() in {".zip", ".tar", ".gz", ".tgz"}:
            listing = ctx.run_command(["zipinfo", "-v", str(path)], timeout=30) if path.suffix.lower() == ".zip" else {}
            text = listing.get("stdout", "") if listing else ""
            if text:
                candidates.extend(ctx.scan_text(text, f"archive-meta:{attachment['name']}"))
                reports.append({"file": attachment["name"], "metadata": text[:10_000]})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "misc.archive_metadata",
        status="ok" if reports else "no_signal",
        summary=f"Reviewed {len(reports)} archive(s)." if reports else "No zip archive metadata.",
        output={"archives": reports},
        candidates=list(unique.values()),
    )
