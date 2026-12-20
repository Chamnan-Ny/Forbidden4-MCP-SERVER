"""Multi-format document extraction for CTF write-up ingestion.

PDF and HTML are treated as untrusted containers. This module only extracts
text, structure, links, and provenance; it never executes document content.

The output is a normalized Markdown-like document plus a page/heading map. The
existing Markdown playbook extractor consumes that output, so PDF and HTML
records go through the same validation, deduplication, review, and indexing
pipeline as repository Markdown.
"""

from __future__ import annotations

import hashlib
import html as html_module
import logging
import re
import shutil
import subprocess
import tempfile
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .analyzer_sandbox import run_analyzer_command

LOG = logging.getLogger(__name__)

EXTRACTOR_VERSION = "documents-1"
PDF_SUFFIXES = {".pdf"}
HTML_SUFFIXES = {".html", ".htm", ".xhtml"}
MARKDOWN_SUFFIXES = {".md", ".markdown", ".ipynb"}
DEFAULT_MAX_PAGES = 200
DEFAULT_MAX_TEXT_CHARS = 5_000_000
DEFAULT_MAX_DOWNLOAD_MB = 50
OCR_MAX_PAGES = 10
OCR_DPI = 150

_PDF_MAGIC = b"%PDF-"
_HTML_SNIFF_RE = re.compile(
    rb"(?is)<!doctype\s+html|<html\b|<head\b|<body\b|<article\b|<main\b"
)
_URL_RE = re.compile(r"https?://[^\s<>\"')]+")
_MONO_FONT_RE = re.compile(
    r"(?i)(mono|courier|consolas|menlo|inconsolata|lucida\s*console|"
    r"liberation\s*mono|dejavu\s*sans\s*mono|source\s*code|fira\s*code)"
)
_HEADING_NUMBER_RE = re.compile(r"^\s*(?:\d+(?:\.\d+)*[.)]?|[ivx]+[.)])\s+\S", re.I)
_SECTION_HEADING_RE = re.compile(
    r"(?i)^(?:recon(?:naissance)?|enumeration|exploitation|solution|walkthrough|"
    r"privilege escalation|foothold|analysis|attack|flag|getting root|"
    r"initial access|lateral movement|lessons learned)\b"
)
_BULLET_RE = re.compile(r"^\s*(?:[•‣◦·*+-]|\d+[.)])\s+")
_CODE_START_RE = re.compile(
    r"(?i)^\s*(?:\$|>|#|PS>|C:\\>|>>>|\.\.\.)\s*"
    r"|^\s*(?:sudo\s+)?(?:nmap|curl|wget|python\d?|pip\d?|sqlmap|gobuster|ffuf|"
    r"feroxbuster|dirb|nikto|nc|netcat|ssh|scp|git|docker|gdb|objdump|strings|"
    r"binwalk|exiftool|john|hashcat|openssl|msfconsole|searchsploit|impacket|"
    r"responder|bloodhound|rubeus|mimikatz|chisel|socat|"
    r"id|whoami|uname|hostname|cat|ls|pwd|echo|ps)\b"
)
_INLINE_WS_RE = re.compile(r"[ \t\r\f\v]+")
_BLANK_RE = re.compile(r"\n{3,}")
_UNSAFE_FILENAME_RE = re.compile(r"[^A-Za-z0-9._-]+")
_GENERIC_TITLES = re.compile(
    r"(?i)^(?:untitled|document|write-?up|ctf write-?up|index|readme|"
    r"microsoft word|pdf|article|page \d+)$"
)


class DocumentError(Exception):
    """A document could not be read or extracted."""

    def __init__(self, message: str, *, code: str = "document_error", hint: str = "") -> None:
        super().__init__(message)
        self.code = code
        self.hint = hint


@dataclass
class ExtractedDocument:
    path: Path
    format: str
    title: str
    markdown: str
    metadata: dict[str, Any] = field(default_factory=dict)
    pages: int = 0
    page_map: dict[int, int] = field(default_factory=dict)
    section_anchors: dict[int, str] = field(default_factory=dict)
    links: list[str] = field(default_factory=list)
    images: list[dict[str, str]] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    confidence: float = 0.5
    text_chars: int = 0
    sha256: str = ""
    mime_type: str = ""
    source_url: str = ""
    ocr: dict[str, Any] = field(default_factory=dict)
    extractor: str = EXTRACTOR_VERSION

    def context(self) -> dict[str, Any]:
        """Serializable context consumed by the Markdown playbook extractor."""
        return {
            "format": self.format,
            "title": self.title,
            "pages": self.pages,
            "page_map": self.page_map,
            "section_anchors": self.section_anchors,
            "links": self.links,
            "images": self.images,
            "warnings": self.warnings,
            "confidence": self.confidence,
            "text_chars": self.text_chars,
            "sha256": self.sha256,
            "mime_type": self.mime_type,
            "source_url": self.source_url,
            "ocr": self.ocr,
            "extractor": self.extractor,
            "metadata": self.metadata,
        }

    def as_dict(self, *, include_markdown: bool = False) -> dict[str, Any]:
        item = {
            "path": str(self.path),
            "format": self.format,
            "title": self.title,
            "pages": self.pages,
            "metadata": self.metadata,
            "links": self.links[:200],
            "images": self.images[:100],
            "warnings": self.warnings,
            "confidence": self.confidence,
            "text_chars": self.text_chars,
            "sha256": self.sha256,
            "mime_type": self.mime_type,
            "source_url": self.source_url,
            "ocr": self.ocr,
            "extractor": self.extractor,
        }
        if include_markdown:
            item["markdown"] = self.markdown
        return item


@dataclass
class DownloadedDocument:
    path: Path
    final_url: str
    content_type: str
    bytes: int
    sha256: str


