"""Reconnaissance and artifact-triage techniques."""

from __future__ import annotations

import json
import shutil
import zipfile
from pathlib import Path

from ..flags import strings_from_bytes
from ..workspace import (
    archive_listing,
    detect_kind,
    file_report,
    find_embedded_signatures,
    safe_extract,
)
from .base import TechniqueContext, register


@register(
    id="triage.files",
    title="Inventory every attachment",
    categories=["all"],
    priority=100,
    cost=1,
    always=True,
    description="Hashes, MIME type, entropy, strings, embedded signatures, and archive listing.",
)
def triage_files(ctx: TechniqueContext):
    reports = []
    candidates = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        report = file_report(path)
        report["attachment"] = attachment["name"]
        report["file_command"] = ""
        command = shutil.which("file")
        if command:
            result = ctx.run_command(["file", "-b", str(path)], timeout=15)
            report["file_command"] = result.get("stdout", "").strip()[:500]
        ctx.add_finding(
            "file",
            attachment["name"],
            f"attachment:{attachment['name']}",
            confidence=0.8,
            metadata=report,
        )
        candidates.extend(ctx.scan_path(path, f"attachment:{attachment['name']}"))
        reports.append(
            {
                "name": attachment["name"],
                "size": report["size"],
                "sha256": report["sha256"],
                "mime": report["mime"],
                "kind": report["kind"],
                "entropy": report["entropy"],
                "file": report["file_command"],
                "embedded_signatures": report["embedded_signatures"][:5],
                "archive_entries": len((report.get("archive") or {}).get("entries", [])),
            }
        )
    return ctx.result(
        "triage.files",
        summary=f"Inventoried {len(reports)} file(s).",
        output={"files": reports},
        candidates=candidates,
    )


@register(
    id="scan.raw",
    title="Scan raw bytes for flags",
    categories=["all"],
    priority=98,
    cost=1,
    always=True,
    description="Search raw bytes, UTF-16 strings, and encoded substrings.",
)
def scan_raw(ctx: TechniqueContext):
    candidates = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if path.is_file():
            candidates.extend(ctx.scan_path(path, f"attachment:{attachment['name']}"))
    return ctx.result(
        "scan.raw",
        summary=f"Raw scan produced {len({c['value'] for c in candidates})} candidate(s).",
        output={"candidates": candidates[:50]},
        candidates=candidates,
    )


@register(
    id="scan.strings",
    title="Extract and triage printable strings",
    categories=["all"],
    priority=96,
    cost=1,
    always=True,
    description="Extract ASCII/UTF-16 strings and search for flags plus useful clues.",
)
def scan_strings(ctx: TechniqueContext):
    candidates = []
    all_clues = {}
    total = 0
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        data = path.read_bytes()[: min(ctx.settings.max_analysis_mb * 1024 * 1024, 64 * 1024 * 1024)]
        strings = strings_from_bytes(data, min_length=4, limit=2000)
        total += len(strings)
        text = "\n".join(strings)
        candidates.extend(ctx.scan_text(text, f"strings:{attachment['name']}"))
        if strings:
            ctx.add_finding(
                "strings",
                attachment["name"],
                f"strings:{attachment['name']}",
                confidence=0.6,
                metadata={"count": len(strings), "sample": strings[:80]},
            )
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "scan.strings",
        summary=f"Extracted {total} strings; {len(unique)} flag candidate(s).",
        output={"candidate_count": len(unique), "candidates": list(unique.values())[:30]},
        candidates=candidates,
    )


@register(
    id="archive.extract",
    title="Safely unpack nested archives",
    categories=["misc", "forensics", "stego", "all"],
    priority=88,
    cost=2,
    always=True,
    description="Extract ZIP/TAR/GZIP into the workspace, then scan every member.",
)
def archive_extract(ctx: TechniqueContext):
    derived: list[str] = []
    candidates = []
    outputs = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        is_archive = zipfile.is_zipfile(path) or path.suffix.lower() in {".gz", ".tar", ".tgz", ".bz2", ".xz"}
        if not is_archive:
            continue
        destination = ctx.workspace / "extracted" / f"{path.stem}-{attachment.get('sha256', '')[:8]}"
        written = safe_extract(path, destination)
        for item in written:
            derived.append(str(item))
            candidates.extend(ctx.scan_path(item, f"archive:{attachment['name']}!{item.name}"))
        outputs.append({"archive": attachment["name"], "extracted": [str(p) for p in written][:100]})
        ctx.add_finding(
            "archive",
            attachment["name"],
            f"attachment:{attachment['name']}",
            confidence=0.8,
            metadata={"entries": [p.name for p in written][:100]},
        )
    return ctx.result(
        "archive.extract",
        status="ok" if outputs else "no_signal",
        summary=f"Extracted {len(derived)} archive member(s)." if derived else "No supported archives.",
        output={"archives": outputs},
        candidates=candidates,
        derived_files=derived,
    )


