"""Tests for PDF/HTML write-up extraction and unified ingestion."""

from __future__ import annotations

import http.server
import json
import shutil
import subprocess
import threading
from pathlib import Path

import pytest

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.documents import (
    DocumentError,
    detect_document_format,
    extract_document,
)
from ctf_hunter_mcp import ingestion as ingestion_module
from ctf_hunter_mcp.ingestion import (
    RepoInfo,
    extract_writeup,
    github_ingestion_status,
    ingest_document_path,
    ingest_folder,
    ingest_github_release_assets,
    ingest_repository,
    ingest_url,
    split_github_folder_url,
    validate_playbook,
)
from ctf_hunter_mcp.playbooks import PlaybookStore
from ctf_hunter_mcp.sources import add_source, list_sources, reprocess_source, sync_sources


def settings(tmp_path: Path) -> Settings:
    return Settings(
        workspace=tmp_path,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )


def _pdf_escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def make_pdf(path: Path, pages: list[list[tuple[str, str, int]]]) -> Path:
    """Create a small text PDF with Helvetica body and Courier code lines.

    ``pages`` is a list of pages; each page is a list of (font, text, size).
    """
    objects: list[bytes] = []
    page_ids = [3 + index for index in range(len(pages))]
    helvetica_id = 3 + len(pages)
    courier_id = helvetica_id + 1
    content_ids = [courier_id + 1 + index for index in range(len(pages))]

    objects.append(b"<< /Type /Catalog /Pages 2 0 R >>")
    kids = " ".join(f"{page_id} 0 R" for page_id in page_ids)
    objects.append(f"<< /Type /Pages /Kids [{kids}] /Count {len(pages)} >>".encode())
    for page_id, content_id in zip(page_ids, content_ids):
        objects.append(
            (
                f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
                f"/Resources << /Font << /F1 {helvetica_id} 0 R /F2 {courier_id} 0 R >> >> "
                f"/Contents {content_id} 0 R >>"
            ).encode()
        )
    objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier >>")
    for lines in pages:
        stream_lines = []
        y = 740
        for font, text, size in lines:
            stream_lines.append(
                f"BT /{font} {size} Tf 72 {y} Td ({_pdf_escape(text)}) Tj ET"
            )
            y -= max(14, size + 6)
        stream = "\n".join(stream_lines).encode()
        objects.append(b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n" + stream + b"\nendstream")

    payload = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for index, obj in enumerate(objects, start=1):
        offsets.append(len(payload))
        payload.extend(f"{index} 0 obj\n".encode())
        payload.extend(obj)
        payload.extend(b"\nendobj\n")
    xref_at = len(payload)
    payload.extend(f"xref\n0 {len(objects) + 1}\n".encode())
    payload.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        payload.extend(f"{offset:010d} 00000 n \n".encode())
    payload.extend(
        f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref_at}\n%%EOF\n".encode()
    )
    path.write_bytes(payload)
    return path


def make_scanned_pdf(path: Path) -> Path:
    from PIL import Image, ImageDraw

    image = Image.new("RGB", (1000, 1400), "white")
    draw = ImageDraw.Draw(image)
    draw.text((80, 100), "SCANNED CTF WRITEUP", fill="black")
    draw.text((80, 180), "Recon and exploitation notes", fill="black")
    image.save(path, "PDF")
    return path