def detect_document_format(
    *,
    path: Path | None = None,
    data: bytes = b"",
    content_type: str = "",
    url: str = "",
) -> str:
    """Detect pdf/html/markdown from magic bytes, MIME type, and extension."""
    content_type = (content_type or "").split(";", 1)[0].strip().lower()
    if path and not data:
        try:
            data = path.open("rb").read(8192)
        except OSError:
            data = b""
    suffix = path.suffix.lower() if path else Path(urllib.parse.urlparse(url).path).suffix.lower()
    # Magic/MIME wins over a misleading extension (for example an HTML error
    # page saved as .pdf by a server).
    if data.startswith(_PDF_MAGIC) or content_type == "application/pdf":
        return "pdf"
    if content_type in {"text/html", "application/xhtml+xml"}:
        return "html"
    if data[:8192] and _HTML_SNIFF_RE.search(data[:8192]):
        return "html"
    if suffix in PDF_SUFFIXES and not data:
        return "pdf"
    if suffix in HTML_SUFFIXES:
        return "html"
    if suffix in MARKDOWN_SUFFIXES:
        return "markdown"
    if suffix in {".txt", ".text"}:
        return "text"
    return "unknown"


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _clean_title(value: str, fallback: str = "") -> str:
    text = html_module.unescape(re.sub(r"\s+", " ", value or "")).strip(" \t-|_")
    if not text or _GENERIC_TITLES.fullmatch(text):
        return fallback.strip()[:180]
    return text[:180]


def _anchor(value: str) -> str:
    text = re.sub(r"[^\w\s-]", "", (value or "").lower())
    return re.sub(r"[\s_]+", "-", text).strip("-")[:90] or "section"


def _meaningful_chars(text: str) -> int:
    return len(re.sub(r"\s+", "", text or ""))


def _guess_language(text: str) -> str:
    first = (text or "").strip().splitlines()[0] if (text or "").strip() else ""
    lowered = first.lower()
    if re.match(r"^(?:>>>|\.\.\.)\s", first) or re.search(r"\b(?:import|from|def|class)\s+\w+", text):
        return "python"
    if re.search(r"(?i)\b(?:select|insert|update|delete|union)\b", first):
        return "sql"
    if re.match(r"(?i)^(?:GET|POST|PUT|DELETE|HTTP/)\b", first):
        return "http"
    if re.search(r"#include|int\s+main\s*\(", text):
        return "c"
    if re.search(
        r"(?i)^\s*(?:PS>|\$|sudo|nmap|curl|wget|python\d?|pip\d?|git|docker|bash|sh|"
        r"sqlmap|gobuster|ffuf|nc|netcat|ssh|gdb|objdump|strings|binwalk|exiftool|"
        r"john|hashcat|openssl|msfconsole|searchsploit|impacket|"
        r"id|whoami|uname|hostname|cat|ls|pwd|echo|ps)\b",
        first,
    ):
        return "bash"
    if re.search(r"(?i)^\s*(?:gdb|pwndbg|gef|pwn)\b", lowered):
        return "gdb"
    return "text"


def _body_text_chars(lines: list[str]) -> int:
    body = []
    for line in lines:
        if not line.strip() or line.lstrip().startswith(("<!--", "```")):
            continue
        body.append(line.lstrip("# "))
    return _meaningful_chars("\n".join(body))


def _add_heading(
    lines: list[str], anchors: dict[int, str], title: str, level: int = 2
) -> None:
    cleaned = re.sub(r"\s+", " ", title or "").strip()
    if not cleaned:
        return
    lines.append("")
    lines.append("#" * max(1, min(level, 6)) + " " + cleaned[:180])
    anchors[len(lines) - 1] = _anchor(cleaned)
    lines.append("")


def _add_code(lines: list[str], code: str) -> None:
    content = (code or "").strip("\n")
    if not content.strip():
        return
    lines.append("")
    lines.append(f"```{_guess_language(content)}")
    lines.extend(content.splitlines()[:500])
    lines.append("```")
    lines.append("")


def _finalize_markdown(
    lines: list[str],
    *,
    title: str,
    anchors: dict[int, str],
    page_markers: bool,
) -> tuple[str, dict[int, int], dict[int, str]]:
    cleaned: list[str] = []
    title_text = _clean_title(title, "Imported document")
    cleaned.extend([f"# {title_text}", ""])
    cleaned.extend(lines)
    text = "\n".join(cleaned)
    text = _BLANK_RE.sub("\n\n", text).strip() + "\n"
    page_map: dict[int, int] = {}
    if page_markers:
        current_page = 1
        for index, line in enumerate(text.split("\n")):
            marker = re.match(r"^\s*<!--\s*ctfhunter-page:\s*(\d+)\s*-->\s*$", line)
            if marker:
                current_page = int(marker.group(1))
                continue
            page_map[index] = current_page
    # Anchors were recorded before the final blank-line normalization. Rebuild
    # them from the final headings so line indices stay accurate.
    final_anchors: dict[int, str] = {}
    for index, line in enumerate(text.split("\n")):
        heading = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if heading:
            final_anchors[index] = _anchor(heading.group(2))
    return text, page_map, final_anchors


def _pdf_reader(path: Path):
    try:
        from pypdf import PdfReader
    except ImportError as exc:  # pragma: no cover - dependency is declared
        raise DocumentError(
            "pypdf is required for PDF extraction",
            code="missing_dependency",
            hint="pip install pypdf",
        ) from exc
    try:
        reader = PdfReader(str(path), strict=False)
    except Exception as exc:  # noqa: BLE001
        raise DocumentError(
            f"could not parse PDF: {type(exc).__name__}: {exc}",
            code="corrupt_pdf",
            hint="The file may be truncated, malformed, or not a real PDF.",
        ) from exc
    if getattr(reader, "is_encrypted", False):
        try:
            unlocked = reader.decrypt("")
        except Exception:
            unlocked = 0
        if not unlocked:
            raise DocumentError(
                "PDF is password-protected or encrypted",
                code="password_protected_pdf",
                hint="Decrypt the PDF first; do not upload credentials to the knowledge base.",
            )
    return reader


def _pdf_metadata(reader) -> dict[str, Any]:
    metadata: dict[str, Any] = {}
    info = getattr(reader, "metadata", None)
    if info:
        for key in ("title", "author", "subject", "creator", "producer", "creation_date", "mod_date"):
            try:
                value = getattr(info, key, None)
            except Exception:
                value = None
            if value:
                metadata[key] = str(value)
    try:
        metadata["pages"] = len(reader.pages)
    except Exception:
        metadata["pages"] = 0
    return metadata


def _pdf_text_pypdf(reader) -> list[str]:
    pages: list[str] = []
    for page in reader.pages:
        try:
            pages.append(page.extract_text() or "")
        except Exception as exc:  # noqa: BLE001
            LOG.debug("pypdf page extraction failed: %s", exc)
            pages.append("")
    return pages


