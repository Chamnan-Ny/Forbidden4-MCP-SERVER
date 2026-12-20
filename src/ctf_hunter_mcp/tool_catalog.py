"""Live MCP tool catalog helpers: lookup, deprecation metadata, and hiding."""

from __future__ import annotations

import fnmatch
import os
import re
from typing import Any

# True aliases kept for compatibility. They stay callable unless
# CTF_HUNTER_HIDE_DEPRECATED_TOOLS=1, but are labelled in the catalog.
DEPRECATED_TOOL_ALIASES: dict[str, str] = {
    "record_execution": "record_playbook_outcome",
}

# Internal helpers (underscore-prefixed) are hidden from tool discovery by
# default; set CTF_HUNTER_EXPOSE_INTERNAL_TOOLS=1 to expose them.
INTERNAL_TOOL_NAMES: frozenset[str] = frozenset({"_skill_status"})

# Curated surface for CTF_HUNTER_TOOL_PROFILE=core: orchestration, evidence,
# knowledge/RAG, ingestion, specialists, and execution entrypoints. Low-level
# category-specific helpers stay available in the default "full" profile.
CORE_TOOL_NAMES: frozenset[str] = frozenset({
    "get_server_status", "search_tool_catalog", "integrations_status",
    "readiness_report", "toolchain_status",
    "submit_challenge", "list_challenges", "get_challenge", "delete_challenge",
    "inspect_challenge_files", "inspect_challenge_file", "classify_challenge",
    "analyze_challenge", "generate_solving_strategy", "start_autonomous_solve",
    "get_solving_status", "stop_autonomous_solve", "verify_flag",
    "generate_writeup", "list_findings", "record_finding",
    "analyze_tool_results", "extract_flags", "list_flag_candidates",
    "flag_provenance", "check_flag_platform", "submit_flag_ctfd",
    "evidence_log", "attach_evidence", "execute_ctf_workflow",
    "search_knowledge", "search_playbooks", "retrieve_playbooks",
    "list_knowledge", "list_playbooks", "get_playbook", "ingest_playbook",
    "ingest_writeup", "ingest_writeup_batch", "ingest_local_folder",
    "ingest_document", "ingest_github_repository", "ingest_github_account",
    "get_ingestion_status", "list_ingest_jobs", "get_ingest_job",
    "lookup_writeup", "writeup_registry_stats", "rebuild_writeup_registry",
    "prune_writeup_duplicates", "list_ingestion_sources",
    "add_ingestion_source", "sync_ingestion_sources",
    "remove_ingestion_source", "index_knowledge", "knowledge_quality_report",
    "record_playbook_outcome", "run_playbook_step", "learn_from_solve",
    "list_skills", "get_skill", "run_skill", "sync_skills",
    "list_specialists", "recommend_specialists", "search_specialist_tools",
    "call_specialist_tool", "specialist_health", "stop_specialist",
    "run_solver", "run_technique", "browser_automation", "local_oracle",
    "investigation_status", "investigation_bootstrap",
    "investigation_next_actions", "list_hypotheses", "add_hypothesis",
    "update_hypothesis", "record_intermediate_secret", "list_intermediate_secrets",
    "record_stage_state", "list_stage_state", "attack_tree_plan",
    "skill_manager_status", "skill_activate", "skill_validate",
    "skill_dependencies", "skill_hierarchy", "skill_weaknesses",
    "tool_capabilities", "tool_alternatives", "install_tool", "resource_status",
    "adaptive_budget", "model_router_status", "route_model",
    "benchmark_model_profiles", "record_model_outcome", "evaluation_cases",
    "run_evaluation_suite", "evaluation_report",
})

# Optional lazy/deferred surface: CTF_HUNTER_TOOL_PROFILE=deferred keeps the
# core orchestration surface plus this gateway tool; the long tail is removed
# from the advertised tool list but remains searchable and callable through
# call_deferred_tool.
DEFERRED_PROFILES: frozenset[str] = frozenset({"deferred", "lazy", "compact"})
# Lightweight profile for context-limited clients: a minimal workflow surface
# plus the deferred gateway for the long tail.
LITE_PROFILES: frozenset[str] = frozenset({"lite", "minimal"})
LITE_TOOL_NAMES: frozenset[str] = frozenset({
    "get_server_status", "search_tool_catalog", "readiness_report",
    "submit_challenge", "list_challenges", "get_challenge", "inspect_challenge_files",
    "classify_challenge", "analyze_challenge", "generate_solving_strategy",
    "start_autonomous_solve", "get_solving_status", "stop_autonomous_solve",
    "verify_flag", "generate_writeup", "list_findings", "record_finding",
    "extract_flags", "list_flag_candidates", "evidence_log", "attach_evidence",
    "investigation_status", "investigation_bootstrap", "investigation_next_actions",
    "attack_tree_plan", "list_hypotheses", "add_hypothesis", "update_hypothesis",
    "record_stage_state", "list_stage_state", "skill_activate", "skill_validate",
    "run_solver", "run_technique", "search_knowledge", "search_playbooks",
    "retrieve_playbooks", "list_skills", "get_skill", "run_skill",
    "tool_capabilities", "model_router_status", "route_model",
    "run_evaluation_suite", "evaluation_cases",
    "call_deferred_tool",
})
DEFERRED_GATEWAY_TOOL = "call_deferred_tool"
DEFERRED_TOOLS: dict[str, Any] = {}

