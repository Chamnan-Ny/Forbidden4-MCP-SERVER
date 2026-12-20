"""Challenge workspaces, evidence-safe file import, and archive extraction."""

from __future__ import annotations

import gzip
import hashlib
import os
import re
import shutil
import subprocess
import tarfile
import zipfile
from pathlib import Path
from typing import Iterable

from .config import Settings
from .db import Database
from .flags import file_entropy, strings_from_bytes

MAX_ARCHIVE_MEMBERS = 500
MAX_ARCHIVE_BYTES = 512 * 1024 * 1024

SIGNATURES: list[tuple[bytes, str, str]] = [
    (b"\x89PNG\r\n\x1a\n", "image/png", "image"),
    (b"\xff\xd8\xff", "image/jpeg", "image"),
    (b"GIF87a", "image/gif", "image"),
    (b"GIF89a", "image/gif", "image"),
    (b"BM", "image/bmp", "image"),
    (b"RIFF", "riff", "audio"),
    (b"PK\x03\x04", "application/zip", "archive"),
    (b"PK\x05\x06", "application/zip", "archive"),
    (b"\x1f\x8b", "application/gzip", "archive"),
    (b"BZh", "application/x-bzip2", "archive"),
    (b"7z\xbc\xaf\x27\x1c", "application/x-7z-compressed", "archive"),
    (b"Rar!\x1a\x07", "application/vnd.rar", "archive"),
    (b"%PDF-", "application/pdf", "document"),
    (b"\x7fELF", "application/x-elf", "elf"),
    (b"MZ", "application/x-dosexec", "pe"),
    (b"\xca\xfe\xba\xbe", "application/java-vm", "java"),
    (b"\xd4\xc3\xb2\xa1", "application/vnd.tcpdump.pcap", "pcap"),
    (b"\xa1\xb2\xc3\xd4", "application/vnd.tcpdump.pcap", "pcap"),
    (b"\x0a\x0d\x0d\x0a", "application/pcapng", "pcap"),
    (b"SQLite format 3\x00", "application/vnd.sqlite3", "database"),
    (b"\x50\x4b\x03\x04", "application/zip", "archive"),
]