def _pdf_text_poppler(path: Path, *, timeout: int, max_pages: int) -> list[str] | None:
    binary = shutil.which("pdftotext")
    if not binary:
        return None
    with tempfile.TemporaryDirectory(prefix="ctf-hunter-pdftotext-") as tmp:
        output = Path(tmp) / "text.txt"
        proc = run_analyzer_command(
            [
                "pdftotext",
                "-layout",
                "-enc",
                "UTF-8",
                "-f",
                "1",
                "-l",
                str(max(1, max_pages)),
                str(path),
                str(output),
            ],
            timeout=max(5, timeout),
            text=True,
            writable_paths=[Path(tmp)],
        )
        if proc["returncode"] != 0 or not output.is_file():
            return None
        text = output.read_text(encoding="utf-8", errors="replace")
    return text.replace("\r\n", "\n").replace("\r", "\n").split("\f")


def _pdf_xml(path: Path, *, timeout: int, max_pages: int) -> Path | None:
    binary = shutil.which("pdftohtml")
    if not binary:
        return None
    # The caller owns the returned temp path's lifetime.
    directory = Path(tempfile.mkdtemp(prefix="ctf-hunter-pdfxml-"))
    output = directory / "document"
    proc = run_analyzer_command(
        [
            "pdftohtml",
            "-xml",
            "-hidden",
            "-i",
            "-noframes",
            "-f",
            "1",
            "-l",
            str(max(1, max_pages)),
            str(path),
            str(output),
        ],
        timeout=max(5, timeout),
        text=True,
        writable_paths=[directory],
    )
    xml_path = output.with_suffix(".xml")
    if proc["returncode"] != 0 or not xml_path.is_file():
        shutil.rmtree(directory, ignore_errors=True)
        return None
    return xml_path


@dataclass
class _PdfLine:
    page: int
    top: float
    left: float
    width: float
    height: float
    text: str
    family: str
    size: float
    bold: bool


def _parse_pdf_xml(xml_path: Path) -> tuple[list[_PdfLine], int]:
    tree = ET.parse(xml_path)
    root = tree.getroot()
    lines: list[_PdfLine] = []
    pages = 0
    global_fonts: dict[str, tuple[str, float]] = {}
    for spec in root.iter("fontspec"):
        try:
            size = float(spec.get("size") or 0)
        except ValueError:
            size = 0.0
        global_fonts[str(spec.get("id") or "")] = (str(spec.get("family") or ""), size)
    for page in root.findall("page"):
        pages += 1
        try:
            page_number = int(page.get("number") or pages)
        except ValueError:
            page_number = pages
        fonts = dict(global_fonts)
        for spec in page.findall("fontspec"):
            try:
                size = float(spec.get("size") or 0)
            except ValueError:
                size = 0.0
            fonts[str(spec.get("id") or "")] = (str(spec.get("family") or ""), size)
        for node in page.findall("text"):
            text = "".join(node.itertext())
            text = html_module.unescape(text).replace("\u00a0", " ")
            text = _INLINE_WS_RE.sub(" ", text).strip()
            if not text:
                continue
            family, size = fonts.get(str(node.get("font") or ""), ("", 0.0))
            try:
                top = float(node.get("top") or 0)
                left = float(node.get("left") or 0)
                width = float(node.get("width") or 0)
                height = float(node.get("height") or 0)
            except ValueError:
                top = left = width = 0.0
                height = size or 10.0
            bold = any(child.tag in {"b", "strong"} for child in node.iter() if child is not node)
            lines.append(
                _PdfLine(
                    page=page_number,
                    top=top,
                    left=left,
                    width=width,
                    height=height or size or 10.0,
                    text=text,
                    family=family,
                    size=size,
                    bold=bold,
                )
            )
    return lines, pages


def _body_font_size(lines: list[_PdfLine]) -> float:
    weights: Counter[float] = Counter()
    for line in lines:
        if 5 <= line.size <= 72:
            weights[round(line.size, 1)] += max(1, len(line.text))
    if not weights:
        return 12.0
    return weights.most_common(1)[0][0]


def _is_heading_line(line: _PdfLine, body_size: float) -> bool:
    text = line.text.strip()
    if not text or len(text) > 160:
        return False
    if _MONO_FONT_RE.search(line.family):
        return False
    if line.size >= body_size * 1.08:
        return True
    if line.bold and line.size >= body_size * 1.05:
        return True
    if _HEADING_NUMBER_RE.match(text) and len(text) <= 100:
        return True
    if text.isupper() and 3 <= len(text) <= 80:
        return True
    return False


def _xml_to_markdown(
    lines: list[_PdfLine],
    pages: int,
    *,
    title: str,
    max_text_chars: int,
) -> tuple[str, dict[int, int], dict[int, str], list[str], int]:
    body_size = _body_font_size(lines)
    out: list[str] = []
    anchors: dict[int, str] = {}
    page_map: dict[int, int] = {}
    warnings: list[str] = []
    current_page = 1
    first_content = True
    paragraph: list[str] = []
    code: list[str] = []
    code_gap_limit = 26.0
    last_line: _PdfLine | None = None

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            text = " ".join(part.strip() for part in paragraph if part.strip())
            if text:
                out.extend(["", text])
            paragraph = []

    def flush_code() -> None:
        nonlocal code
        if code:
            _add_code(out, "\n".join(code))
            code = []

    by_page: dict[int, list[_PdfLine]] = {}
    for line in lines:
        by_page.setdefault(line.page, []).append(line)

    total_chars = 0
    for page_number in sorted(by_page):
        if total_chars >= max_text_chars:
            warnings.append(f"PDF text truncated at {max_text_chars} characters")
            break
        page_lines = sorted(by_page[page_number], key=lambda item: (round(item.top, 1), item.left))
        out.extend(["", f"<!-- ctfhunter-page: {page_number} -->", ""])
        current_page = page_number
        for line in page_lines:
            if total_chars >= max_text_chars:
                break
            text = line.text.strip()
            if not text:
                continue
            total_chars += len(text)
            if (
                first_content
                and title
                and _clean_title(text).lower() == _clean_title(title).lower()
            ):
                first_content = False
                last_line = line
                continue
            first_content = False
            mono = bool(_MONO_FONT_RE.search(line.family))
            gap = line.top - last_line.top if last_line and last_line.page == line.page else 999
            if mono:
                flush_paragraph()
                if code and gap > code_gap_limit:
                    flush_code()
                code.append(line.text.rstrip())
            elif _is_heading_line(line, body_size):
                flush_paragraph()
                flush_code()
                heading = re.sub(r"\s+", " ", text).strip()
                if out and out[-1].startswith("#") and out[-1].lstrip("#").strip().lower() == heading.lower():
                    last_line = line
                    continue
                _add_heading(out, anchors, heading, level=2)
            elif _BULLET_RE.match(text):
                flush_paragraph()
                flush_code()
                out.extend(["", "- " + _BULLET_RE.sub("", text, count=1).strip()])
            else:
                flush_code()
                # A large vertical gap starts a new paragraph.
                if paragraph and gap > max(22.0, line.height * 1.9):
                    flush_paragraph()
                paragraph.append(text)
            last_line = line
        flush_paragraph()
        flush_code()
        last_line = None
        if total_chars >= max_text_chars:
            break

    # Fallback structure for PDFs without detectable headings: promote common
    # solution section names to H2 so the playbook extractor can use them.
    if not any(re.match(r"^##\s+", line) for line in out):
        solution_words = re.compile(
            r"(?i)^(?:recon(?:naissance)?|enumeration|exploitation|solution|"
            r"walkthrough|privilege escalation|foothold|flag|analysis|attack)\b"
        )
        promoted: list[str] = []
        for line in out:
            if line and not line.startswith(("#", "<", "```", "- ")) and solution_words.match(line):
                promoted.extend(["", "## " + line.strip(), ""])
            else:
                promoted.append(line)
        out = promoted

    markdown, page_map, final_anchors = _finalize_markdown(
        out, title=title, anchors=anchors, page_markers=True
    )
    return markdown, page_map, final_anchors, warnings, _body_text_chars(out)


