"""Persistent GitHub ingestion sources and incremental sync orchestration."""

from __future__ import annotations

import hashlib
import json
import logging
import os
import time
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from .ingestion import (
    clone_github_repository,
    ingest_document_path,
    ingest_folder,
    ingest_github_account,
    ingest_repository,
    ingest_url,
    split_github_folder_url,
)
from .playbooks import PlaybookError, PlaybookStore

LOG = logging.getLogger(__name__)
LOCK_STALE_SECONDS = 6 * 60 * 60


def _now_iso() -> str:
    from datetime import datetime, timezone

    return datetime.now(timezone.utc).isoformat()


def _sources_path(store: PlaybookStore) -> Path:
    directory = store.settings.data_dir / "ingestion"
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "sources.json"


def _source_id(kind: str, value: str) -> str:
    digest = hashlib.sha1(f"{kind}:{value}".encode("utf-8")).hexdigest()[:12]
    return f"src-{digest}"


def _load_sources(store: PlaybookStore) -> dict[str, Any]:
    path = _sources_path(store)
    if not path.is_file():
        return {"version": 1, "updated_at": _now_iso(), "sources": []}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        LOG.warning("invalid ingestion source registry: %s", path)
        return {"version": 1, "updated_at": _now_iso(), "sources": []}
    if not isinstance(data, dict) or not isinstance(data.get("sources"), list):
        return {"version": 1, "updated_at": _now_iso(), "sources": []}
    return data


def _save_sources(store: PlaybookStore, data: dict[str, Any]) -> Path:
    path = _sources_path(store)
    data["version"] = 1
    data["updated_at"] = _now_iso()
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    temp.replace(path)
    return path


def _infer_kind(value: str, kind: str = "") -> str:
    value = (value or "").strip()
    if kind in {"account", "repo", "url", "file", "folder"}:
        return kind
    if value.startswith("https://github.com/") and value.rstrip("/").count("/") == 4:
        return "repo"
    if value.startswith(("http://", "https://")):
        return "url"
    path = Path(value).expanduser()
    if path.is_dir():
        return "folder"
    if path.is_file():
        return "file"
    return "account"


def list_sources(store: PlaybookStore, *, enabled_only: bool = False) -> dict[str, Any]:
    data = _load_sources(store)
    sources = data["sources"]
    if enabled_only:
        sources = [item for item in sources if item.get("enabled", True)]
    return {
        "ok": True,
        "count": len(sources),
        "sources": sources,
        "path": str(_sources_path(store)),
    }


def add_source(
    store: PlaybookStore,
    value: str,
    *,
    kind: str = "",
    category: str = "",
    force_category: str = "",
    mode: str = "auto",
    limit: int = 10,
    max_repos: int = 20,
    max_repo_kb: int = 50_000,
    include: str = "",
    include_scripts: bool = False,
    include_root_readme: bool = False,
    include_documents: bool = True,
    max_document_mb: int = 50,
    max_document_pages: int = 200,
    ocr: str = "auto",
    enabled: bool = True,
    note: str = "",
) -> dict[str, Any]:
    value = (value or "").strip()
    if not value:
        raise PlaybookError("source value is required")
    if value.startswith("https://github.com/") and "/tree/" in value:
        value, folder = split_github_folder_url(value)
        kind = "repo"
        if folder and not include:
            include = f"{folder}/*"
    kind = _infer_kind(value, kind)
    if kind == "account":
        if not value.replace("-", "").isalnum():
            raise PlaybookError("invalid GitHub account name")
    elif kind == "repo":
        if not value.startswith("https://github.com/"):
            raise PlaybookError("repository sources must be https://github.com URLs")
    elif kind == "url":
        parsed = urlparse(value)
        if parsed.scheme not in {"http", "https"} or not parsed.hostname:
            raise PlaybookError("URL sources must be http(s) URLs")
    elif kind in {"file", "folder"}:
        path = Path(value).expanduser().resolve()
        if kind == "file" and not path.is_file():
            raise PlaybookError(f"source file not found: {path}")
        if kind == "folder" and not path.is_dir():
            raise PlaybookError(f"source folder not found: {path}")
        value = str(path)
    if mode not in {"auto", "writeup", "technique"}:
        raise PlaybookError("mode must be auto, writeup, or technique")
    data = _load_sources(store)
    source_id = _source_id(kind, value.rstrip("/"))
    record = {
        "source_id": source_id,
        "kind": kind,
        "value": value.rstrip("/"),
        "category": category,
        "force_category": force_category,
        "mode": mode,
        "limit": max(0, int(limit)),
        "max_repos": max(1, min(int(max_repos), 50)),
        "max_repo_kb": max(1024, int(max_repo_kb)),
        "include": include,
        "include_scripts": bool(include_scripts),
        "include_root_readme": bool(include_root_readme),
        "include_documents": bool(include_documents),
        "max_document_mb": max(1, min(int(max_document_mb), 500)),
        "max_document_pages": max(1, min(int(max_document_pages), 2000)),
        "ocr": ocr if ocr in {"auto", "never", "force"} else "auto",
        "enabled": bool(enabled),
        "note": note,
        "added_at": _now_iso(),
        "last_synced_at": "",
        "last_status": "never",
        "last_report": "",
        "last_commit": "",
        "last_errors": 0,
    }
    existing = next(
        (item for item in data["sources"] if item.get("source_id") == source_id),
        None,
    )
    if existing:
        record["added_at"] = existing.get("added_at") or record["added_at"]
        record["last_synced_at"] = existing.get("last_synced_at", "")
        record["last_status"] = existing.get("last_status", "never")
        record["last_report"] = existing.get("last_report", "")
        record["last_commit"] = existing.get("last_commit", "")
        record["last_errors"] = existing.get("last_errors", 0)
        if not note:
            record["note"] = existing.get("note", "")
        data["sources"] = [
            record if item.get("source_id") == source_id else item
            for item in data["sources"]
        ]
        action = "updated"
    else:
        data["sources"].append(record)
        action = "added"
    path = _save_sources(store, data)
    return {"ok": True, "action": action, "source": record, "path": str(path)}