def sample_html() -> str:
    return """<!doctype html>
<html lang="en"><head>
<title>Site | CTF</title>
<meta property="og:title" content="SQL Injection Walkthrough">
<meta name="author" content="Alice">
<link rel="canonical" href="https://example.com/posts/sqli">
</head><body>
<nav><a href="/">Home</a><a href="/about">About</a></nav>
<header><h1>Site header</h1></header>
<main><article>
<h1>SQL Injection Walkthrough</h1>
<p>This challenge exposes a login form vulnerable to SQL injection.</p>
<div class="ad">Buy unnecessary things</div>
<h2>Recon</h2>
<p>Inspect the login request with Burp Suite.</p>
<pre><code class="language-bash">curl -s 'http://target/login' --data 'user=admin&amp;pass=x'</code></pre>
<h2>Exploitation</h2>
<p>Use the payload <code>' OR 1=1 --</code> to bypass authentication.</p>
<ul><li>Observe the redirect</li><li>Read the flag</li></ul>
<img src="/img/flag.png" alt="Admin dashboard screenshot">
<p>See <a href="https://owasp.org/www-community/attacks/SQL_Injection">OWASP</a>.</p>
</article></main>
<footer>Copyright and comments</footer>
<script>alert(1)</script>
</body></html>"""


def test_detect_format_uses_magic_bytes_over_extension(tmp_path):
    path = tmp_path / "not-really.html"
    make_pdf(path, [[("F1", "PDF in disguise", 14)]])
    assert detect_document_format(path=path) == "pdf"
    path.write_text("<!doctype html><html><body>html</body></html>", encoding="utf-8")
    assert detect_document_format(path=path) == "html"


def test_pdf_extraction_preserves_pages_code_and_links(tmp_path):
    path = make_pdf(
        tmp_path / "writeup.pdf",
        [
            [
                ("F1", "Multi Page Writeup", 18),
                ("F1", "A two page exploitation walkthrough.", 12),
                ("F1", "Recon", 14),
                ("F1", "Enumerate the service and record the banner.", 12),
                ("F2", "nmap -sV target", 10),
            ],
            [
                ("F1", "Exploitation", 14),
                ("F1", "Run the exploit and read the response.", 12),
                ("F2", "python3 exploit.py target", 10),
                ("F1", "Reference: https://example.com/advisory", 12),
            ],
        ],
    )
    document = extract_document(path)
    assert document.format == "pdf"
    assert document.pages == 2
    assert document.title == "Multi Page Writeup"
    assert "<!-- ctfhunter-page: 1 -->" in document.markdown
    assert "<!-- ctfhunter-page: 2 -->" in document.markdown
    assert "```bash" in document.markdown
    assert "nmap -sV target" in document.markdown
    assert "https://example.com/advisory" in document.links
    assert document.confidence > 0.6

    repo = RepoInfo(
        root=tmp_path,
        owner="local",
        name="documents",
        repository="local/documents",
        remote="",
        commit="",
        license="not stated",
        author="local",
        usage_note="test",
    )
    playbook = extract_writeup(
        path,
        repo,
        relative=Path("writeup.pdf"),
        text_override=document.markdown,
        document_context=document.context(),
    )
    assert playbook["source"]["format"] == "pdf"
    assert playbook["source"]["page_refs"] == [1, 2]
    assert playbook["source"]["document_sha256"] == document.sha256
    pages = {step.get("source_page") for step in playbook["phases"]}
    assert pages == {1, 2}
    assert any(step.get("command") == "nmap -sV target" for step in playbook["phases"])
    assert validate_playbook(playbook)["ok"]


def test_html_extraction_removes_boilerplate_and_preserves_order(tmp_path):
    path = tmp_path / "writeup.html"
    path.write_text(sample_html(), encoding="utf-8")
    document = extract_document(path, source_url="https://example.com/posts/sqli")
    assert document.format == "html"
    assert document.title == "SQL Injection Walkthrough"
    assert "Buy unnecessary things" not in document.markdown
    assert "Copyright and comments" not in document.markdown
    assert "alert(1)" not in document.markdown
    assert "Site header" not in document.markdown
    assert document.markdown.index("## Recon") < document.markdown.index("## Exploitation")
    assert "```bash" in document.markdown
    assert "OWASP" in document.markdown
    assert document.images and document.images[0]["alt"] == "Admin dashboard screenshot"
    assert "https://owasp.org/www-community/attacks/SQL_Injection" in document.links
    assert document.page_map == {}