def _text_to_markdown(
    pages: list[str],
    *,
    title: str,
    start_page: int = 1,
    max_text_chars: int = DEFAULT_MAX_TEXT_CHARS,
) -> tuple[str, dict[int, int], dict[int, str], list[str], int]:
    out: list[str] = []
    anchors: dict[int, str] = {}
    warnings: list[str] = []
    total_chars = 0
    pages = list(pages)
    while pages and not pages[-1].strip():
        pages.pop()
    for offset, raw_page in enumerate(pages):
        page_number = start_page + offset
        out.extend(["", f"<!-- ctfhunter-page: {page_number} -->", ""])
        raw_lines = raw_page.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        index = 0
        while index < len(raw_lines):
            if total_chars >= max_text_chars:
                warnings.append(f"PDF text truncated at {max_text_chars} characters")
                break
            line = raw_lines[index].rstrip()
            stripped = line.strip()
            if not stripped:
                out.append("")
                index += 1
                continue
            total_chars += len(stripped)
            if _CODE_START_RE.match(stripped) or (
                line.startswith(("    ", "\t"))
                and (_CODE_START_RE.match(stripped) or re.search(r"[;{}=]", stripped))
            ):
                block: list[str] = []
                while index < len(raw_lines):
                    candidate = raw_lines[index].rstrip()
                    candidate_text = candidate.strip()
                    if not candidate_text:
                        if block and index + 1 < len(raw_lines):
                            candidate_text = raw_lines[index + 1].strip()
                            if candidate_text and (
                                _CODE_START_RE.match(candidate_text)
                                or candidate.startswith(("    ", "\t"))
                            ):
                                block.append("")
                                index += 1
                                continue
                        break
                    if _CODE_START_RE.match(candidate_text) or candidate.startswith(("    ", "\t")):
                        block.append(candidate)
                        index += 1
                        continue
                    break
                _add_code(out, "\n".join(block))
                continue
            looks_heading = (
                len(stripped) <= 100
                and (
                    bool(_HEADING_NUMBER_RE.match(stripped))
                    or (stripped.isupper() and len(stripped) >= 3)
                    or bool(_SECTION_HEADING_RE.match(stripped))
                )
            )
            if looks_heading and not _BULLET_RE.match(stripped):
                _add_heading(out, anchors, stripped, level=2)
                index += 1
                continue
            if _BULLET_RE.match(stripped):
                out.extend(["", "- " + _BULLET_RE.sub("", stripped, count=1).strip()])
                index += 1
                continue
            paragraph: list[str] = [stripped]
            index += 1
            while index < len(raw_lines):
                candidate = raw_lines[index].strip()
                if not candidate:
                    break
                if _CODE_START_RE.match(candidate) or _BULLET_RE.match(candidate):
                    break
                paragraph.append(candidate)
                index += 1
            joined = " ".join(paragraph)
            if joined:
                out.extend(["", joined])
    markdown, page_map, final_anchors = _finalize_markdown(
        out, title=title, anchors=anchors, page_markers=True
    )
    return markdown, page_map, final_anchors, warnings, _body_text_chars(out)


def _ocr_available() -> tuple[bool, str]:
    if not shutil.which("pdftoppm"):
        return False, "pdftoppm is not installed (poppler-utils)"
    if not shutil.which("tesseract"):
        return False, "tesseract is not installed (tesseract-ocr)"
    return True, ""


def _ocr_pdf(
    path: Path,
    *,
    max_pages: int,
    timeout: int,
    dpi: int = OCR_DPI,
) -> tuple[list[str], dict[str, Any]]:
    available, reason = _ocr_available()
    info: dict[str, Any] = {
        "available": available,
        "used": False,
        "pages": 0,
        "dpi": dpi,
        "reason": reason,
    }
    if not available:
        return [], info
    pages: list[str] = []
    with tempfile.TemporaryDirectory(prefix="ctf-hunter-ocr-") as tmp:
        root = Path(tmp) / "page"
        for page in range(1, max_pages + 1):
            image = root.with_name(f"page-{page}")
            render = run_analyzer_command(
                [
                    "pdftoppm",
                    "-f",
                    str(page),
                    "-l",
                    str(page),
                    "-r",
                    str(dpi),
                    "-png",
                    "-singlefile",
                    str(path),
                    str(image),
                ],
                timeout=max(10, timeout),
                text=True,
                writable_paths=[Path(tmp)],
            )
            png = image.with_suffix(".png")
            if render["returncode"] != 0 or not png.is_file():
                if render.get("stderr"):
                    info["error"] = str(render.get("stderr"))[:300]
                break
            ocr = run_analyzer_command(
                ["tesseract", str(png), "stdout", "-l", "eng", "--psm", "3"],
                timeout=max(10, timeout),
                text=True,
            )
            text = str(ocr.get("stdout") or "").strip()
            if text:
                pages.append(text)
            png.unlink(missing_ok=True)
            if ocr["returncode"] != 0 and not text:
                info["error"] = str(ocr.get("stderr") or "").strip()[:300]
    info["used"] = bool(pages)
    info["pages"] = len(pages)
    return pages, info