# Last hygiene pass, for status reporting.
HYGIENE_STATE: dict[str, Any] = {"marked": [], "hidden": [], "deferred": []}


def _truthy(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "on"}


def hidden_by_policy(name: str) -> str:
    """Return a reason if the tool should be hidden by environment policy."""
    profile = os.environ.get("CTF_HUNTER_TOOL_PROFILE", "full").strip().lower() or "full"
    if (
        name in INTERNAL_TOOL_NAMES
        and not _truthy(os.environ.get("CTF_HUNTER_EXPOSE_INTERNAL_TOOLS", ""))
    ):
        return "internal"
    exact = {
        item.strip()
        for item in os.environ.get("CTF_HUNTER_HIDE_TOOLS", "").split(",")
        if item.strip()
    }
    if name in exact:
        return "CTF_HUNTER_HIDE_TOOLS"
    patterns = [
        item.strip()
        for item in os.environ.get("CTF_HUNTER_HIDE_TOOL_PATTERNS", "").split(",")
        if item.strip()
    ]
    if any(fnmatch.fnmatchcase(name, pattern) for pattern in patterns):
        return "CTF_HUNTER_HIDE_TOOL_PATTERNS"
    if profile in LITE_PROFILES:
        if name in LITE_TOOL_NAMES:
            return ""
        return "profile:lite"
    if profile in DEFERRED_PROFILES:
        if name == DEFERRED_GATEWAY_TOOL or name in CORE_TOOL_NAMES:
            return ""
        return "profile:deferred"
    if profile == "core" and name not in CORE_TOOL_NAMES:
        return "profile:core"
    return ""


def _manager():
    from .app import mcp

    return mcp


def _registry():
    return _manager()._tool_manager


def deferred_tool(name: str):
    """Return a tool hidden by the deferred profile, if callable via proxy."""
    return DEFERRED_TOOLS.get(name)


def deferred_tool_names() -> list[str]:
    return sorted(DEFERRED_TOOLS)


def apply_tool_hygiene() -> dict[str, Any]:
    """Apply visibility policy and deprecation metadata to the live catalog."""
    hidden: list[str] = []
    marked: list[str] = []
    DEFERRED_TOOLS.clear()
    hide_deprecated = os.environ.get(
        "CTF_HUNTER_HIDE_DEPRECATED_TOOLS", ""
    ).strip().lower() in {"1", "true", "yes", "on"}
    manager = _registry()
    for tool in list(manager.list_tools()):
        policy = hidden_by_policy(tool.name)
        replacement = DEPRECATED_TOOL_ALIASES.get(tool.name)
        if replacement:
            meta = dict(tool.meta or {})
            meta.update({"deprecated": True, "replaced_by": replacement})
            tool.meta = meta
            if tool.description and not tool.description.startswith("[DEPRECATED"):
                tool.description = (
                    f"[DEPRECATED: use {replacement}] {tool.description}"
                )
            marked.append(tool.name)
            if hide_deprecated and policy in {"", "profile:deferred", "profile:lite"}:
                policy = "deprecated"
        if policy:
            if policy in {"profile:deferred", "profile:lite"}:
                DEFERRED_TOOLS[tool.name] = tool
            try:
                _manager().remove_tool(tool.name)
                hidden.append(tool.name)
            except Exception:  # noqa: BLE001 - hiding is best effort
                pass
    state = {
        "marked": marked,
        "hidden": sorted(hidden),
        "deferred": sorted(DEFERRED_TOOLS),
        "deferred_count": len(DEFERRED_TOOLS),
        "hide_enabled": bool(hidden),
        "profile": os.environ.get("CTF_HUNTER_TOOL_PROFILE", "full").strip().lower() or "full",
    }
    HYGIENE_STATE.update(state)
    return state