def slugify(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return (slug or "challenge")[:48]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def detect_kind(path: Path, head: bytes) -> tuple[str, str]:
    for signature, mime, kind in SIGNATURES:
        if head.startswith(signature):
            if signature == b"RIFF" and head[8:12] == b"WAVE":
                return "audio/wav", "audio"
            return mime, kind
    suffix = path.suffix.lower()
    text_ext = {
        ".txt", ".md", ".py", ".js", ".php", ".json", ".xml", ".html", ".htm",
        ".c", ".cpp", ".h", ".java", ".rb", ".go", ".rs", ".sh", ".log", ".csv",
        ".yaml", ".yml", ".toml", ".ini", ".conf", ".sql",
    }
    if suffix in text_ext:
        return "text/plain", "text"
    if suffix in {".pcap", ".pcapng", ".cap"}:
        return "application/vnd.tcpdump.pcap", "pcap"
    if suffix in {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp"}:
        return "image/unknown", "image"
    if suffix in {".wav", ".mp3", ".flac", ".ogg"}:
        return "audio/unknown", "audio"
    try:
        head.decode("utf-8")
        if all(byte in b"\t\n\r" or 32 <= byte < 127 for byte in head[:4096]):
            return "text/plain", "text"
    except UnicodeDecodeError:
        pass
    return "application/octet-stream", "binary"


def file_report(path: Path, *, max_strings: int = 120, max_bytes: int = 64 * 1024 * 1024) -> dict:
    size = path.stat().st_size
    with path.open("rb") as handle:
        head = handle.read(4096)
        data = handle.read(min(max_bytes, max(0, size - 4096)))
    full_head = head + data[: max(0, 8192 - len(head))]
    mime, kind = detect_kind(path, full_head)
    strings = strings_from_bytes(full_head[: 4 * 1024 * 1024], limit=max_strings)
    embedded = find_embedded_signatures(full_head[: 16 * 1024 * 1024])
    archive = archive_listing(path) if kind == "archive" else None
    return {
        "name": path.name,
        "path": str(path),
        "size": size,
        "sha256": sha256_file(path),
        "mime": mime,
        "kind": kind,
        "entropy": file_entropy(full_head),
        "strings": strings,
        "embedded_signatures": embedded,
        "archive": archive,
    }


def find_embedded_signatures(data: bytes) -> list[dict]:
    signatures = [
        (b"\x89PNG\r\n\x1a\n", "PNG"),
        (b"\xff\xd8\xff\xe0", "JPEG/JFIF"),
        (b"\xff\xd8\xff\xe1", "JPEG/EXIF"),
        (b"%PDF-", "PDF"),
        (b"PK\x03\x04", "ZIP"),
        (b"\x7fELF", "ELF"),
        (b"SQLite format 3", "SQLite"),
        (b"-----BEGIN", "PEM"),
        (b"RIFF", "RIFF"),
    ]
    found: list[dict] = []
    for signature, name in signatures:
        start = 0
        while len(found) < 30:
            offset = data.find(signature, start)
            if offset < 0:
                break
            found.append({"type": name, "offset": offset})
            start = offset + 1
    return found[:30]


def archive_listing(path: Path) -> dict | None:
    try:
        if zipfile.is_zipfile(path):
            with zipfile.ZipFile(path) as archive:
                return {
                    "format": "zip",
                    "entries": [
                        {"name": info.filename, "size": info.file_size}
                        for info in archive.infolist()[:200]
                    ],
                }
    except (OSError, zipfile.BadZipFile):
        pass
    try:
        with tarfile.open(path, mode="r:*") as archive:
            return {
                "format": "tar",
                "entries": [
                    {"name": member.name, "size": member.size}
                    for member in archive.getmembers()[:200]
                ],
            }
    except (OSError, tarfile.TarError):
        pass
    return None


def validate_import_path(path: Path, settings: Settings) -> Path:
    resolved = path.expanduser().resolve()
    if not resolved.is_file():
        raise ValueError(f"not a regular file: {path}")
    if resolved.stat().st_size > settings.max_file_mb * 1024 * 1024:
        raise ValueError(f"file exceeds max_file_mb: {resolved.name}")
    for root in settings.import_root_paths:
        try:
            resolved.relative_to(root)
            return resolved
        except ValueError:
            continue
    allowed = ", ".join(str(root) for root in settings.import_root_paths)
    raise ValueError(f"file is outside allowed import roots ({allowed}): {resolved}")


def create_workspace(settings: Settings, db: Database, *, challenge_id: str, name: str) -> Path:
    directory = settings.challenges_dir / f"{slugify(name)}-{challenge_id}"
    (directory / "attachments").mkdir(parents=True, exist_ok=True)
    (directory / "extracted").mkdir(parents=True, exist_ok=True)
    (directory / "evidence").mkdir(parents=True, exist_ok=True)
    return directory


def import_attachments(
    settings: Settings,
    db: Database,
    challenge_id: str,
    workspace: Path,
    files: Iterable[str],
) -> list[dict]:
    attachment_dir = workspace / "attachments"
    attachment_dir.mkdir(parents=True, exist_ok=True)
    imported: list[dict] = []
    for raw in files:
        raw = str(raw).strip()
        if not raw:
            continue
        source = validate_import_path(Path(raw), settings)
        destination = attachment_dir / source.name
        if destination.exists():
            stem = destination.stem
            suffix = destination.suffix
            index = 1
            while destination.exists():
                destination = attachment_dir / f"{stem}-{index}{suffix}"
                index += 1
        shutil.copy2(source, destination)
        digest = sha256_file(destination)
        with destination.open("rb") as handle:
            head = handle.read(4096)
        mime, kind = detect_kind(destination, head)
        record = db.add_attachment(
            challenge_id,
            name=destination.name,
            stored_path=str(destination.relative_to(workspace)),
            sha256=digest,
            size=destination.stat().st_size,
            kind=kind,
        )
        record["mime"] = mime
        imported.append(record)
    return imported


def _copy_bounded(source, target: Path, *, max_bytes: int) -> int:
    """Copy a stream to ``target`` while enforcing a hard byte budget.

    The declared size in a zip/tar header is attacker-controlled, so the limit
    is applied to the bytes actually written rather than trusted metadata.
    Raises ``ValueError`` when the stream would exceed ``max_bytes``; the
    partially written file is removed so a bomb cannot be left on disk.
    """
    written = 0
    try:
        with target.open("wb") as out:
            while True:
                chunk = source.read(1024 * 1024)
                if not chunk:
                    break
                written += len(chunk)
                if written > max_bytes:
                    raise ValueError(
                        f"archive expands beyond the {max_bytes} byte limit: {target.name}"
                    )
                out.write(chunk)
    except Exception:
        target.unlink(missing_ok=True)
        raise
    return written


def safe_extract(path: Path, destination: Path, *, max_members: int = MAX_ARCHIVE_MEMBERS) -> list[Path]:
    """Extract an archive without traversal or unbounded expansion."""
    destination.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    total = 0

    def target_for(name: str) -> Path | None:
        cleaned = Path(name)
        if cleaned.is_absolute() or ".." in cleaned.parts:
            return None
        target = (destination / cleaned).resolve()
        try:
            target.relative_to(destination.resolve())
        except ValueError:
            return None
        return target

    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            for info in archive.infolist()[:max_members]:
                if info.is_dir() or info.file_size > 128 * 1024 * 1024:
                    continue
                total += info.file_size
                if total > MAX_ARCHIVE_BYTES:
                    raise ValueError(
                        f"archive expands beyond the {MAX_ARCHIVE_BYTES} byte limit: "
                        f"{path.name}"
                    )
                target = target_for(info.filename)
                if target is None:
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(info) as source:
                    _copy_bounded(source, target, max_bytes=MAX_ARCHIVE_BYTES)
                written.append(target)
        return written

    try:
        with path.open("rb") as handle:
            magic = handle.read(2)
    except OSError:
        magic = b""
    if magic == b"\x1f\x8b" and not tarfile.is_tarfile(path):
        target = destination / (path.stem or "gunzip")
        with gzip.open(path, "rb") as source:
            _copy_bounded(source, target, max_bytes=MAX_ARCHIVE_BYTES)
        written.append(target)
        return written

    try:
        with tarfile.open(path, mode="r:*") as archive:
            for member in archive.getmembers()[:max_members]:
                if not member.isfile() or member.size > 128 * 1024 * 1024:
                    continue
                total += member.size
                if total > MAX_ARCHIVE_BYTES:
                    raise ValueError(
                        f"archive expands beyond the {MAX_ARCHIVE_BYTES} byte limit: "
                        f"{path.name}"
                    )
                target = target_for(member.name)
                if target is None:
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                source = archive.extractfile(member)
                if source is None:
                    continue
                with source:
                    _copy_bounded(source, target, max_bytes=MAX_ARCHIVE_BYTES)
                written.append(target)
    except (tarfile.TarError, OSError):
        pass
    return written


def optional_file_command(path: Path) -> str:
    """Use libmagic's ``file`` only for local evidence, never for execution."""
    command = shutil.which("file")
    if not command:
        return ""
    try:
        result = subprocess.run(
            [command, "-b", "--", str(path)],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        return result.stdout.strip()[:500]
    except (OSError, subprocess.SubprocessError):
        return ""


def load_challenge(db: Database, challenge_id: str) -> dict:
    record = db.get_challenge(challenge_id)
    if not record:
        raise ValueError(f"challenge not found: {challenge_id}")
    return record


def relative_attachment_path(workspace: Path, attachment: dict) -> Path:
    path = Path(attachment["stored_path"])
    if path.is_absolute():
        return path
    return workspace / path


def resolve_attachment(challenge: dict, relative_path: str) -> Path:
    """Resolve a user-supplied attachment path inside the challenge workspace."""
    workspace = Path(challenge["workspace"]).expanduser().resolve()
    raw = Path(str(relative_path or "").strip())
    if not str(raw) or raw.is_absolute() or ".." in raw.parts:
        raise ValueError("relative_path must stay inside the challenge workspace")
    candidates = [workspace / raw, workspace / "attachments" / raw, workspace / "extracted" / raw]
    for candidate in candidates:
        resolved = candidate.resolve()
        try:
            resolved.relative_to(workspace)
        except ValueError:
            continue
        if resolved.is_file():
            return resolved
    raise ValueError(f"attachment not found: {relative_path}")