def extract_pdf(
    path: Path,
    *,
    source_url: str = "",
    title_hint: str = "",
    ocr: str = "auto",
    max_pages: int = DEFAULT_MAX_PAGES,
    max_text_chars: int = DEFAULT_MAX_TEXT_CHARS,
    timeout: int = 60,
) -> ExtractedDocument:
    path = path.expanduser().resolve()
    if not path.is_file():
        raise DocumentError(f"PDF not found: {path}", code="not_found")
    try:
        head = path.open("rb").read(8)
    except OSError as exc:
        raise DocumentError(f"could not read PDF: {exc}", code="read_failed") from exc
    if not head.startswith(_PDF_MAGIC):
        raise DocumentError("file does not start with the PDF magic bytes", code="not_a_pdf")
    reader = _pdf_reader(path)
    metadata = _pdf_metadata(reader)
    page_count = int(metadata.get("pages") or 0)
    if page_count <= 0:
        raise DocumentError("PDF contains no pages", code="empty_pdf")
    metadata["format"] = "pdf"
    metadata["source_url"] = source_url
    warnings: list[str] = []
    ocr_info: dict[str, Any] = {}
    method = "pypdf"
    normalized_pages: list[str] = []
    xml_path: Path | None = None
    try:
        xml_path = _pdf_xml(path, timeout=timeout, max_pages=max_pages)
        if xml_path:
            try:
                lines, pages_in_xml = _parse_pdf_xml(xml_path)
                if lines:
                    title = _clean_title(
                        str(metadata.get("title") or title_hint),
                        fallback=_clean_title(lines[0].text, "Imported PDF"),
                    )
                    markdown, page_map, anchors, xml_warnings, chars = _xml_to_markdown(
                        lines,
                        pages_in_xml,
                        title=title,
                        max_text_chars=max_text_chars,
                    )
                    warnings.extend(xml_warnings)
                    if chars >= max(40, 8 * max(1, page_count)):
                        return ExtractedDocument(
                            path=path,
                            format="pdf",
                            title=title,
                            markdown=markdown,
                            metadata={**metadata, "extraction_method": "pdftohtml"},
                            pages=max(page_count, pages_in_xml),
                            page_map=page_map,
                            section_anchors=anchors,
                            links=_URL_RE.findall(markdown),
                            warnings=warnings,
                            confidence=0.86 if chars > 800 else 0.72,
                            text_chars=chars,
                            sha256=_sha256_file(path),
                            mime_type="application/pdf",
                            source_url=source_url,
                            ocr=ocr_info,
                        )
                    normalized_pages = []
                    method = "pdftohtml-short"
            except (ET.ParseError, ValueError, OSError) as exc:
                warnings.append(f"pdftohtml XML parse failed: {type(exc).__name__}: {exc}")
    finally:
        if xml_path:
            shutil.rmtree(xml_path.parent, ignore_errors=True)

    if not normalized_pages:
        poppler_pages = _pdf_text_poppler(path, timeout=timeout, max_pages=max_pages)
        if poppler_pages and any(page.strip() for page in poppler_pages):
            normalized_pages = poppler_pages
            method = "pdftotext"
        else:
            normalized_pages = _pdf_text_pypdf(reader)
            method = "pypdf"
    joined = "\n".join(normalized_pages)
    chars = _meaningful_chars(joined)
    insufficient = chars < max(40, 8 * max(1, page_count))

    if insufficient and ocr != "never":
        available, reason = _ocr_available()
        if available:
            ocr_pages, ocr_info = _ocr_pdf(
                path,
                max_pages=min(max_pages, OCR_MAX_PAGES),
                timeout=max(30, timeout),
            )
            if ocr_pages:
                ocr_text = "\n".join(ocr_pages)
                if _meaningful_chars(ocr_text) > chars:
                    normalized_pages = ocr_pages
                    chars = _meaningful_chars(ocr_text)
                    method = "tesseract-ocr"
                    warnings.append(
                        f"Text extraction was insufficient; OCR was used on "
                        f"{ocr_info.get('pages', 0)} page(s)."
                    )
        else:
            warnings.append(
                "Scanned/image-only PDF detected: very little text was extracted. "
                f"OCR unavailable: {reason}."
            )
            ocr_info = {"available": False, "used": False, "reason": reason}

    title = _clean_title(
        str(metadata.get("title") or title_hint),
        fallback=_clean_title(path.stem.replace("_", " ").replace("-", " "), "Imported PDF"),
    )
    markdown, page_map, anchors, text_warnings, chars = _text_to_markdown(
        normalized_pages,
        title=title,
        max_text_chars=max_text_chars,
    )
    warnings.extend(text_warnings)
    if method == "pypdf" and not any(_HEADING_NUMBER_RE.match(line) for line in markdown.splitlines()):
        warnings.append("No PDF headings were detected; sections use paragraph boundaries.")
    confidence = 0.55 if method == "tesseract-ocr" else 0.68
    if chars > 800:
        confidence += 0.08
    if chars < 120:
        confidence = 0.25
        warnings.append("Extracted PDF text is too short to build a reliable playbook.")
    return ExtractedDocument(
        path=path,
        format="pdf",
        title=title,
        markdown=markdown,
        metadata={**metadata, "extraction_method": method},
        pages=page_count or len(normalized_pages),
        page_map=page_map,
        section_anchors=anchors,
        links=_URL_RE.findall(markdown),
        warnings=warnings,
        confidence=round(min(confidence, 0.95), 2),
        text_chars=chars,
        sha256=_sha256_file(path),
        mime_type="application/pdf",
        source_url=source_url,
        ocr=ocr_info,
    )


def _html_meta(soup, name: str, *, attr: str = "name") -> str:
    node = soup.find("meta", attrs={attr: name})
    if node and (node.attrs or {}).get("content"):
        return str(node.attrs["content"]).strip()
    return ""


