"""PDF and Office document triage.

PDFs: metadata, extracted text, embedded files, image inventory, JavaScript and
URI markers. Office/ODF: XML text, external relationships, macros, and embedded
objects. Returns flags and previews without opening the document in a viewer.
"""

from __future__ import annotations

import logging
import re
import shutil
import subprocess
import zipfile
from pathlib import Path
from typing import Any

from .analyzer_sandbox import run_analyzer_command

LOG = logging.getLogger(__name__)
FLAG_RE = re.compile(r"[A-Za-z0-9_]{2,}\{[^}\r\n]{1,300}\}")
TAG_RE = re.compile(r"<[^>]+>")
URL_RE = re.compile(r"https?://[^\s\"'<>]+")
OFFICE_SUFFIXES = {".docx", ".xlsx", ".pptx", ".docm", ".xlsm", ".pptm", ".odt", ".ods", ".odp"}


def _run(
    command: list[str],
    timeout: float = 120.0,
    *,
    writable_paths: list[Path] | None = None,
) -> dict[str, Any]:
    result = run_analyzer_command(
        command,
        timeout=timeout,
        text=True,
        writable_paths=writable_paths or [],
    )
    return {
        "returncode": result["returncode"],
        "stdout": result["stdout"] or "",
        "stderr": result["stderr"] or "",
        "mode": result.get("mode", ""),
        "sandboxed": bool(result.get("sandboxed")),
        "timed_out": bool(result.get("timed_out")),
    }


def pdf_triage(path: Path, output_dir: Path, *, timeout: float = 120.0) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    info = _run(["pdfinfo", str(path)], timeout) if shutil.which("pdfinfo") else {"stdout": "", "stderr": ""}
    text = ""
    text_path = output_dir / f"{path.stem}.txt"
    if shutil.which("pdftotext"):
        extracted = _run(
            ["pdftotext", "-layout", str(path), str(text_path)],
            timeout,
            writable_paths=[output_dir],
        )
        if text_path.is_file():
            text = text_path.read_text(encoding="utf-8", errors="replace")
    strings = _run(["strings", "-a", str(path)], timeout)["stdout"]
    markers = []
    for marker in ("/JavaScript", "/JS", "/OpenAction", "/AA", "/Launch", "/URI", "/EmbeddedFile", "/RichMedia"):
        if marker in strings:
            markers.append(marker)
    attachments = []
    if shutil.which("pdfdetach"):
        listing = _run(["pdfdetach", "-list", str(path)], timeout)
        for line in listing["stdout"].splitlines():
            if re.match(r"^\s*\d+:", line):
                attachments.append(line.strip())
        if attachments:
            _run(
                ["pdfdetach", "-saveall", "-o", str(output_dir), str(path)],
                timeout,
                writable_paths=[output_dir],
            )
    images = []
    if shutil.which("pdfimages"):
        listing = _run(["pdfimages", "-list", str(path)], timeout)
        images = [line.strip() for line in listing["stdout"].splitlines() if re.match(r"^\s*\d+", line)][:100]
    urls = list(dict.fromkeys(URL_RE.findall(text + "\n" + strings)))[:100]
    flags = list(dict.fromkeys(FLAG_RE.findall(text + "\n" + strings)))[:20]
    return {
        "ok": True,
        "kind": "pdf",
        "file": str(path),
        "info": info["stdout"][:4000],
        "text_path": str(text_path) if text_path.is_file() else "",
        "text_preview": text[:5000],
        "markers": markers,
        "attachments": attachments[:100],
        "images": images,
        "urls": urls,
        "flags": flags,
        "output_dir": str(output_dir),
    }


def office_triage(path: Path, output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    texts: list[str] = []
    macros: list[str] = []
    embedded: list[str] = []
    external: list[str] = []
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        targets = [
            name for name in names
            if name in {"word/document.xml", "xl/sharedStrings.xml", "content.xml"}
            or name.startswith("ppt/slides/slide")
            or name.startswith("xl/worksheets/sheet")
            or name.endswith(".rels")
        ]
        for name in targets[:200]:
            try:
                raw = archive.read(name)
            except KeyError:
                continue
            if len(raw) > 5_000_000:
                continue
            value = raw.decode("utf-8", errors="replace")
            if name.endswith(".rels"):
                external.extend(re.findall(r'Target="(https?://[^"]+)"', value))
                continue
            texts.append(TAG_RE.sub(" ", value))
        macros = [name for name in names if "vbaProject.bin" in name or name.endswith(".bin")]
        embedded = [name for name in names if "embeddings/" in name or "oleObject" in name]
    text = "\n".join(texts)
    text_path = output_dir / f"{path.stem}.txt"
    text_path.write_text(text[:2_000_000], encoding="utf-8")
    flags = list(dict.fromkeys(FLAG_RE.findall(text)))[:20]
    urls = list(dict.fromkeys(URL_RE.findall(text) + external))[:100]
    return {
        "ok": True,
        "kind": "office",
        "file": str(path),
        "entries": len(names),
        "text_path": str(text_path),
        "text_preview": text[:5000],
        "macros": macros[:50],
        "embedded": embedded[:50],
        "external_relationships": list(dict.fromkeys(external))[:100],
        "urls": urls,
        "flags": flags,
        "output_dir": str(output_dir),
    }


def document_triage(path: Path, output_dir: Path, *, timeout: float = 120.0) -> dict[str, Any]:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return pdf_triage(path, output_dir, timeout=timeout)
    if suffix in OFFICE_SUFFIXES:
        return office_triage(path, output_dir)
    raise ValueError(f"unsupported document type: {suffix}")