def catalog_entries() -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    seen: set[str] = set()
    tools = list(_registry().list_tools()) + list(DEFERRED_TOOLS.values())
    for tool in tools:
        if tool.name in seen:
            continue
        seen.add(tool.name)
        description = (tool.description or "").strip()
        meta = tool.meta or {}
        deferred = tool.name in DEFERRED_TOOLS
        entries.append({
            "name": tool.name,
            "summary": description.split("\n", 1)[0][:200],
            "description": description[:1200],
            "deprecated": bool(meta.get("deprecated")),
            "replaced_by": str(meta.get("replaced_by") or ""),
            "deferred": deferred,
            "invoke_with": DEFERRED_GATEWAY_TOOL if deferred else "",
        })
    return sorted(entries, key=lambda item: item["name"])


# Backticked names in AGENTS.md that are intentionally not MCP tools:
# Python helpers exposed by pwn_py, schema fields, table names, and tools
# belonging to other MCP servers.
NON_TOOL_DOC_TOKENS: frozenset[str] = frozenset({
    "build_orw_chain", "decode_seccomp", "set_engagement",
    "ingest_jobs", "writeup_registry", "knowledge_update",
    "flag_method", "playbook_type", "flag_format",
})

_TOOL_PREFIXES: tuple[str, ...] = (
    "get_", "list_", "search_", "ingest_", "run_", "start_", "analyze_",
    "submit_", "record_", "update_", "verify_", "generate_", "parse_",
    "recover_", "extract_", "scan_", "build_", "decode_", "classify_",
    "suggest_", "recommend_", "call_", "stop_", "crawl_", "read_", "write_",
    "create_", "delete_", "set_", "add_", "remove_", "link_", "import_",
    "export_", "pwn_", "geo_", "solve", "route_", "send_", "attach_",
    "probe_", "check_", "open_", "close_", "flag_", "memory_", "disk_",
    "evtx_", "registry_", "sqlite_", "lnk_", "prefetch_", "usb_", "pcap_",
    "browser_", "email_", "document_", "image_", "audio_", "stegseek_",
    "dtmf_", "sstv_", "one_", "web3_", "lcg_", "mt19937_", "http_",
    "barcode_", "jwt_", "khmer_", "arx_", "vm_", "local_", "decompile_",
    "debug_", "sandbox_", "campaign_", "service_", "target_", "challenge_",
    "catalog_", "rebuild_", "lookup_", "prune_", "writeup_", "technique_",
    "playbook_", "specialist_", "unpack_", "repair_", "refine_", "prune_",
    "retrieve_", "validate_", "post_", "flag_", "evidence_", "orchestrate_",
    "sync_", "index_", "specialists", "integrations_status", "readiness_",
)


def audit_markdown_references(text: str, names: set[str], *, kind: str) -> dict[str, Any]:
    """Find tool-looking references in Markdown that are not in the catalog."""
    missing: list[str] = []
    referenced = 0
    if kind == "tools":
        section = ""
        for line in text.splitlines():
            if line.startswith("#"):
                section = line.strip("# ").lower()
                continue
            if "error" in section or "limits" in section:
                continue
            match = re.match(r"^\|\s*`([a-z][a-z0-9_]+)`\s*\|", line)
            if match:
                referenced += 1
                if match.group(1) not in names:
                    missing.append(match.group(1))
    elif kind == "agents":
        for match in re.finditer(r"`([a-z][a-z0-9_]+)(?:\([^`]*\))?`", text):
            token = match.group(1)
            if not token.startswith(_TOOL_PREFIXES):
                continue
            referenced += 1
            if token not in names and token not in NON_TOOL_DOC_TOKENS:
                missing.append(token)
    return {
        "referenced": referenced,
        "missing": sorted(set(missing)),
    }


def render_catalog_markdown() -> str:
    entries = catalog_entries()
    lines = [
        "# Generated tool catalog",
        "",
        f"Generated from the live MCP registration ({len(entries)} tools).",
        "Do not edit by hand; run `python scripts/generate_tool_catalog.py`.",
        "",
        "| Tool | Status | Summary |",
        "|---|---|---|",
    ]
    for entry in entries:
        status = (
            f"deprecated -> `{entry['replaced_by']}`" if entry["deprecated"] else "active"
        )
        summary = entry["summary"].replace("|", "\\|")
        lines.append(f"| `{entry['name']}` | {status} | {summary} |")
    lines.append("")
    return "\n".join(lines)


def apply_hygiene_at_import() -> None:
    """Called from server.py after every tool module has been imported."""
    apply_tool_hygiene()
