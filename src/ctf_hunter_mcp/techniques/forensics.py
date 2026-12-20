"""Forensics techniques: packet captures, memory/disk artifacts, logs, git."""

from __future__ import annotations

import re
import shutil
import struct
from pathlib import Path

from ..flags import strings_from_bytes
from .base import TechniqueContext, register


PCAP_MAGICS = {
    b"\xd4\xc3\xb2\xa1": "<",
    b"\xa1\xb2\xc3\xd4": ">",
    b"\x4d\x3c\xb2\xa1": "<",
    b"\xa1\xb2\x3c\x4d": ">",
}


def _pure_pcap_strings(data: bytes) -> list[str]:
    """Fallback extractor when tshark is unavailable."""
    if len(data) < 24 or data[:4] not in PCAP_MAGICS:
        return strings_from_bytes(data[: 8 * 1024 * 1024], limit=1000)
    endian = PCAP_MAGICS[data[:4]]
    strings = strings_from_bytes(data, limit=2000)
    return strings


def _tshark(ctx: TechniqueContext, path: Path, args: list[str]) -> dict:
    writable: list[Path] = []
    for index, arg in enumerate(args):
        if arg == "--export-objects" and index + 1 < len(args) and "," in args[index + 1]:
            target = args[index + 1].split(",", 1)[1]
            if target.startswith("/"):
                writable.append(Path(target))
    return ctx.run_command(
        ["tshark", "-n", "-r", str(path), *args],
        timeout=120,
        writable_paths=writable,
    )


@register(
    id="forensics.pcap",
    title="Packet capture triage",
    categories=["forensics"],
    priority=95,
    cost=3,
    description="Protocol hierarchy, DNS/HTTP metadata, payloads, and exported objects via tshark.",
)
def forensics_pcap(ctx: TechniqueContext):
    pcap_files = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        with path.open("rb") as handle:
            head = handle.read(4)
        if head in PCAP_MAGICS or head == b"\x0a\x0d\x0d\x0a" or path.suffix.lower() in {".pcap", ".pcapng", ".cap"}:
            pcap_files.append((attachment, path))
    if not pcap_files:
        return ctx.result("forensics.pcap", status="no_signal", summary="No pcap/pcapng attachments.")
    if not shutil.which("tshark"):
        candidates = []
        notes = []
        for attachment, path in pcap_files:
            data = path.read_bytes()[: ctx.settings.max_analysis_mb * 1024 * 1024]
            strings = _pure_pcap_strings(data)
            candidates.extend(ctx.scan_text("\n".join(strings), f"pcap:{attachment['name']}:raw"))
            notes.append({"file": attachment["name"], "packets": None, "note": "tshark missing; raw string scan only"})
        return ctx.result(
            "forensics.pcap",
            summary="tshark missing; used raw pcap byte strings.",
            output={"captures": notes},
            candidates=candidates,
            external_handoff={"tool": "tshark", "reason": "full packet analysis"},
        )
    candidates = []
    captures = []
    for attachment, path in pcap_files:
        name = attachment["name"]
        capture: dict = {"file": name}
        hierarchy = _tshark(ctx, path, ["-q", "-z", "io,phs"])
        capture["protocol_hierarchy"] = hierarchy.get("stdout", "")[:5000]
        candidates.extend(ctx.scan_text(capture["protocol_hierarchy"], f"pcap:{name}:hierarchy"))
        dns = _tshark(ctx, path, ["-Y", "dns", "-T", "fields", "-e", "dns.qry.name", "-e", "dns.a"])
        capture["dns"] = dns.get("stdout", "")[:10_000]
        candidates.extend(ctx.scan_text(capture["dns"], f"pcap:{name}:dns"))
        http = _tshark(
            ctx, path,
            ["-Y", "http.request or http.response", "-T", "fields",
             "-e", "http.request.method", "-e", "http.host", "-e", "http.request.uri",
             "-e", "http.response.code", "-e", "http.user_agent", "-e", "http.server",
             "-e", "http.file_data"],
        )
        capture["http"] = http.get("stdout", "")[:20_000]
        candidates.extend(ctx.scan_text(capture["http"], f"pcap:{name}:http"))
        # Anything explicitly containing the word flag in a packet.
        flagged = _tshark(
            ctx, path,
            ["-Y", 'frame contains "flag" or frame contains "CTF" or frame contains "HTB"',
             "-T", "fields", "-e", "frame.number", "-e", "ip.src", "-e", "ip.dst",
             "-e", "tcp.payload", "-e", "udp.payload"],
        )
        capture["flag_packets"] = flagged.get("stdout", "")[:20_000]
        candidates.extend(ctx.scan_text(capture["flag_packets"], f"pcap:{name}:flag-packets"))
        # Export HTTP objects and scan them.
        export_dir = ctx.workspace / "extracted" / f"http-{path.stem}"
        export_dir.mkdir(parents=True, exist_ok=True)
        exported = _tshark(ctx, path, ["--export-objects", f"http,{export_dir}"])
        exported_files = [item for item in export_dir.rglob("*") if item.is_file()]
        capture["exported_objects"] = [item.name for item in exported_files][:100]
        for item in exported_files[:200]:
            if item.stat().st_size < 128 * 1024 * 1024:
                candidates.extend(ctx.scan_path(item, f"pcap:{name}!{item.name}"))
        capture["tshark_errors"] = exported.get("stderr", "")[:1000]
        captures.append(capture)
        ctx.add_finding("pcap", name, f"attachment:{name}", confidence=0.85,
                        metadata={k: v for k, v in capture.items() if k != "exported_objects"})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "forensics.pcap",
        summary=f"Parsed {len(captures)} capture(s); {len(unique)} candidate(s).",
        output={"captures": captures},
        candidates=list(unique.values()),
    )