def _strip_unwanted_html(soup) -> None:
    for tag in soup.find_all(
        [
            "script",
            "style",
            "noscript",
            "iframe",
            "svg",
            "canvas",
            "form",
            "input",
            "button",
            "select",
            "textarea",
            "template",
            "nav",
            "aside",
            "footer",
        ]
    ):
        tag.decompose()
    unwanted = re.compile(
        r"(?i)\b(?:ad|ads|advert|banner|breadcrumb|comment|cookie|consent|"
        r"footer|menu|nav|navbar|newsletter|promo|related|share|sidebar|social|"
        r"sponsor|subscribe)\b"
    )
    for tag in soup.find_all(True):
        tag_attrs = tag.attrs or {}
        attrs = " ".join(str(item) for item in (tag_attrs.get("class") or []))
        attrs += " " + str(tag_attrs.get("id") or "")
        if unwanted.search(attrs):
            tag.decompose()


def _main_html_node(soup):
    selectors = (
        "article",
        "main",
        "[role=main]",
        ".post-content",
        ".entry-content",
        ".article-content",
        ".article-body",
        ".markdown-body",
        "#content",
        "#main-content",
    )
    candidates = []
    for selector in selectors:
        try:
            candidates.extend(soup.select(selector))
        except Exception:
            continue
    best = None
    best_len = 0
    for candidate in candidates:
        text = candidate.get_text(" ", strip=True)
        if len(text) > best_len:
            best = candidate
            best_len = len(text)
    if best is not None and best_len >= 200:
        return best
    body = soup.find("body")
    return body or soup


def _html_inline(
    node,
    *,
    base_url: str,
    links: list[str],
    images: list[dict[str, str]],
    _depth: int = 0,
) -> str:
    from bs4 import NavigableString, Tag

    if _depth > 35:
        return ""
    if isinstance(node, NavigableString):
        return _INLINE_WS_RE.sub(" ", str(node))
    if not isinstance(node, Tag):
        return ""
    name = (node.name or "").lower()
    if name == "br":
        return " "
    if name == "code":
        text = node.get_text(" ", strip=True)
        return f"`{text}`" if text else ""
    if name == "img":
        node_attrs = node.attrs or {}
        alt = str(node_attrs.get("alt") or "").strip()
        src = str(node_attrs.get("src") or "").strip()
        if src:
            resolved = urllib.parse.urljoin(base_url, src) if base_url else src
            images.append({"src": resolved, "alt": alt})
            if alt:
                return f"![{alt}]({resolved})"
        return ""
    if name == "a":
        text = "".join(
            _html_inline(
                child, base_url=base_url, links=links, images=images, _depth=_depth + 1
            )
            for child in node.children
        ).strip()
        href = str((node.attrs or {}).get("href") or "").strip()
        if href and not href.lower().startswith(("javascript:", "#")):
            resolved = urllib.parse.urljoin(base_url, href) if base_url else href
            if resolved.startswith(("http://", "https://")):
                links.append(resolved)
            return f"[{text}]({resolved})" if text else resolved
        return text
    if name in {"strong", "b"}:
        text = "".join(
            _html_inline(
                child, base_url=base_url, links=links, images=images, _depth=_depth + 1
            )
            for child in node.children
        ).strip()
        return f"**{text}**" if text else ""
    if name in {"em", "i"}:
        text = "".join(
            _html_inline(
                child, base_url=base_url, links=links, images=images, _depth=_depth + 1
            )
            for child in node.children
        ).strip()
        return f"*{text}*" if text else ""
    return "".join(
        _html_inline(
            child, base_url=base_url, links=links, images=images, _depth=_depth + 1
        )
        for child in node.children
    )


def _html_render(
    node,
    out: list[str],
    anchors: dict[int, str],
    *,
    base_url: str,
    links: list[str],
    images: list[dict[str, str]],
    title: str,
    depth: int = 0,
) -> None:
    from bs4 import NavigableString, Tag

    if depth > 40:
        return
    if isinstance(node, NavigableString):
        text = _INLINE_WS_RE.sub(" ", str(node)).strip()
        if text:
            out.extend(["", text])
        return
    if not isinstance(node, Tag):
        return
    name = (node.name or "").lower()
    if name in {"script", "style", "noscript", "svg", "canvas", "form", "template"}:
        return
    if name in {"h1", "h2", "h3", "h4", "h5", "h6"}:
        text = _html_inline(node, base_url=base_url, links=links, images=images)
        text = re.sub(r"\s+", " ", text).strip(" #")
        if not text:
            return
        if name == "h1" and _clean_title(text).lower() == _clean_title(title).lower():
            return
        level = int(name[1])
        _add_heading(out, anchors, text, level=max(2, level))
        return
    if name == "pre":
        code_node = node.find("code")
        language = ""
        for candidate in (code_node, node):
            classes = (
                " ".join(str(item) for item in ((candidate.attrs or {}).get("class") or []))
                if candidate
                else ""
            )
            match = re.search(r"(?:language|lang)-([A-Za-z0-9_+-]+)", classes)
            if match:
                language = match.group(1).lower()
                break
        code = (code_node or node).get_text("\n", strip=False).strip("\n")
        if code.strip():
            out.append("")
            out.append(f"```{language or _guess_language(code)}")
            out.extend(code.splitlines()[:500])
            out.append("```")
            out.append("")
        return
    if name == "code":
        text = node.get_text(" ", strip=True)
        if text:
            out.append(f"`{text}`")
        return
    if name == "p":
        text = _html_inline(node, base_url=base_url, links=links, images=images)
        text = re.sub(r"[ \t]+", " ", text).strip()
        if text:
            out.extend(["", text])
        return
    if name in {"ul", "ol"}:
        ordered = name == "ol"
        for index, item in enumerate(node.find_all("li", recursive=False), start=1):
            text = _html_inline(item, base_url=base_url, links=links, images=images)
            text = re.sub(r"\s+", " ", text).strip()
            if text:
                prefix = f"{index}. " if ordered else "- "
                out.extend(["", prefix + text])
            for nested in item.find_all(["ul", "ol"], recursive=False):
                _html_render(
                    nested,
                    out,
                    anchors,
                    base_url=base_url,
                    links=links,
                    images=images,
                    title=title,
                    depth=depth + 1,
                )
        return
    if name == "blockquote":
        inner: list[str] = []
        for child in node.children:
            _html_render(
                child,
                inner,
                anchors,
                base_url=base_url,
                links=links,
                images=images,
                title=title,
                depth=depth + 1,
            )
        for line in "\n".join(inner).splitlines():
            if line.strip():
                out.extend(["", "> " + line.strip()])
        return
    if name == "table":
        rows = []
        for row in node.find_all("tr"):
            cells = [
                re.sub(r"\s+", " ", cell.get_text(" ", strip=True))
                for cell in row.find_all(["th", "td"])
            ]
            if any(cells):
                rows.append(cells)
        if rows:
            width = max(len(row) for row in rows)
            out.extend(["", "| " + " | ".join(rows[0] + [""] * (width - len(rows[0]))) + " |"])
            out.append("| " + " | ".join(["---"] * width) + " |")
            for row in rows[1:]:
                out.append("| " + " | ".join(row + [""] * (width - len(row))) + " |")
        return
    if name == "img":
        text = _html_inline(node, base_url=base_url, links=links, images=images)
        if text:
            out.extend(["", text])
        return
    if name == "figure":
        caption = node.find("figcaption")
        img = node.find("img")
        if img is not None:
            _html_render(
                img,
                out,
                anchors,
                base_url=base_url,
                links=links,
                images=images,
                title=title,
                depth=depth + 1,
            )
        if caption is not None:
            text = _html_inline(caption, base_url=base_url, links=links, images=images).strip()
            if text:
                out.extend(["", f"*{text}*"])
        return
    if name == "hr":
        out.extend(["", "---", ""])
        return
    if name in {"br"}:
        out.append("")
        return
    if name in {
        "article",
        "main",
        "section",
        "div",
        "header",
        "body",
        "html",
        "dl",
        "dt",
        "dd",
        "figure",
        "details",
        "summary",
        "li",
    }:
        for child in node.children:
            _html_render(
                child,
                out,
                anchors,
                base_url=base_url,
                links=links,
                images=images,
                title=title,
                depth=depth + 1,
            )
        return
    # Unknown inline or block element: recurse only if it has element children,
    # otherwise keep its text as a paragraph.
    if node.find(True):
        for child in node.children:
            _html_render(
                child,
                out,
                anchors,
                base_url=base_url,
                links=links,
                images=images,
                title=title,
                depth=depth + 1,
            )
    else:
        text = _html_inline(node, base_url=base_url, links=links, images=images)
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            out.extend(["", text])