def remove_source(store: PlaybookStore, source_id: str) -> dict[str, Any]:
    data = _load_sources(store)
    before = len(data["sources"])
    data["sources"] = [
        item for item in data["sources"] if item.get("source_id") != source_id
    ]
    if len(data["sources"]) == before:
        raise PlaybookError(f"source not found: {source_id}")
    path = _save_sources(store, data)
    return {"ok": True, "removed": source_id, "path": str(path)}


def _acquire_lock(store: PlaybookStore) -> Path:
    directory = store.settings.data_dir / "ingestion"
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "sync.lock"
    if path.exists():
        try:
            age = time.time() - path.stat().st_mtime
        except OSError:
            age = LOCK_STALE_SECONDS + 1
        if age < LOCK_STALE_SECONDS:
            raise PlaybookError("another ingestion sync is already running")
        path.unlink(missing_ok=True)
    try:
        descriptor = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise PlaybookError("another ingestion sync is already running") from exc
    with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
        handle.write(json.dumps({"pid": os.getpid(), "started_at": _now_iso()}))
    return path


def reprocess_source(
    store: PlaybookStore,
    source_id: str,
    *,
    dry_run: bool = False,
    refresh: bool = True,
) -> dict[str, Any]:
    """Force a source to re-extract even when its content hash is unchanged."""
    data = _load_sources(store)
    source = next(
        (item for item in data.get("sources", []) if item.get("source_id") == source_id),
        None,
    )
    if not source:
        raise PlaybookError(f"source not found: {source_id}")
    report = sync_sources(
        store,
        source_ids=[source_id],
        refresh=refresh,
        dry_run=dry_run,
        reset=True,
    )
    report["reprocessed_source"] = source_id
    report["source_kind"] = source.get("kind")
    report["source_value"] = source.get("value")
    return report