def test_malformed_html_is_still_parsed(tmp_path):
    path = tmp_path / "broken.html"
    path.write_text(
        "<html><body><article><h1>Broken Writeup<h2>Recon<p>Inspect the target"
        "<pre><code>curl http://target</code></pre><p>Exploitation<p>Get the flag",
        encoding="utf-8",
    )
    document = extract_document(path)
    assert "Broken Writeup" in document.markdown
    assert "curl http://target" in document.markdown
    assert document.text_chars > 20


def test_scanned_pdf_reports_ocr_fallback(tmp_path):
    path = make_scanned_pdf(tmp_path / "scanned.pdf")
    document = extract_document(path)
    assert document.format == "pdf"
    assert any("OCR" in warning for warning in document.warnings)
    if document.ocr.get("available"):
        assert document.ocr.get("used") is True
        assert document.text_chars >= 20
    else:
        assert document.ocr.get("used") is False
        assert document.text_chars < 20


def test_corrupt_pdf_is_rejected(tmp_path):
    path = tmp_path / "corrupt.pdf"
    path.write_bytes(b"%PDF-1.4\nthis is not a real pdf")
    with pytest.raises(DocumentError) as exc:
        extract_document(path)
    assert exc.value.code in {"corrupt_pdf", "not_a_pdf"}