def extract_html(
    path: Path,
    *,
    source_url: str = "",
    title_hint: str = "",
    max_text_chars: int = DEFAULT_MAX_TEXT_CHARS,
    timeout: int = 60,
) -> ExtractedDocument:
    path = path.expanduser().resolve()
    if not path.is_file():
        raise DocumentError(f"HTML file not found: {path}", code="not_found")
    try:
        from bs4 import BeautifulSoup
    except ImportError as exc:  # pragma: no cover - dependency is declared
        raise DocumentError(
            "beautifulsoup4 is required for HTML extraction",
            code="missing_dependency",
            hint="pip install beautifulsoup4",
        ) from exc
    try:
        raw = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        raise DocumentError(f"could not read HTML: {exc}", code="read_failed") from exc
    if len(raw) > 30_000_000:
        raise DocumentError("HTML file is too large to parse safely", code="too_large")
    soup = BeautifulSoup(raw, "html.parser")
    metadata = {
        "format": "html",
        "source_url": source_url,
        "title": _html_meta(soup, "og:title", attr="property")
        or _html_meta(soup, "twitter:title", attr="name"),
        "author": _html_meta(soup, "author")
        or _html_meta(soup, "article:author", attr="property"),
        "description": _html_meta(soup, "description")
        or _html_meta(soup, "og:description", attr="property"),
        "site_name": _html_meta(soup, "og:site_name", attr="property"),
        "published": _html_meta(soup, "article:published_time", attr="property")
        or _html_meta(soup, "date", attr="name"),
        "language": ((soup.html.attrs or {}).get("lang") if soup.html else "") or "",
    }
    canonical = soup.find("link", attrs={"rel": lambda value: value and "canonical" in value})
    if canonical and (canonical.attrs or {}).get("href"):
        metadata["canonical_url"] = urllib.parse.urljoin(
            source_url, str(canonical["href"])
        ) if source_url else str(canonical["href"])
    title = _clean_title(
        str(metadata.get("title") or title_hint),
        fallback=_clean_title(soup.title.get_text(" ", strip=True) if soup.title else "", ""),
    )
    if not title:
        h1 = soup.find("h1")
        title = _clean_title(h1.get_text(" ", strip=True) if h1 else "", "Imported HTML")
    _strip_unwanted_html(soup)
    main = _main_html_node(soup)
    # Prefer the first h1 inside main for the document title.
    if main is not None:
        h1 = main.find("h1")
        if h1:
            title = _clean_title(h1.get_text(" ", strip=True), title)
    base_url = str(metadata.get("canonical_url") or source_url or "")
    out: list[str] = []
    anchors: dict[int, str] = {}
    links: list[str] = []
    images: list[dict[str, str]] = []
    for child in main.children if main is not None else []:
        _html_render(
            child,
            out,
            anchors,
            base_url=base_url,
            links=links,
            images=images,
            title=title,
        )
    markdown, page_map, final_anchors = _finalize_markdown(
        out, title=title, anchors=anchors, page_markers=False
    )
    chars = _meaningful_chars(markdown)
    warnings: list[str] = []
    if chars < 200:
        warnings.append("Very little article text was extracted; the page may be a listing or require JavaScript.")
    confidence = 0.85 if chars > 800 else (0.65 if chars > 250 else 0.3)
    if metadata.get("canonical_url") and metadata["canonical_url"] != source_url:
        warnings.append("The document declares a canonical URL different from the supplied URL.")
    return ExtractedDocument(
        path=path,
        format="html",
        title=title,
        markdown=markdown,
        metadata={**metadata, "extraction_method": "beautifulsoup-html.parser"},
        pages=0,
        page_map=page_map,
        section_anchors=final_anchors,
        links=_unique(links, 200),
        images=images[:100],
        warnings=warnings,
        confidence=round(confidence, 2),
        text_chars=chars,
        sha256=_sha256_file(path),
        mime_type="text/html",
        source_url=source_url,
    )


def _unique(values: list[str], limit: int = 50) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for value in values:
        cleaned = str(value or "").strip()
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            result.append(cleaned)
            if len(result) >= limit:
                break
    return result


