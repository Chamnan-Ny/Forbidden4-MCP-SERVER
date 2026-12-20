"""Write-up registry dedupe, auto-category, ingest jobs, and registry backfill."""

from __future__ import annotations

import hashlib
import time

import pytest

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.playbooks import (
    PlaybookError,
    PlaybookStore,
    canonical_writeup_url,
    infer_writeup_category,
)


def settings(tmp_path):
    return Settings(
        workspace=tmp_path,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


CRYPTO = (
    "# RSA oracles\n\n"
    "We recover the RSA modulus factors with a padding oracle. The AES-CBC "
    "cipher leaks a nonce; combine the prime, modulus and signature to decrypt.\n"
)


def test_canonical_url_strips_anchor_and_tracking():
    url = "HTTPS://Example.COM/writeup/?utm_source=x&a=1&fbclid=zz#section"
    assert canonical_writeup_url(url) == "https://example.com/writeup?a=1"
    assert canonical_writeup_url("not a url") == ""


def test_registry_skips_duplicate_url_and_hash(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    first = _write(
        tmp_path / "a.md",
        "---\nurl: https://example.com/writeup?utm_source=feed\n---\n"
        "# Blind SQLi\n\n" + "Use a union select and sql injection in the login form.\n" * 8,
    )
    same_url = _write(
        tmp_path / "b.md",
        "---\nurl: https://example.com/writeup#comments\n---\n"
        "# Different body\n\n" + "Totally different notes about http headers and cookies.\n" * 8,
    )
    same_body = _write(
        tmp_path / "c.md",
        "# Blind SQLi\n\n" + "Use a union select and sql injection in the login form.\n" * 8,
    )
    result = store.ingest_writeup_detailed(first)
    assert result["status"] == "ingested"
    assert result["registry"]["url_key"] == "https://example.com/writeup"
    chunks = len(result["chunks"])
    assert chunks >= 1

    dup_url = store.ingest_writeup_detailed(same_url)
    assert dup_url["status"] == "duplicate_url"
    assert dup_url["duplicate"] is True
    assert dup_url["duplicate_of"]["source"] == str(first.resolve())
    assert dup_url["chunks"] == []

    dup_hash = store.ingest_writeup_detailed(same_body)
    assert dup_hash["status"] == "duplicate_hash"
    assert dup_hash["duplicate_of"]["source"] == str(first.resolve())

    # Same path may always be re-indexed (idempotent update, not a duplicate).
    again = store.ingest_writeup_detailed(first)
    assert again["status"] == "updated"

    # Registry lookup works from any URL variant and by title.
    hit = store.lookup_writeup(url="https://example.com/writeup/?utm_medium=mail")
    assert hit["match"] is True
    assert hit["matches"][0]["source"] == str(first.resolve())
    by_title = store.lookup_writeup(title="Blind SQLi")
    assert by_title["match"] is True
    assert store.writeup_registry_stats()["entries"] == 1


def test_auto_category_and_front_matter(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    crypto_file = _write(tmp_path / "mixed" / "notes.md", CRYPTO)
    assert infer_writeup_category(CRYPTO) == "crypto"
    result = store.ingest_writeup_detailed(crypto_file, category="auto")
    assert result["category"] == "crypto"
    assert result["chunks"][0]["doc_id"].startswith("writeup:")

    # A path label beats body keywords.
    path_file = _write(tmp_path / "web" / "x.md", CRYPTO)
    path_result = store.ingest_writeup_detailed(path_file, category="auto")
    assert path_result["category"] == "web"

    # Front matter supplies category, URL, and event id when no category is passed.
    fm_file = _write(
        tmp_path / "misc" / "fm.md",
        "---\ntitle: \"FM Web Note\"\ncategory: web\n"
        "url: https://example.org/fm-note\nevent_id: 77\n---\n"
        "# FM Web Note\n\nAn http login form with sql injection.\n" * 4,
    )
    fm_result = store.ingest_writeup_detailed(fm_file)
    assert fm_result["category"] == "web"
    assert fm_result["registry"]["event_id"] == "77"
    assert fm_result["registry"]["url_key"] == "https://example.org/fm-note"


def test_ingest_jobs_are_visible_and_stale(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    job_id = store.start_ingest_job(
        "ingest_writeup_batch", kind="writeup_batch", params={"folder": "/x"}, total=3
    )
    store.update_ingest_job(job_id, processed=1, ingested=1, progress={"processed": 1})
    job = store.get_ingest_job(job_id)
    assert job["job_id"] == job_id
    assert job["active"] is True and job["stale"] is False
    assert "@" in job["owner"] and ":" in job["owner"]
    assert job["params"] == {"folder": "/x"}
    assert job["progress"] == {"processed": 1}
    assert store.list_ingest_jobs(active_only=True)[0]["job_id"] == job_id

    store.finish_ingest_job(job_id, "completed", processed=3, ingested=2, skipped=1)
    done = store.get_ingest_job(job_id)
    assert done["status"] == "completed" and done["finished_at"]
    assert done["active"] is False

    # A running row whose heartbeat is old is reported stale, not active.
    old_id = store.start_ingest_job("ingest_local_folder", kind="folder", total=1)
    with store._connect() as conn:
        conn.execute(
            "UPDATE ingest_jobs SET updated_at = '2020-01-01T00:00:00+00:00' WHERE job_id = ?",
            (old_id,),
        )
    stale = store.get_ingest_job(old_id)
    assert stale["status"] == "running" and stale["stale"] is True and stale["active"] is False
    assert all(item["job_id"] != old_id for item in store.list_ingest_jobs(active_only=True))


def test_backfill_registry_from_legacy_documents(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    source = _write(
        tmp_path / "legacy.md",
        "---\nurl: https://legacy.example/writeup\ncategory: reverse\n---\n"
        "# Legacy reversing\n\nDecompile the binary with ghidra and inspect the bytecode.\n" * 4,
    )
    store._upsert(
        doc_id="writeup:deadbeef0000:1",
        kind="writeup",
        title="Legacy reversing",
        category="reverse",
        source=str(source),
        body=source.read_text(encoding="utf-8"),
        metadata={"path": str(source)},
    )
    result = store.rebuild_writeup_registry()
    assert result["registered"] == 1
    assert result["registry_entries"] == 1
    hit = store.lookup_writeup(url="https://legacy.example/writeup")
    assert hit["match"] is True
    assert hit["matches"][0]["source"] == str(source.resolve())
    assert hit["matches"][0]["category"] == "reverse"
    # Idempotent second run updates instead of duplicating.
    second = store.rebuild_writeup_registry()
    assert second["updated"] == 1
    assert second["registry_entries"] == 1


def test_batch_tool_reports_duplicates_and_job(tools, tmp_path):
    folder = tmp_path / "batch"
    _write(folder / "unique.md", "# Unique one\n\n" + "SQL injection via union select in a login form.\n" * 8)
    _write(folder / "dup.md", "# Unique one\n\n" + "SQL injection via union select in a login form.\n" * 8)
    _write(folder / "other.md", "# Other\n\n" + "AES-CBC padding oracle on an RSA modulus.\n" * 8)
    result = tools.ingest_writeup_batch(folder=str(folder), category="auto")
    assert result["ok"] is True
    assert result["count"] == 3
    assert result["ingested"] == 2
    assert result["skipped"] == 1
    assert result["duplicates"][0]["status"] in {"duplicate_hash", "duplicate_url"}
    assert result["job_id"]
    job = tools.get_ingest_job(result["job_id"])["job"]
    assert job["status"] == "completed"
    assert job["processed"] == 3 and job["ingested"] == 2 and job["skipped"] == 1
    assert tools.list_ingest_jobs(limit=5)["count"] >= 1
    assert tools.lookup_writeup(title="Other")["match"] is True
    assert tools.writeup_registry_stats()["entries"] == 2


def test_auto_backfill_runs_once_when_registry_empty(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    source = _write(
        tmp_path / "legacy_auto.md",
        "---\nurl: https://auto.example/writeup\ncategory: crypto\n---\n"
        "# Auto backfill\n\nRSA modulus and AES cipher with a padding oracle.\n" * 4,
    )
    store._upsert(
        doc_id="writeup:autoprefix00:1",
        kind="writeup",
        title="Auto backfill",
        category="crypto",
        source=str(source),
        body=source.read_text(encoding="utf-8"),
        metadata={"path": str(source)},
    )
    assert store.maybe_autobackfill_registry() is True
    for _ in range(100):
        if store.lookup_writeup(url="https://auto.example/writeup")["match"]:
            break
        time.sleep(0.05)
    assert store.lookup_writeup(url="https://auto.example/writeup")["match"] is True
    assert store._meta_get("writeup_registry_backfill").startswith("done|")
    # Claiming again after completion must be refused (one-time backfill).
    assert store.maybe_autobackfill_registry() is False


def test_prune_duplicates_dry_run_then_confirm(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    first = _write(
        tmp_path / "canonical.md",
        "---\nurl: https://example.com/canonical\n---\n"
        "# Canonical\n\n" + "RSA modulus and AES cipher with a padding oracle.\n" * 8,
    )
    result = store.ingest_writeup_detailed(first)
    canonical_hash = result["content_hash"]
    canonical_id = result["registry"]["id"]

    second = _write(
        tmp_path / "duplicate.md",
        "# Duplicate\n\n" + "RSA modulus and AES cipher with a padding oracle.\n" * 8,
    )
    prefix = f"writeup:{hashlib.sha1(str(second.resolve()).encode()).hexdigest()[:12]}"
    store._upsert(
        doc_id=f"{prefix}:1",
        kind="writeup",
        title="Duplicate",
        category="crypto",
        source=str(second.resolve()),
        body=second.read_text(encoding="utf-8"),
        metadata={"path": str(second.resolve())},
    )
    with store._connect() as conn:
        store._register_writeup(
            conn,
            url="https://example.com/duplicate",
            content_hash=canonical_hash,
            title="Duplicate",
            title_key="duplicate",
            category="crypto",
            source=str(second.resolve()),
            doc_prefix=prefix,
            chunks=1,
        )
        conn.commit()

    dry = store.prune_writeup_duplicates(dry_run=True)
    assert dry["duplicate_groups"] == 1
    assert dry["duplicate_sources_to_prune"] == 1
    assert dry["documents_matched"] == 1
    assert dry["documents_removed"] == 0
    assert dry["duplicate_sources_marked"] == 0
    with store._connect() as conn:
        assert conn.execute(
            "SELECT COUNT(*) FROM documents WHERE source = ?", (str(second.resolve()),)
        ).fetchone()[0] == 1

    with pytest.raises(PlaybookError):
        store.prune_writeup_duplicates(dry_run=False, confirm=False)

    done = store.prune_writeup_duplicates(dry_run=False, confirm=True)
    assert done["duplicate_sources_marked"] == 1
    assert done["documents_removed"] == 1
    with store._connect() as conn:
        assert conn.execute(
            "SELECT COUNT(*) FROM documents WHERE source = ?", (str(second.resolve()),)
        ).fetchone()[0] == 0
        dup_row = conn.execute(
            "SELECT duplicate_of FROM writeup_registry WHERE source = ?",
            (str(second.resolve()),),
        ).fetchone()
    assert dup_row["duplicate_of"] == str(canonical_id)
    assert store.writeup_registry_stats()["duplicate_sources"] == 1
    # Canonical source is unaffected and still found first.
    assert store.lookup_writeup(url="https://example.com/canonical")["match"] is True
    second_run = store.prune_writeup_duplicates(dry_run=True)
    assert second_run["duplicate_sources_to_prune"] == 0
