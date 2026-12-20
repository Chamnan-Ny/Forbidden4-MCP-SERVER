from __future__ import annotations

import asyncio
import json
import os
import sys
from pathlib import Path

import pytest
from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

PROJECT = Path(__file__).resolve().parents[1]


@pytest.mark.asyncio
async def test_mcp_stdio_handshake_and_tools(tmp_path):
    env = dict(os.environ)
    env.update({
        "CTF_HUNTER_DATA_DIR": str(tmp_path / "data"),
        "CTF_HUNTER_WORKSPACE": str(tmp_path / "workspace"),
        "CTF_HUNTER_CHALLENGES_DIR": str(tmp_path / "challenges"),
        "CTF_HUNTER_REPORTS_DIR": str(tmp_path / "reports"),
        "CTF_HUNTER_IMPORT_ROOTS": str(tmp_path / "input"),
    })
    (tmp_path / "input").mkdir(exist_ok=True)
    source = tmp_path / "input" / "blob.txt"
    source.write_text("Q1RGe3N0ZGlvX3dvcmtzfQ==")
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "ctf_hunter_mcp"],
        cwd=str(PROJECT),
        env=env,
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            init = await session.initialize()
            assert init.server_info.name == "ctf-hunter"
            tools = await session.list_tools()
            names = {tool.name for tool in tools.tools}
            assert len(names) >= 25
            assert {
                "submit_challenge", "start_autonomous_solve", "get_solving_status",
                "verify_flag", "get_server_status", "probe_target",
                "record_service_acceptance", "list_skills", "get_skill", "run_skill",
                "service_session_start", "service_session_read", "service_session_send",
                "service_session_close", "campaign_solve", "campaign_status",
                "local_oracle", "hook_libc", "debug_trace", "decompile_headless",
                "arx_invert", "sandbox_session_start", "sandbox_session_exec",
                "sandbox_session_stop", "flag_provenance", "verify_service_flag",
                "challenge_fingerprint", "vm_triage",
                "khmer_decode", "khmer_transliterate", "khmer_lexicon", "khmer_status",
                "http_session_start", "http_request", "http_parallel", "http_session_list",
                "http_session_close", "barcode_decode", "jwt_inspect", "jwt_crack", "jwt_forge",
                "rsa_attack", "xor_crack", "rsa_batch_gcd",
                "hash_extend",
                "aes_crypt", "lcg_recover", "mt19937_clone", "ecdsa_nonce_reuse",
                "hash_crack", "crack_file", "payload_library", "web_fuzz",
                "sqlmap_scan", "ssti_probe", "decompile_managed", "wasm_triage", "pyinstaller_extract", "binary_buildinfo",
                "unpack_binary", "disk_triage", "disk_extract", "evtx_triage",
                "registry_triage", "browser_triage", "email_triage", "document_triage",
                "sqlite_triage", "usb_hid_decode", "pcap_tls_decrypt", "lnk_triage", "prefetch_triage", "readiness_report", "image_layers", "audio_spectrogram",
                "stegseek_crack", "dtmf_decode", "sstv_decode", "one_gadget", "gopher_url", "ws_probe", "php_filter_chain",
                "web3_rpc", "web3_info", "web3_contract", "web3_decode_calldata", "classical_crack", "js_analyze", "memory_triage",
                "investigation_bootstrap", "investigation_status", "investigation_artifact_graph",
                "investigation_scan_artifacts", "investigation_reconstruct_fragments",
                "investigation_correlate", "investigation_overlooked_evidence",
                "investigation_next_actions", "investigation_failure_analysis",
                "investigation_resume_state", "investigation_export", "run_technique",
                "reconstruct_flag_fragments", "list_hypotheses", "add_hypothesis",
                "update_hypothesis", "rank_hypotheses",
                "record_intermediate_secret", "list_intermediate_secrets",
                "record_stage_state", "list_stage_state", "attack_tree_plan",
                "skill_manager_status", "skill_validate", "skill_activate",
                "skill_dependencies", "skill_hierarchy", "skill_weaknesses",
                "tool_capabilities", "tool_alternatives", "install_tool",
                "resource_status", "adaptive_budget", "model_router_status",
                "route_model", "benchmark_model_profiles", "record_model_outcome",
                "evaluation_cases", "run_evaluation_suite", "evaluation_report",
            } <= names
            assert {
                "list_specialists", "specialist_health", "refresh_specialist_registry",
                "search_specialist_tools", "call_specialist_tool", "recommend_specialists",
            } <= names
            assert {
                "validate_playbook", "ingest_github_repository", "ingest_github_account",
                "add_ingestion_source", "list_ingestion_sources",
                "remove_ingestion_source", "sync_ingestion_sources",
                "github_ingestion_status", "learn_from_solve",
                "sandbox_validate_playbook", "search_knowledge",
                "retrieve_playbooks", "list_knowledge", "record_execution",
                "update_verification_status", "list_pending_reviews",
                "resolve_pending_review", "list_playbook_versions",
                "restore_playbook_version", "orchestrate_specialists",
                "specialist_cache_stats", "clear_specialist_cache",
                "record_attempt_feedback", "technique_feedback_stats",
                "record_failure", "list_failures", "update_failure_status",
                "check_dead_ends",
                "get_related_techniques", "suggest_related_techniques",
                "link_technique_relation", "rebuild_technique_relations",
                "knowledge_quality_report", "ingest_pdf", "ingest_html",
                "ingest_document", "ingest_local_folder",
                "get_ingestion_status", "reprocess_source",
            } <= names
            status = await session.call_tool("get_server_status", {})
            assert status.content
            status_data = json.loads(status.content[0].text)
            assert status_data["ok"] is True
            assert status_data["server"] == "ctf-hunter"
            submitted = await session.call_tool("submit_challenge", {
                "name": "stdio demo",
                "description": "decode",
                "files": [str(source)],
            })
            assert submitted.content
            failure = await session.call_tool("record_failure", {
                "challenge_id": "stdio-demo-challenge",
                "technique": "base64 decode",
                "why_relevant": "The input looked like base64.",
                "evidence_ruled_out": (
                    "Decoding produced non-printable bytes, not the flag."
                ),
                "tools": ["base64"],
                "next_approach": "Try hex decoding.",
            })
            failure_data = json.loads(failure.content[0].text)
            assert failure_data["ok"] is True
            checked = await session.call_tool("check_dead_ends", {
                "challenge_id": "stdio-demo-challenge",
                "technique": "base64 decode",
            })
            checked_data = json.loads(checked.content[0].text)
            assert checked_data["dead_end"] is True
            listed = await session.call_tool("list_failures", {
                "challenge_id": "stdio-demo-challenge",
            })
            listed_data = json.loads(listed.content[0].text)
            assert listed_data["count"] >= 1
            retrieved = await session.call_tool("retrieve_playbooks", {
                "query": "base64 decode",
                "challenge_id": "stdio-demo-challenge",
            })
            retrieved_data = json.loads(retrieved.content[0].text)
            assert retrieved_data["known_dead_ends"]