def sync_sources(
    store: PlaybookStore,
    *,
    source_ids: list[str] | None = None,
    refresh: bool = True,
    dry_run: bool = False,
    reset: bool = False,
    token: str = "",
) -> dict[str, Any]:
    """Sync configured sources using checkpoints and source-level state."""
    started = time.time()
    lock = _acquire_lock(store)
    data = _load_sources(store)
    selected = [
        item
        for item in data["sources"]
        if item.get("enabled", True)
        and (not source_ids or item.get("source_id") in source_ids)
    ]
    results: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []
    try:
        for source in selected:
            source_started = time.time()
            entry: dict[str, Any] = {
                "source_id": source.get("source_id"),
                "kind": source.get("kind"),
                "value": source.get("value"),
            }
            try:
                if source.get("kind") == "account":
                    report = ingest_github_account(
                        store,
                        source["value"],
                        max_repos=int(source.get("max_repos", 20)),
                        limit_per_repo=int(source.get("limit", 10)),
                        max_repo_kb=int(source.get("max_repo_kb", 50_000)),
                        category=source.get("category", ""),
                        force_category=source.get("force_category", ""),
                        mode=source.get("mode", "auto"),
                        include=source.get("include", ""),
                        include_scripts=bool(source.get("include_scripts", False)),
                        include_root_readme=bool(source.get("include_root_readme", False)),
                        include_documents=bool(source.get("include_documents", True)),
                        max_document_mb=int(source.get("max_document_mb", 50)),
                        max_document_pages=int(source.get("max_document_pages", 200)),
                        ocr=source.get("ocr", "auto"),
                        dry_run=dry_run,
                        reset=reset,
                        refresh=refresh,
                        token=token,
                    )
                    source["last_commit"] = ",".join(
                        str(item.get("commit", ""))
                        for item in report.get("repos", [])
                        if item.get("commit")
                    )[:500]
                elif source.get("kind") == "repo":
                    checkout = clone_github_repository(
                        source["value"],
                        store.settings.data_dir / "ingestion" / "repos",
                        refresh=refresh,
                    )
                    report = ingest_repository(
                        store,
                        checkout,
                        limit=int(source.get("limit", 10)),
                        category=source.get("category", ""),
                        force_category=source.get("force_category", ""),
                        mode=source.get("mode", "auto"),
                        include=source.get("include", ""),
                        include_scripts=bool(source.get("include_scripts", False)),
                        include_root_readme=bool(source.get("include_root_readme", False)),
                        include_documents=bool(source.get("include_documents", True)),
                        max_document_mb=int(source.get("max_document_mb", 50)),
                        max_document_pages=int(source.get("max_document_pages", 200)),
                        ocr=source.get("ocr", "auto"),
                        dry_run=dry_run,
                        reset=reset,
                    )
                    source["last_commit"] = str(report.get("commit", ""))
                elif source.get("kind") == "folder":
                    report = ingest_folder(
                        store,
                        source["value"],
                        category=source.get("category", ""),
                        force_category=source.get("force_category", ""),
                        mode=source.get("mode", "auto"),
                        include=source.get("include", ""),
                        limit=int(source.get("limit", 50)),
                        include_documents=bool(source.get("include_documents", True)),
                        include_scripts=bool(source.get("include_scripts", False)),
                        max_document_mb=int(source.get("max_document_mb", 50)),
                        max_document_pages=int(source.get("max_document_pages", 200)),
                        ocr=source.get("ocr", "auto"),
                        dry_run=dry_run,
                        reset=reset,
                    )
                elif source.get("kind") == "file":
                    report = ingest_document_path(
                        store,
                        source["value"],
                        category=source.get("category", ""),
                        force_category=source.get("force_category", ""),
                        mode=source.get("mode", "writeup"),
                        ocr=source.get("ocr", "auto"),
                        max_document_mb=int(source.get("max_document_mb", 50)),
                        max_document_pages=int(source.get("max_document_pages", 200)),
                        dry_run=dry_run,
                        reset=reset,
                    )
                elif source.get("kind") == "url":
                    report = ingest_url(
                        store,
                        source["value"],
                        category=source.get("category", ""),
                        force_category=source.get("force_category", ""),
                        mode=source.get("mode", "writeup"),
                        ocr=source.get("ocr", "auto"),
                        max_document_mb=int(source.get("max_document_mb", 50)),
                        max_document_pages=int(source.get("max_document_pages", 200)),
                        dry_run=dry_run,
                        reset=reset,
                    )
                else:
                    raise PlaybookError(f"unsupported source kind: {source.get('kind')}")
                entry["report"] = report
                entry["totals"] = report.get("totals") or {
                    key: report.get(key, 0)
                    for key in (
                        "discovered",
                        "writeups_processed",
                        "candidates",
                        "techniques_created",
                        "techniques_updated",
                        "imported",
                        "updated",
                        "merged",
                        "near_duplicates",
                        "duplicates",
                        "unverified",
                        "rejected",
                        "static_checked",
                        "static_passed",
                        "static_failed",
                    )
                }
                source["last_status"] = "ok" if report.get("ok", True) else "partial"
                source["last_errors"] = len(report.get("errors") or [])
            except Exception as exc:  # noqa: BLE001
                entry["error"] = f"{type(exc).__name__}: {exc}"
                source["last_status"] = "failed"
                source["last_errors"] = int(source.get("last_errors", 0)) + 1
                errors.append(
                    {
                        "source_id": source.get("source_id"),
                        "kind": source.get("kind"),
                        "value": source.get("value"),
                        "error": str(exc),
                    }
                )
                LOG.exception("source sync failed: %s", source.get("value"))
            source["last_synced_at"] = _now_iso()
            entry["elapsed_seconds"] = round(time.time() - source_started, 2)
            results.append(entry)
        _save_sources(store, data)
        totals: dict[str, int] = {}
        for entry in results:
            for key, value in (entry.get("totals") or {}).items():
                if isinstance(value, (int, float)):
                    totals[key] = totals.get(key, 0) + int(value)
        report = {
            "ok": not errors,
            "sources_configured": len(selected),
            "sources_synced": len(results) - len(errors),
            "sources_failed": len(errors),
            "results": results,
            "errors": errors,
            "totals": totals,
            "elapsed_seconds": round(time.time() - started, 2),
            "dry_run": dry_run,
            "refresh": refresh,
        }
        try:
            report_dir = store.settings.reports_dir
            report_dir.mkdir(parents=True, exist_ok=True)
            path = report_dir / f"github-sync-{int(time.time())}.json"
            path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
            report["report_path"] = str(path)
        except OSError as exc:
            report["report_error"] = str(exc)
        return report
    finally:
        lock.unlink(missing_ok=True)
