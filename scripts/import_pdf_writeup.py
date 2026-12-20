#!/usr/bin/env python3
"""Convert a PDF write-up to Markdown and index it for RAG.

PDFs are containers, not text. This extracts the text with pdftotext, writes a
Markdown file under knowledge/writeups/<category>/, and indexes it.

Scanned/image-only PDFs need OCR first (for example ocrmypdf).
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ctf_hunter_mcp.config import get_settings  # noqa: E402
from ctf_hunter_mcp.playbooks import CATEGORIES, PlaybookStore  # noqa: E402


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")[:80] or "writeup"


def extract_text(pdf: Path) -> str:
    pdftotext = shutil.which("pdftotext")
    if not pdftotext:
        raise SystemExit("pdftotext is not installed (apt install poppler-utils)")
    proc = subprocess.run(
        [pdftotext, "-layout", str(pdf), "-"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise SystemExit(f"pdftotext failed: {proc.stderr.strip()}")
    return proc.stdout


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", help="PDF file to import")
    parser.add_argument(
        "--category",
        default="misc",
        choices=sorted(CATEGORIES),
        help="CTF category folder (default: misc)",
    )
    parser.add_argument("--title", default="", help="Markdown title")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Extract and preview without writing or indexing",
    )
    args = parser.parse_args()

    pdf = Path(args.pdf).expanduser().resolve()
    if not pdf.is_file():
        raise SystemExit(f"PDF not found: {pdf}")

    text = extract_text(pdf)
    if len(text.strip()) < 200:
        raise SystemExit(
            "Very little text was extracted. This is probably a scanned PDF.\n"
            "OCR it first, for example:\n"
            f"  ocrmypdf --skip-text '{pdf}' '{pdf.with_name(pdf.stem + '-ocr.pdf')}'\n"
            "then run this script on the OCR output."
        )

    title = args.title or pdf.stem.replace("_", " ").replace("-", " ").title()
    if args.dry_run:
        print(f"TITLE: {title}")
        print(f"CATEGORY: {args.category}")
        print(f"CHARS: {len(text)}")
        print("--- preview ---")
        print(text[:2000])
        return 0

    settings = get_settings()
    settings.ensure_directories()
    destination = (
        settings.knowledge_dir
        / "writeups"
        / args.category
        / f"{_slug(pdf.stem)}.md"
    )
    destination.parent.mkdir(parents=True, exist_ok=True)
    pages = [page.strip() for page in text.split("\f") if page.strip()]
    if len(pages) > 1:
        body = "\n\n".join(
            f"## Page {index}\n\n{page}" for index, page in enumerate(pages, start=1)
        )
    else:
        body = text.strip()
    markdown = (
        f"# {title}\n\n"
        f"> Imported from `{pdf}`\n"
        f"> Category: `{args.category}`\n\n"
        f"{body}\n"
    )
    destination.write_text(markdown, encoding="utf-8")

    store = PlaybookStore(settings)
    chunks = store.ingest_writeup(destination, category=args.category)
    print(
        json.dumps(
            {
                "ok": True,
                "pdf": str(pdf),
                "markdown": str(destination),
                "category": args.category,
                "chunks": len(chunks),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
