# PDF and HTML write-up ingestion

The document importer extends the Markdown/GitHub pipeline. PDF and HTML are
treated as untrusted data: the server extracts text, structure, links, and code;
it never runs scripts, macros, embedded commands, or repository code.

## Supported inputs

| Input | Support |
| --- | --- |
| Local `.pdf` | Yes, direct text extraction and optional OCR |
| Local `.html` / `.htm` / `.xhtml` | Yes |
| Public PDF/HTML URL | Yes, with timeout, byte limit, HTTP errors, and temp cleanup |
| GitHub repository | Yes, Markdown, notebooks, PDF, HTML, and optional release assets |
| GitHub folder URL | Yes, `https://github.com/owner/repo/tree/branch/folder` is scoped automatically |
| GitHub Pages / public article | Yes, through `ingest_html` or `ingest_document` |
| Local folder | Yes, recursive batch import |
| Markdown / Jupyter notebook | Existing pipeline, unchanged |
| GitHub release asset | Yes, with `include_release_assets=true` on `ingest_github_repository` |

Format detection uses magic bytes and MIME sniffing before extension, so an
HTML error page saved as `.pdf` is treated as HTML rather than a broken PDF.

## MCP tools

| Tool | Purpose |
| --- | --- |
| `ingest_pdf(path, category, force_category, ocr, max_document_mb, dry_run, refresh)` | Import one local/URL PDF |
| `ingest_html(path, category, force_category, max_document_mb, dry_run, refresh)` | Import one local/URL HTML article |
| `ingest_document(source, category, force_category, mode, ocr, max_document_mb, dry_run, refresh)` | Auto-detect one PDF/HTML/Markdown/notebook |
| `ingest_local_folder(folder, category, include, limit, ...)` | Batch import a local directory |
| `ingest_github_repository(..., include_documents, include_release_assets, ocr)` | Extend repository sync to documents |
| `add_ingestion_source(value, kind=...)` | Register `repo`, `account`, `url`, `file`, or `folder` |
| `get_ingestion_status(limit)` | Report checkpoints, formats, sources, and errors |
| `reprocess_source(source_id, dry_run)` | Re-extract a source even when unchanged |

`ingest_writeup` remains the Markdown-only low-level indexer. `ingest_github_writeups.py`
remains a CLI wrapper around repository/account ingestion.

## Pipeline

```text
discover -> read/download -> detect format -> extract -> normalize
  -> existing playbook extraction -> validate -> deduplicate
  -> merge or pending review -> save -> FTS/technique index
```

### PDF extraction

1. `pypdf` opens the file, checks encryption, reads metadata/page count, and
   provides a fallback text extractor.
2. Poppler `pdftohtml -xml` is preferred. Font family/size are used to detect
   headings and monospace code blocks. `pdftotext -layout` is the fallback.
3. Each page is preceded by `<!-- ctfhunter-page:N -->`.
4. Code blocks are fenced and language-guessed from the first line.
5. URLs in the text are recorded as document references.
6. If meaningful text is missing, OCR is attempted when `pdftoppm` and
   `tesseract` are installed. OCR is capped at 10 pages and 150 DPI.
7. A password-protected or corrupt PDF returns a structured error; it is not
   partially stored.

Page numbers are retained on each step as `source_page` and in
`source.page_refs`/`source.location.pages`.

### HTML extraction

BeautifulSoup with the standard-library `html.parser` removes scripts, styles,
forms, navigation, sidebars, advertising, related-content blocks, and footers.
It chooses the largest `article`, `main`, post-content, or body node, then
preserves document order for headings, paragraphs, lists, tables, blockquotes,
links, images with alt text, inline code, and `<pre><code>` blocks. Heading IDs
or slugs become `source_anchor`; heading text becomes `source_section`.

JavaScript-rendered pages are not executed. Save the rendered HTML or use
`browser_automation` when the article body requires JavaScript.

### Normalization and playbooks

The normalized Markdown is passed to the existing `extract_writeup` or
`extract_technique_playbooks` functions. The result keeps the existing schema:
category/subcategory, platform, tools, prerequisites, phases, commands, code,
expected output, fallback, indicators, negative results, source, verification,
and confidence.

Document-specific provenance is added to `source`:

- `format` (`pdf`, `html`, `markdown`)
- `document_title`, `page_count`, `mime_type`
- `document_sha256` (original bytes) and `content_sha256` (normalized text)
- `extraction_confidence`, `extraction_warnings`, `extractor`
- `ocr` status when OCR was considered
- `page_refs`, `section_refs`, `section_anchors`, `location`
- `links`, `images`
- `document` metadata (PDF info dictionary or HTML meta tags)

Each step can carry `source_page`, `source_section`, and `source_anchor`.
These fields survive `normalize_playbook`, near-duplicate merge, and revision
snapshots.

## Trust, deduplication, and review

- New material starts `unverified` with `verification.status=imported`.
- Existing validated playbooks are never silently replaced. New steps from a
  document are queued in `list_pending_reviews`.
- Source hashes, extractor version, and technique fingerprints are used to skip
  unchanged files and detect exact/near duplicates.
- `reprocess_source` resets the checkpoint when extraction improves.
- Flags, credentials, private keys, tokens, and target IPs are redacted by the
  existing sanitizer. Document text is never executed.
- Static snippet checks still run; `sandbox_validate_playbook(confirm=true)` is
  the only runtime execution path and remains opt-in in Docker.

## Resource limits

- Default maximum document size: 50 MB (`max_document_mb`, up to 500).
- Default maximum PDF pages: 200 (`max_document_pages`).
- OCR: 10 pages, 150 DPI, one page at a time.
- Download timeout: 30 seconds; PDF tool timeout: 60 seconds.
- HTML parse ceiling: 30 MB.
- Temporary files and rendered OCR pages are deleted after processing.

## Dependencies

Python packages added to `pyproject.toml`:

- `pypdf` for PDF metadata, encryption detection, and text fallback.
- `beautifulsoup4` with the built-in `html.parser` for HTML.

Optional system packages:

- `poppler-utils` provides `pdftohtml`, `pdftotext`, and `pdftoppm`.
- `tesseract-ocr` (plus language data) enables OCR fallback.

Without Poppler, PDF still works through `pypdf` but heading/code detection is
weaker. Without Tesseract, scanned PDFs are reported as `ocr_required` rather
than producing an empty playbook.

## Limitations

- PDF layout is heuristic: multi-column pages, complex tables, and mathematical
  formulas can interleave. Review the generated steps before validating.
- OCR defaults to English and does not automatically install language packs.
- HTML extraction does not execute JavaScript and cannot bypass paywalls,
  logins, or bot protection.
- Only page-level OCR is performed; images embedded in HTML/PDF are recorded
  where useful but not independently OCR'd.
- DOCX, EPUB, and spreadsheet formats are not supported.
- Downloaded URL content is processed in a temporary directory; the original
  bytes are not retained, but the URL, SHA-256, and extraction metadata are.