def test_ingest_single_pdf_and_html_are_searchable(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    pdf = make_pdf(
        tmp_path / "sqli.pdf",
        [[
            ("F1", "SQL Injection Login Bypass", 18),
            ("F1", "The login form is vulnerable to SQL injection.", 12),
            ("F1", "Exploitation", 14),
            ("F1", "Use a boolean payload to bypass authentication.", 12),
            ("F2", "curl -s http://target/login --data \"user=admin' OR 1=1 --\"", 10),
        ]],
    )
    html = tmp_path / "sqli.html"
    html.write_text(sample_html(), encoding="utf-8")
    for source in (pdf, html):
        report = ingest_document_path(store, source, category="web")
        assert report["ok"]
        assert report["imported"] == 1
        assert report["by_format"]
    results = store.search("SQL injection login bypass", category="web", kind="playbook", limit=5)
    assert results
    assert any("SQL Injection" in item["title"] for item in results)
    with store._connect() as conn:
        rows = conn.execute(
            "SELECT metadata_json FROM documents WHERE kind = 'playbook'"
        ).fetchall()
    formats = {
        json.loads(row["metadata_json"]).get("source", {}).get("format")
        for row in rows
    }
    assert {"pdf", "html"} <= formats
    second = ingest_document_path(store, pdf, category="web")
    assert second["cached"] == 1
    assert second["imported"] == 0


def _make_repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    (root / "web").mkdir(parents=True)
    (root / "LICENSE").write_text("MIT License\n", encoding="utf-8")
    (root / "web" / "writeup.md").write_text(
        "# Markdown Writeup\n\n"
        "## Exploitation\n\n"
        "This challenge exposes a command injection flaw in the upload form.\n"
        "Use the documented command and inspect the response.\n\n"
        "```bash\necho markdown\n```\n",
        encoding="utf-8",
    )
    make_pdf(
        root / "web" / "pdf-writeup.pdf",
        [[
            ("F1", "PDF Repository Writeup", 18),
            ("F1", "A PDF stored in the repository.", 12),
            ("F1", "Exploitation", 14),
            ("F1", "Run the documented command.", 12),
            ("F2", "id", 10),
        ]],
    )
    make_pdf(
        root / "web" / "pdf-writeup-2.pdf",
        [[
            ("F1", "Second PDF Writeup", 18),
            ("F1", "Another PDF stored in the repository.", 12),
            ("F1", "Solution", 14),
            ("F1", "Run the second documented command.", 12),
            ("F2", "whoami", 10),
        ]],
    )
    (root / "web" / "html-writeup.html").write_text(sample_html(), encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.name", "Test"], cwd=root, check=True)
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    subprocess.run(["git", "commit", "-qm", "fixture"], cwd=root, check=True)
    subprocess.run(
        ["git", "remote", "add", "origin", "https://github.com/example/writeups.git"],
        cwd=root,
        check=True,
    )
    return root


def test_repository_pdf_html_incremental_and_dedupe(tmp_path):
    root = _make_repo(tmp_path)
    store = PlaybookStore(settings(tmp_path))
    first = ingest_repository(store, root, mode="auto", limit=10)
    assert first["ok"]
    assert first["pdf_discovered"] == 2
    assert first["pdf_processed"] == 2
    assert first["html_discovered"] == 1
    assert first["html_processed"] == 1
    assert first["imported"] >= 4
    assert first["by_format"].get("pdf") == 2
    assert first["by_format"].get("html") == 1
    assert first["by_format"].get("markdown") == 1
    assert all(p["source"].startswith("https://github.com/example/writeups") for p in first["playbooks"])
    status = github_ingestion_status(store, limit=5)
    assert status["formats"].get("pdf", 0) >= 1
    assert status["formats"].get("html", 0) >= 1
    second = ingest_repository(store, root, mode="auto", limit=10)
    assert second["cached"] >= 4
    assert second["imported"] == 0
    # A duplicate PDF under another name is detected by content fingerprint
    # rather than creating a second playbook.
    shutil.copy2(root / "web" / "pdf-writeup.pdf", root / "web" / "pdf-copy.pdf")
    third = ingest_repository(store, root, mode="auto", limit=10)
    assert third["duplicates"] >= 1 or third["near_duplicates"] >= 1


def test_ingest_folder_and_reprocess_source(tmp_path):
    docs = tmp_path / "docs"
    docs.mkdir()
    make_pdf(
        docs / "one.pdf",
        [[
            ("F1", "Folder PDF Writeup", 18),
            ("F1", "A write-up in a local folder.", 12),
            ("F1", "Solution", 14),
            ("F1", "Run the command and inspect the output.", 12),
            ("F2", "echo folder", 10),
        ]],
    )
    (docs / "two.html").write_text(sample_html(), encoding="utf-8")
    store = PlaybookStore(settings(tmp_path))
    folder_report = ingest_folder(store, docs, category="web")
    assert folder_report["ok"]
    assert folder_report["imported"] >= 2
    source = add_source(store, str(docs), category="web")
    assert source["source"]["kind"] == "folder"
    tree = add_source(
        store,
        "https://github.com/example/writeups/tree/main/2026/web",
        enabled=False,
    )
    assert tree["source"]["kind"] == "repo"
    assert tree["source"]["value"] == "https://github.com/example/writeups"
    assert tree["source"]["include"] == "2026/web/*"
    sync = sync_sources(store, refresh=False, reset=False)
    assert sync["ok"]
    reprocessed = reprocess_source(store, source["source"]["source_id"])
    assert reprocessed["ok"]
    assert reprocessed["source_kind"] == "folder"


def test_ingest_url_uses_source_url(tmp_path):
    # Serve only this test directory.
    directory = tmp_path / "www"
    directory.mkdir()
    (directory / "writeup.html").write_text(sample_html(), encoding="utf-8")
    def handler(*args, **kwargs):
        return http.server.SimpleHTTPRequestHandler(
            *args, directory=str(directory), **kwargs
        )
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f"http://127.0.0.1:{server.server_address[1]}/writeup.html"
        store = PlaybookStore(settings(tmp_path))
        report = ingest_url(store, url, category="web")
        assert report["ok"]
        assert report["source"] == url
        assert report["format"] == "html"
        playbook = store.get_playbook(report["playbooks"][0]["id"])
        assert playbook["source"]["url"] == url
        assert playbook["source"]["format"] == "html"
        second = ingest_url(store, url, category="web")
        assert second["cached"] == 1
        assert second["imported"] == 0
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def test_long_html_writeup_preserves_sections_and_order(tmp_path):
    path = tmp_path / "long.html"
    sections = "".join(
        f"<h2>Step {index}</h2>"
        f"<p>This section documents SQL injection test number {index} with enough prose "
        f"to exercise the extractor and preserve article order.</p>"
        f"<pre><code class='language-bash'>curl -s http://target/item/{index}</code></pre>"
        for index in range(30)
    )
    path.write_text(
        f"<html><body><article><h1>Long HTML Writeup</h1>{sections}</article></body></html>",
        encoding="utf-8",
    )
    document = extract_document(path)
    assert document.text_chars > 3000
    assert document.markdown.count("## Step ") == 30
    positions = [document.markdown.index(f"## Step {index}\n") for index in (0, 15, 29)]
    assert positions == sorted(positions)
    assert document.markdown.count("```bash") == 30


def test_document_provenance_survives_revision_and_verified_merge(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    pdf = make_pdf(
        tmp_path / "provenance.pdf",
        [[
            ("F1", "Provenance Writeup", 18),
            ("F1", "A document with page references.", 12),
            ("F1", "Exploitation", 14),
            ("F1", "Run the documented command.", 12),
            ("F2", "echo provenance", 10),
        ]],
    )
    report = ingest_document_path(store, pdf, category="misc")
    assert report["imported"] == 1
    playbook = store.get_playbook(report["playbooks"][0]["id"])
    assert playbook["source"]["page_refs"] == [1]
    before_versions = len(store.list_playbook_versions(playbook["id"]))

    updated = store.save_playbook({**playbook, "description": playbook["description"] + " Revised."})
    assert updated["source"]["page_refs"] == [1]
    assert len(store.list_playbook_versions(playbook["id"])) > before_versions

    store.update_verification(
        playbook["id"],
        "verified",
        tested=True,
        evidence="Independent lab reproduction with exit code 0.",
    )
    incoming = dict(updated)
    incoming["source"] = {
        **updated["source"],
        "page_refs": [1, 2],
        "format": "pdf",
        "document_sha256": "b" * 64,
    }
    incoming["steps"] = [
        *updated["steps"],
        {"phase": "analysis", "action": "A newly reported document step."},
    ]
    merged = store.merge_playbook(
        store.get_playbook(playbook["id"]),
        incoming,
        source_url="https://example.com/duplicate.pdf",
    )
    merged_playbook = merged["playbook"]
    assert merged_playbook["validation_status"] == "verified"
    assert merged_playbook["source"]["page_refs"] == [1, 2]
    assert merged_playbook["source"]["document_sha256"] == "b" * 64
    assert merged_playbook["pending_review"]
    assert store.list_pending_reviews()


def test_github_release_assets_are_filtered_and_ingested(tmp_path, monkeypatch):
    store = PlaybookStore(settings(tmp_path))
    calls: list[str] = []

    def fake_api(path: str, token: str = ""):
        assert "releases" in path
        return [
            {
                "tag_name": "v1",
                "assets": [
                    {"name": "writeup.pdf", "size": 100, "browser_download_url": "https://example.com/writeup.pdf"},
                    {"name": "notes.txt", "size": 10, "browser_download_url": "https://example.com/notes.txt"},
                    {"name": "huge.html", "size": 999_999_999, "browser_download_url": "https://example.com/huge.html"},
                ],
            }
        ]

    def fake_ingest(store_arg, url, **kwargs):
        calls.append(url)
        return {"ok": True, "imported": 1, "discovered": 1, "source": url}

    monkeypatch.setattr(ingestion_module, "_github_api", fake_api)
    monkeypatch.setattr(ingestion_module, "ingest_url", fake_ingest)
    report = ingest_github_release_assets(
        store,
        "https://github.com/example/writeups",
        max_document_mb=1,
    )
    assert report["ok"]
    assert report["assets_discovered"] == 1
    assert calls == ["https://example.com/writeup.pdf"]
    assert report["totals"]["imported"] == 1


def test_password_protected_pdf_is_rejected(tmp_path):
    from pypdf import PdfReader, PdfWriter

    source = make_pdf(
        tmp_path / "plain.pdf",
        [[("F1", "Protected Writeup", 18), ("F1", "Secret body.", 12)]],
    )
    writer = PdfWriter()
    for page in PdfReader(str(source)).pages:
        writer.add_page(page)
    writer.encrypt("secret")
    protected = tmp_path / "protected.pdf"
    with protected.open("wb") as handle:
        writer.write(handle)
    with pytest.raises(DocumentError) as exc:
        extract_document(protected)
    assert exc.value.code == "password_protected_pdf"


def test_force_reprocess_updates_document_source_references(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    pdf = make_pdf(
        tmp_path / "reprocess.pdf",
        [[
            ("F1", "Reprocess Writeup", 18),
            ("F1", "A document that will be re-extracted.", 12),
            ("F1", "Exploitation", 14),
            ("F1", "Run the documented command.", 12),
            ("F2", "id", 10),
        ]],
    )
    first = ingest_document_path(store, pdf, category="misc")
    playbook = store.get_playbook(first["playbooks"][0]["id"])
    tampered = {
        **playbook,
        "source": {**playbook["source"], "page_refs": [99], "location": {"pages": [99]}},
    }
    store.save_playbook(tampered)
    assert store.get_playbook(playbook["id"])["source"]["page_refs"] == [99]
    second = ingest_document_path(store, pdf, category="misc", force=True)
    assert second["imported"] + second["updated"] + second["merged"] >= 1
    refreshed = store.get_playbook(playbook["id"])
    assert refreshed["source"]["page_refs"] == [1]
    assert refreshed["source"]["format"] == "pdf"


def test_github_folder_urls_are_scoped():
    base, folder = split_github_folder_url(
        "https://github.com/example/writeups/tree/main/2026/web"
    )
    assert base == "https://github.com/example/writeups"
    assert folder == "2026/web"
    base, folder = split_github_folder_url("https://github.com/example/writeups/tree/main")
    assert base == "https://github.com/example/writeups"
    assert folder == ""


def test_multiline_and_truncated_flags_are_redacted():
    from ctf_hunter_mcp.playbooks import redact_flags

    wrapped = "reward: nDCTF{aa0f350d4\n    3b463e50820}\nend"
    assert "aa0f350d4" not in redact_flags(wrapped)
    truncated = "Documented artifact:\n(174, 'picoCTF{3asY_P3a5y40407786\")"
    cleaned = redact_flags(truncated)
    assert "3asY_P3a5y40407786" not in cleaned
    assert "<REDACTED_FLAG>" in cleaned
    code = "else{\n    console.log('fail')\n}"
    assert redact_flags(code) == code
    from ctf_hunter_mcp.playbooks import redact_flag_tokens
    assert redact_flag_tokens("PREFIX{token_one_token_two}") == "PREFIX{token_one_token_two}"
    assert redact_flag_tokens("picoCTF{real_flag}") == "<REDACTED_FLAG>"


def test_deep_html_does_not_exceed_recursion_limit(tmp_path):
    path = tmp_path / "deep.html"
    path.write_text(
        "<html><body><article><h1>Deep Writeup</h1>"
        + "<div>" * 200
        + "<p>Deep content with enough text to parse.</p>"
        + "</div>" * 200
        + "</article></body></html>",
        encoding="utf-8",
    )
    document = extract_document(path)
    assert document.format == "html"
    assert "Deep Writeup" in document.markdown


def test_mixed_case_flag_prefixes_are_redacted():
    from ctf_hunter_mcp.playbooks import redact_flags

    value = "cvpbPGS{arkg_gvzr_V'yy_gel_2_ebhaqf_bs_ebg13_GYpXOHqX}"
    cleaned = redact_flags(value)
    assert "cvpbPGS" not in cleaned
    assert "<REDACTED_FLAG>" in cleaned