def extract_markdown(
    path: Path,
    *,
    source_url: str = "",
    title_hint: str = "",
    max_text_chars: int = DEFAULT_MAX_TEXT_CHARS,
) -> ExtractedDocument:
    path = path.expanduser().resolve()
    if not path.is_file():
        raise DocumentError(f"document not found: {path}", code="not_found")
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        raise DocumentError(f"could not read document: {exc}", code="read_failed") from exc
    if len(text) > max_text_chars:
        text = text[:max_text_chars]
    title = _clean_title(title_hint, "")
    if not title:
        match = re.search(r"(?m)^#\s+(.+?)\s*$", text)
        title = _clean_title(match.group(1) if match else path.stem, "Imported document")
    return ExtractedDocument(
        path=path,
        format="markdown",
        title=title,
        markdown=text,
        metadata={"format": "markdown", "source_url": source_url},
        pages=0,
        sha256=_sha256_file(path),
        mime_type="text/markdown",
        source_url=source_url,
        confidence=0.9,
        text_chars=_meaningful_chars(text),
    )


def extract_document(
    path: Path,
    *,
    source_url: str = "",
    title_hint: str = "",
    ocr: str = "auto",
    max_pages: int = DEFAULT_MAX_PAGES,
    max_text_chars: int = DEFAULT_MAX_TEXT_CHARS,
    timeout: int = 60,
    format_hint: str = "",
) -> ExtractedDocument:
    """Detect and extract a PDF, HTML, or text document."""
    path = path.expanduser().resolve()
    try:
        head = path.open("rb").read(8192)
    except OSError as exc:
        raise DocumentError(f"could not read document: {exc}", code="read_failed") from exc
    detected = format_hint or detect_document_format(path=path, data=head, url=source_url)
    if detected == "pdf":
        return extract_pdf(
            path,
            source_url=source_url,
            title_hint=title_hint,
            ocr=ocr,
            max_pages=max_pages,
            max_text_chars=max_text_chars,
            timeout=timeout,
        )
    if detected == "html":
        return extract_html(
            path,
            source_url=source_url,
            title_hint=title_hint,
            max_text_chars=max_text_chars,
            timeout=timeout,
        )
    return extract_markdown(
        path,
        source_url=source_url,
        title_hint=title_hint,
        max_text_chars=max_text_chars,
    )


def download_document(
    url: str,
    destination: Path,
    *,
    timeout: int = 30,
    max_bytes: int = DEFAULT_MAX_DOWNLOAD_MB * 1024 * 1024,
) -> DownloadedDocument:
    """Download a public document with size and time limits."""
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise DocumentError("only http(s) URLs are supported", code="invalid_url")
    destination.mkdir(parents=True, exist_ok=True)
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "ctf-hunter-mcp/0.1 document-ingestion",
            "Accept": "application/pdf,text/html,text/plain,*/*;q=0.5",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=max(5, timeout)) as response:
            final_url = response.geturl()
            content_type = response.headers.get("Content-Type", "")
            length = response.headers.get("Content-Length")
            if length and int(length) > max_bytes:
                raise DocumentError(
                    f"document is too large ({int(length)} bytes; limit {max_bytes})",
                    code="too_large",
                )
            filename = _download_filename(final_url, content_type)
            target = destination / filename
            digest = hashlib.sha256()
            total = 0
            with target.open("wb") as handle:
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > max_bytes:
                        handle.close()
                        target.unlink(missing_ok=True)
                        raise DocumentError(
                            f"document exceeded the {max_bytes} byte limit",
                            code="too_large",
                        )
                    digest.update(chunk)
                    handle.write(chunk)
    except urllib.error.HTTPError as exc:
        raise DocumentError(
            f"HTTP {exc.code} while downloading the document",
            code="http_error",
            hint=str(exc.reason or ""),
        ) from exc
    except urllib.error.URLError as exc:
        raise DocumentError(
            f"could not download the document: {exc.reason}",
            code="download_failed",
        ) from exc
    except (OSError, ValueError) as exc:
        raise DocumentError(f"download failed: {exc}", code="download_failed") from exc
    # Fix a misleading extension using the actual bytes, so the repository
    # iterator can find the document even when a server sends octet-stream.
    try:
        head = target.open("rb").read(8192)
    except OSError:
        head = b""
    desired = target.suffix.lower()
    if head.startswith(_PDF_MAGIC) and desired != ".pdf":
        renamed = target.with_suffix(".pdf")
        target.replace(renamed)
        target = renamed
    elif _HTML_SNIFF_RE.search(head) and desired not in HTML_SUFFIXES:
        renamed = target.with_suffix(".html")
        target.replace(renamed)
        target = renamed
    return DownloadedDocument(
        path=target,
        final_url=final_url,
        content_type=content_type,
        bytes=total,
        sha256=digest.hexdigest(),
    )


_SENSITIVE_QUERY_RE = re.compile(
    r"(?i)^(?:token|access_token|api_?key|key|secret|password|passwd|auth|"
    r"authorization|signature|sig|session|sessionid|code)$"
)


def safe_source_url(url: str) -> str:
    """Strip credentials-like query parameters from a source URL."""
    try:
        parsed = urllib.parse.urlsplit(url or "")
    except ValueError:
        return url or ""
    if not parsed.query:
        return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, parsed.path, "", ""))
    kept = [
        (key, value)
        for key, value in urllib.parse.parse_qsl(parsed.query, keep_blank_values=True)
        if not _SENSITIVE_QUERY_RE.match(key)
    ]
    query = urllib.parse.urlencode(kept, doseq=True)
    return urllib.parse.urlunsplit(
        (parsed.scheme, parsed.netloc, parsed.path, query, "")
    )


def _download_filename(url: str, content_type: str) -> str:
    name = Path(urllib.parse.unquote(urllib.parse.urlparse(url).path)).name
    name = _UNSAFE_FILENAME_RE.sub("-", name).strip(".-")[:120]
    suffix = Path(name).suffix.lower()
    if suffix not in PDF_SUFFIXES | HTML_SUFFIXES | MARKDOWN_SUFFIXES | {".txt"}:
        ct = (content_type or "").split(";", 1)[0].lower()
        if ct == "application/pdf":
            name = (name or "document") + ".pdf"
        elif ct in {"text/html", "application/xhtml+xml"}:
            name = (name or "document") + ".html"
        elif ct.startswith("text/"):
            name = (name or "document") + ".txt"
        else:
            name = (name or "document") + ".bin"
    return name or "document.bin"