@register(
    id="forensics.memory_strings",
    title="Memory/disk image string triage",
    categories=["forensics"],
    priority=82,
    cost=2,
    description="Extract strings, URLs, commands, and credentials from memory/disk images and hint at volatility.",
)
def forensics_memory(ctx: TechniqueContext):
    candidates = []
    details = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        name = attachment["name"].lower()
        kind = str(attachment.get("kind", "")).lower()
        is_memory = kind in {"binary", "data"} and (
            path.suffix.lower() in {".raw", ".mem", ".dmp", ".vmem"} or "memory" in name or "dump" in name
        )
        is_disk = path.suffix.lower() in {".dd", ".img", ".iso", ".vhd", ".vmdk", ".e01"}
        if not (is_memory or is_disk):
            continue
        data = path.read_bytes()[: min(ctx.settings.max_analysis_mb * 1024 * 1024, 512 * 1024 * 1024)]
        strings = strings_from_bytes(data, limit=4000)
        text = "\n".join(strings)
        candidates.extend(ctx.scan_text(text, f"memory:{attachment['name']}"))
        clues = []
        for line in strings:
            lowered = line.lower()
            if any(word in lowered for word in ("password", "passwd", "cmd.exe", "powershell", "http://", "https://", "ssh ", "wget ", "curl ")):
                clues.append(line[:500])
        details.append({"file": attachment["name"], "strings": len(strings), "suspicious": clues[:50]})
        ctx.add_finding("memory", attachment["name"], f"attachment:{attachment['name']}",
                        confidence=0.65, metadata={"suspicious": clues[:50], "string_count": len(strings)})
        if is_disk and shutil.which("fls"):
            listing = ctx.run_command(["fls", "-r", "-p", str(path)], timeout=120)
            candidates.extend(ctx.scan_text(listing.get("stdout", ""), f"disk:{attachment['name']}:fls"))
            details[-1]["fls"] = listing.get("stdout", "")[:10_000]
    return ctx.result(
        "forensics.memory_strings",
        status="ok" if details else "no_signal",
        summary=f"String-triaged {len(details)} memory/disk artifact(s)." if details else "No memory/disk images.",
        output={"artifacts": details[:10]},
        candidates=candidates,
        external_handoff={"tool": "volatility3", "reason": "structured memory analysis"} if details else None,
    )


@register(
    id="forensics.logs",
    title="Log and configuration analysis",
    categories=["forensics", "web"],
    priority=74,
    cost=1,
    description="Search logs for auth failures, web attacks, secrets, URLs, and flag-like tokens.",
)
def forensics_logs(ctx: TechniqueContext):
    logs = []
    candidates = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file() or path.stat().st_size > min(ctx.settings.max_analysis_mb * 1024 * 1024, 64 * 1024 * 1024):
            continue
        if path.suffix.lower() not in {".log", ".txt", ".json", ".csv", ".evtx", ".conf", ".ini", ".env"}:
            continue
        data = path.read_bytes()
        text = data.decode("utf-8", errors="replace")
        interesting = []
        for line in text.splitlines():
            lowered = line.lower()
            if any(word in lowered for word in (
                "fail", "denied", "unauthorized", "sql", "select ", "union ", "admin",
                "password", "token", "secret", "flag", "http", "cmd", "powershell",
            )):
                interesting.append(line[:1000])
        candidates.extend(ctx.scan_text("\n".join(interesting), f"logs:{attachment['name']}"))
        logs.append({"file": attachment["name"], "lines": len(text.splitlines()), "interesting": interesting[:100]})
        ctx.add_finding("log", attachment["name"], f"attachment:{attachment['name']}",
                        confidence=0.6, metadata={"interesting": interesting[:100]})
    return ctx.result(
        "forensics.logs",
        status="ok" if logs else "no_signal",
        summary=f"Analyzed {len(logs)} log/config file(s)." if logs else "No logs/configs.",
        output={"logs": logs[:10]},
        candidates=candidates,
    )


@register(
    id="forensics.git",
    title="Git history recovery",
    categories=["forensics", "misc"],
    priority=72,
    cost=2,
    description="Inspect .git repositories for deleted commits, blobs, secrets, and flags.",
)
def forensics_git(ctx: TechniqueContext):
    repos = []
    candidates = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        candidates_dirs = []
        if path.is_dir() and (path / ".git").is_dir():
            candidates_dirs.append(path)
        elif path.is_file() and path.suffix.lower() in {".zip", ".tar", ".gz"}:
            destination = ctx.workspace / "extracted" / f"git-{path.stem}"
            from ..workspace import safe_extract

            safe_extract(path, destination)
            for git_dir in destination.rglob(".git"):
                if git_dir.is_dir():
                    candidates_dirs.append(git_dir.parent)
        for repo in candidates_dirs[:3]:
            log = ctx.run_command(["git", "-C", str(repo), "log", "--all", "-p", "--stat"], timeout=120)
            text = log.get("stdout", "")[: ctx.settings.max_output_chars]
            candidates.extend(ctx.scan_text(text, f"git:{repo.name}"))
            repos.append({"repo": str(repo), "returncode": log.get("returncode"), "preview": text[:10_000]})
    if not repos:
        return ctx.result("forensics.git", status="no_signal", summary="No git repository found.")
    return ctx.result(
        "forensics.git",
        summary=f"Inspected {len(repos)} git repository/repositories.",
        output={"repos": repos},
        candidates=candidates,
    )