@register(
    id="carve.signatures",
    title="Carve embedded and appended data",
    categories=["forensics", "stego", "misc", "all"],
    priority=84,
    cost=2,
    always=True,
    description="Find embedded images/documents and data appended after image/PDF end markers.",
)
def carve_signatures(ctx: TechniqueContext):
    derived: list[str] = []
    candidates = []
    details = []
    endings = [b"IEND\xaeB`\x82", b"\xff\xd9", b"%%EOF", b"PK\x05\x06"]
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        data = path.read_bytes()[: ctx.settings.max_analysis_mb * 1024 * 1024]
        signatures = find_embedded_signatures(data)
        for signature in signatures:
            if len(derived) >= 20:
                break
            offset = signature["offset"]
            if offset <= 0:
                continue
            tail = data[offset:]
            if len(tail) < 32:
                continue
            artifact = ctx.save_artifact(f"{path.stem}-{signature['type'].lower()}-{offset}.bin", tail)
            derived.append(str(artifact))
            candidates.extend(ctx.scan_path(artifact, f"carved:{attachment['name']}@{offset}"))
            details.append({"file": attachment["name"], "type": signature["type"], "offset": offset, "bytes": len(tail)})
        # Appended data after a recognized file ending is a common stego trick.
        for ending in endings:
            end = data.rfind(ending)
            if 0 <= end < len(data) - 16:
                tail = data[end + len(ending) :]
                if tail.strip(b"\x00\r\n \t"):
                    artifact = ctx.save_artifact(f"{path.stem}-appended-{end}.bin", tail)
                    derived.append(str(artifact))
                    candidates.extend(ctx.scan_path(artifact, f"appended:{attachment['name']}@{end}"))
                    details.append({"file": attachment["name"], "type": "appended", "offset": end, "bytes": len(tail)})
                break
    return ctx.result(
        "carve.signatures",
        status="ok" if details else "no_signal",
        summary=f"Carved {len(details)} embedded/appended region(s)." if details else "No embedded regions.",
        output={"regions": details},
        candidates=candidates,
        derived_files=derived,
    )


@register(
    id="metadata.exif",
    title="Read EXIF and document metadata",
    categories=["forensics", "stego", "osint", "all"],
    priority=80,
    cost=1,
    description="Use exiftool when available and treat author/comment fields as investigation leads.",
)
def metadata_exif(ctx: TechniqueContext):
    if not shutil.which("exiftool"):
        return ctx.result(
            "metadata.exif",
            status="skipped",
            summary="exiftool is not installed.",
            external_handoff={"tool": "exiftool", "reason": "metadata inspection"},
        )
    candidates = []
    metadata = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file() or path.stat().st_size > ctx.settings.max_file_mb * 1024 * 1024:
            continue
        result = ctx.run_command(
            ["exiftool", "-j", "-a", "-G1", "-s", str(path)],
            timeout=30,
        )
        text = result.get("stdout", "")
        if not text:
            continue
        candidates.extend(ctx.scan_text(text, f"exif:{attachment['name']}"))
        try:
            parsed = json.loads(text)
            if isinstance(parsed, list) and parsed:
                record = parsed[0]
                metadata.append({"file": attachment["name"], "tags": {k: str(v)[:500] for k, v in record.items()}})
                for key, value in record.items():
                    if any(word in key.lower() for word in ("author", "artist", "comment", "description", "user", "software")):
                        ctx.add_clue("metadata", f"{key}={value}", f"exif:{attachment['name']}")
        except json.JSONDecodeError:
            pass
    return ctx.result(
        "metadata.exif",
        status="ok" if metadata else "no_signal",
        summary=f"Read metadata from {len(metadata)} file(s)." if metadata else "No metadata.",
        output={"metadata": metadata[:20]},
        candidates=candidates,
    )


@register(
    id="carve.binwalk",
    title="Binwalk embedded-file recovery",
    categories=["forensics", "stego", "misc"],
    priority=70,
    cost=3,
    description="Use binwalk extraction on non-trivial artifacts when it is installed.",
)
def carve_binwalk(ctx: TechniqueContext):
    if not shutil.which("binwalk"):
        return ctx.result("carve.binwalk", status="skipped", summary="binwalk is not installed.")
    derived = []
    candidates = []
    details = []
    for attachment in ctx.all_files()[:5]:
        path = ctx.attachment_path(attachment)
        if not path.is_file() or path.stat().st_size > 200 * 1024 * 1024:
            continue
        destination = ctx.workspace / "extracted" / f"binwalk-{path.stem}"
        destination.mkdir(parents=True, exist_ok=True)
        result = ctx.run_command(
            ["binwalk", "--run-as=root", "-e", f"--directory={destination}", str(path)],
            timeout=120,
            writable_paths=[destination],
        )
        text = result.get("stdout", "") + "\n" + result.get("stderr", "")
        candidates.extend(ctx.scan_text(text, f"binwalk:{attachment['name']}"))
        for item in destination.rglob("*"):
            if item.is_file() and item.stat().st_size < 128 * 1024 * 1024:
                derived.append(str(item))
                candidates.extend(ctx.scan_path(item, f"binwalk:{attachment['name']}!{item.name}"))
        details.append({"file": attachment["name"], "returncode": result.get("returncode"), "extracted": len(derived)})
    return ctx.result(
        "carve.binwalk",
        status="ok" if derived else "no_signal",
        summary=f"Binwalk extracted {len(derived)} file(s)." if derived else "Binwalk found nothing extractable.",
        output={"runs": details},
        candidates=candidates,
        derived_files=derived,
    )
