"""MCP tools for the persistent multi-stage investigation engine."""

from __future__ import annotations

import logging
from typing import Any

from .app import mcp
from .investigation import InvestigationEngine
from .runtime import get_runtime

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _challenge(challenge_id: str) -> dict:
    runtime = get_runtime()
    record = runtime.db.get_challenge(challenge_id)
    if not record:
        raise ValueError(f"challenge not found: {challenge_id}")
    return record


def _engine() -> tuple[Any, InvestigationEngine]:
    runtime = get_runtime()
    return runtime, InvestigationEngine(runtime.settings, runtime.db)


@mcp.tool()
def investigation_bootstrap(
    challenge_id: str,
    scan: bool = True,
    extract: bool = True,
    force_hypotheses: bool = False,
) -> dict[str, Any]:
    """Register artifacts, discover/extract nested files, scan, and seed hypotheses.

    Idempotent and bounded: safe archive extraction (no traversal/expansion),
    max depth/count from settings, no execution. Use this after adding files or
    when `investigation_status` shows unscanned/extracted gaps.
    """
    try:
        runtime, engine = _engine()
        challenge = runtime.db.get_challenge(challenge_id)
        if not challenge:
            return _error("not_found", f"challenge not found: {challenge_id}")
        if not runtime.settings.investigation_enabled:
            return _error("investigation_disabled", "Set CTF_HUNTER_INVESTIGATION_ENABLED=true to enable.")
        result = engine.bootstrap(
            challenge, scan=scan, extract=extract, force_hypotheses=force_hypotheses
        )
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("investigation_bootstrap failed")
        return _error("investigation_bootstrap_failed", str(exc))


@mcp.tool()
def investigation_status(challenge_id: str, include_graph: bool = False) -> dict[str, Any]:
    """Show artifact coverage, ranked hypotheses, recent events, and next actions."""
    try:
        runtime, engine = _engine()
        challenge = runtime.db.get_challenge(challenge_id)
        if not challenge:
            return _error("not_found", f"challenge not found: {challenge_id}")
        result: dict[str, Any] = {
            "ok": True,
            "challenge_id": challenge_id,
            "summary": engine.summary(challenge_id),
            "artifacts": [
                {
                    "id": artifact["id"],
                    "name": artifact["name"],
                    "kind": artifact["kind"],
                    "path": artifact["path"],
                    "parent_id": artifact["parent_id"],
                    "relation": artifact["relation"],
                    "origin": artifact["origin"],
                    "depth": artifact["depth"],
                    "sha256": artifact["sha256"],
                    "size": artifact["size"],
                    "scan_status": artifact["scan_status"],
                }
                for artifact in runtime.db.list_artifacts(challenge_id)
            ],
            "hypotheses": engine.rank_hypotheses(challenge_id)[:20],
            "next_actions": engine.next_actions(challenge_id, limit=8),
        }
        if include_graph:
            result["graph"] = engine.artifact_graph(challenge_id)
        return result
    except Exception as exc:  # noqa: BLE001
        LOG.exception("investigation_status failed")
        return _error("investigation_status_failed", str(exc))


@mcp.tool()
def investigation_artifact_graph(challenge_id: str) -> dict[str, Any]:
    """Return the artifact relationship graph (nodes, edges, roots, children, stats)."""
    try:
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        return {"ok": True, "challenge_id": challenge_id, **engine.artifact_graph(challenge_id)}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("investigation_artifact_graph failed")
        return _error("artifact_graph_failed", str(exc))


@mcp.tool()
def investigation_scan_artifacts(
    challenge_id: str, limit: int = 25, include_errors: bool = False
) -> dict[str, Any]:
    """Scan unscanned (or errored) artifacts for flags and reconstruct fragments."""
    try:
        if not 1 <= limit <= 500:
            return _error("invalid_limit", "limit must be 1-500.")
        runtime, engine = _engine()
        challenge = runtime.db.get_challenge(challenge_id)
        if not challenge:
            return _error("not_found", f"challenge not found: {challenge_id}")
        result = engine.scan_pending(
            challenge, limit=limit, include_errors=include_errors
        )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            **result,
            "summary": engine.summary(challenge_id),
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("investigation_scan_artifacts failed")
        return _error("artifact_scan_failed", str(exc))


@mcp.tool()
def investigation_reconstruct_fragments(challenge_id: str) -> dict[str, Any]:
    """Reassemble flags split across multiple artifacts/fragments."""
    try:
        runtime, engine = _engine()
        challenge = runtime.db.get_challenge(challenge_id)
        if not challenge:
            return _error("not_found", f"challenge not found: {challenge_id}")
        result = engine.reconstruct_fragment_flags(challenge)
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("investigation_reconstruct_fragments failed")
        return _error("fragment_reconstruction_failed", str(exc))


@mcp.tool()
def reconstruct_flag_fragments(
    fragments: list[str],
    flag_regex: str = "",
    challenge_id: str = "",
    extra_patterns: list[str] | None = None,
) -> dict[str, Any]:
    """Reassemble a flag from arbitrary text fragments (ordered/permuted part files).

    Use when a challenge splits a flag across multiple pasted snippets or files.
    With `challenge_id`, candidates are persisted and verified like other scans.
    """
    try:
        if not fragments:
            return _error("missing_fragments", "Provide at least one fragment text.")
        if len(fragments) > 24:
            fragments = fragments[:24]
        runtime = get_runtime()
        challenge = runtime.db.get_challenge(challenge_id) if challenge_id else None
        if challenge_id and not challenge:
            return _error("not_found", f"challenge not found: {challenge_id}")
        patterns = list(extra_patterns or runtime.settings.flag_patterns_list)
        regex = flag_regex or (challenge.get("flag_regex", "") if challenge else "")
        from .flags import reconstruct_fragments

        parts = [
            {"source": f"fragment:{index + 1}", "text": str(text)[:200_000]}
            for index, text in enumerate(fragments)
            if str(text)
        ]
        raw = reconstruct_fragments(parts, flag_regex=regex, extra_patterns=patterns)
        verifications: list[dict] = []
        if challenge:
            from .verification import verify

            for item in raw:
                value = str(item.get("value", "")).strip()
                if not value:
                    continue
                runtime.db.add_candidate(
                    challenge["id"],
                    value=value,
                    source=str(item.get("source", "fragments")),
                    method="fragment_reconstruction",
                    confidence=float(item.get("confidence", 0.72)),
                    evidence=[{
                        "type": "fragment_reconstruction",
                        "parts": item.get("parts", []),
                        "transform_history": item.get("transform_history", []),
                    }],
                )
                verifications.append(verify(
                    runtime.db, runtime.settings, challenge, value,
                    source=str(item.get("source", "fragments")),
                    method="fragment_reconstruction",
                ))
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "fragments": len(parts),
            "candidates": raw,
            "verifications": verifications,
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("reconstruct_flag_fragments failed")
        return _error("fragment_reconstruction_failed", str(exc))


@mcp.tool()
def investigation_correlate(challenge_id: str) -> dict[str, Any]:
    """Find clues (URLs, domains, emails, hashes, usernames, IPs) shared across artifacts."""
    try:
        runtime, engine = _engine()
        challenge = runtime.db.get_challenge(challenge_id)
        if not challenge:
            return _error("not_found", f"challenge not found: {challenge_id}")
        result = engine.correlate(challenge)
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("investigation_correlate failed")
        return _error("correlation_failed", str(exc))


@mcp.tool()
def list_hypotheses(
    challenge_id: str, status: str = "", ranked: bool = True
) -> dict[str, Any]:
    """List investigation hypotheses (optionally filtered by status)."""
    try:
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        if ranked:
            items = engine.rank_hypotheses(challenge_id, include_closed=True)
            if status:
                items = [item for item in items if item.get("status") == status]
        else:
            items = runtime.db.list_hypotheses(challenge_id, status=status)
        return {"ok": True, "challenge_id": challenge_id, "count": len(items), "hypotheses": items}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("list_hypotheses failed")
        return _error("hypotheses_failed", str(exc))


@mcp.tool()
def add_hypothesis(
    challenge_id: str,
    title: str,
    description: str = "",
    category: str = "",
    confidence: float = 0.55,
    evidence: list[dict[str, Any]] | None = None,
    techniques: list[str] | None = None,
) -> dict[str, Any]:
    """Add a new investigation hypothesis (deduplicated by title)."""
    try:
        if not title.strip():
            return _error("invalid_title", "title is required.")
        if not 0.0 <= confidence <= 1.0:
            return _error("invalid_confidence", "confidence must be 0-1.")
        runtime, engine = _engine()
        challenge = runtime.db.get_challenge(challenge_id)
        if not challenge:
            return _error("not_found", f"challenge not found: {challenge_id}")
        if not category:
            classification = runtime.db.latest_classification(challenge_id) or {}
            category = str(classification.get("primary") or challenge.get("category") or "misc")
        before = len(runtime.db.list_hypotheses(challenge_id, limit=1000))
        item = runtime.db.add_hypothesis(
            challenge_id,
            title=title.strip(),
            description=description,
            category=category,
            confidence=float(confidence),
            evidence=evidence or [],
            techniques=techniques or [],
        )
        after = len(runtime.db.list_hypotheses(challenge_id, limit=1000))
        runtime.db.add_investigation_event(
            challenge_id,
            kind="hypothesis_created",
            summary=f"Hypothesis: {title[:200]}",
            payload={"hypothesis_id": item.get("id", ""), "created": after > before},
        )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "created": after > before,
            "hypothesis": item,
            "ranked": engine.rank_hypotheses(challenge_id)[:10],
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("add_hypothesis failed")
        return _error("hypothesis_add_failed", str(exc))


@mcp.tool()
def update_hypothesis(
    challenge_id: str,
    hypothesis_id: str,
    status: str = "",
    confidence: float | None = None,
    note: str = "",
    evidence: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Update hypothesis status (open/supported/refuted/confirmed), confidence, or evidence."""
    try:
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        updated = engine.update_hypothesis(
            challenge_id,
            hypothesis_id,
            status=status,
            confidence=confidence,
            evidence=evidence,
            note=note,
        )
        return {"ok": True, "challenge_id": challenge_id, "hypothesis": updated}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("update_hypothesis failed")
        return _error("hypothesis_update_failed", str(exc))


@mcp.tool()
def rank_hypotheses(challenge_id: str, include_closed: bool = False) -> dict[str, Any]:
    """Rank hypotheses by evidence support, status, and un-attempted linked techniques."""
    try:
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        items = engine.rank_hypotheses(challenge_id, include_closed=include_closed)
        return {"ok": True, "challenge_id": challenge_id, "count": len(items), "hypotheses": items}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("rank_hypotheses failed")
        return _error("hypothesis_rank_failed", str(exc))


@mcp.tool()
def investigation_overlooked_evidence(challenge_id: str) -> dict[str, Any]:
    """List unscanned artifacts, unextracted archives, untested hypotheses, and weak candidates."""
    try:
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        return {
            "ok": True,
            "challenge_id": challenge_id,
            **engine.overlooked_evidence(challenge_id),
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("investigation_overlooked_evidence failed")
        return _error("overlooked_evidence_failed", str(exc))


@mcp.tool()
def investigation_next_actions(challenge_id: str, limit: int = 12) -> dict[str, Any]:
    """Return prioritized evidence-supported next actions for this challenge."""
    try:
        if not 1 <= limit <= 50:
            return _error("invalid_limit", "limit must be 1-50.")
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "actions": engine.next_actions(challenge_id, limit=limit),
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("investigation_next_actions failed")
        return _error("next_actions_failed", str(exc))


@mcp.tool()
def investigation_failure_analysis(challenge_id: str) -> dict[str, Any]:
    """Classify failed steps and propose alternative techniques."""
    try:
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        return {
            "ok": True,
            "challenge_id": challenge_id,
            **engine.failure_analysis(challenge_id),
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("investigation_failure_analysis failed")
        return _error("failure_analysis_failed", str(exc))


@mcp.tool()
def investigation_resume_state(challenge_id: str) -> dict[str, Any]:
    """Return persisted checkpoint state and how to resume an interrupted investigation."""
    try:
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        return {
            "ok": True,
            **engine.resume_state(challenge_id),
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("investigation_resume_state failed")
        return _error("resume_state_failed", str(exc))


@mcp.tool()
def record_intermediate_secret(
    challenge_id: str,
    kind: str,
    value: str,
    source: str = "",
    note: str = "",
) -> dict[str, Any]:
    """Record an intermediate secret (password/key/token/url/path/username/partial_flag/artifact/other).

    Use this for non-final stage outputs that unlock later stages; the secret is
    persisted as an evidence finding and included in adaptive investigation
    evidence/skill activation without being treated as a final flag.
    """
    try:
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        result = engine.record_intermediate_secret(
            challenge_id,
            kind=kind,
            value=value,
            source=source,
            note=note,
        )
        return result
    except ValueError as exc:
        return _error("invalid_intermediate_secret", str(exc))
    except Exception as exc:  # noqa: BLE001
        LOG.exception("record_intermediate_secret failed")
        return _error("intermediate_secret_failed", str(exc))


@mcp.tool()
def list_intermediate_secrets(
    challenge_id: str,
    kind: str = "",
    limit: int = 100,
) -> dict[str, Any]:
    """List recorded intermediate secrets for a challenge, optionally by kind."""
    try:
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        result = engine.list_intermediate_secrets(
            challenge_id, kind=kind, limit=limit
        )
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("list_intermediate_secrets failed")
        return _error("list_intermediate_secrets_failed", str(exc))


@mcp.tool()
def record_stage_state(
    challenge_id: str,
    kind: str,
    key: str,
    value: str = "",
    source: str = "",
    stage: str = "",
    status: str = "unverified",
    confidence: float = 0.7,
    proof: str = "",
    metadata: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Record or update a typed cross-stage state item (credential/key/token/artifact/session/capability/proof/etc).

    Use for multi-stage chains so later work can reference the same state
    explicitly and verify it. Existing values are preserved when ``value`` is
    omitted; ``status=verified`` requires ``proof`` (new or stored).
    """
    try:
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        item = engine.record_stage_state(
            challenge_id,
            kind=kind,
            key=key,
            value=value,
            source=source,
            stage=stage,
            status=status,
            confidence=confidence,
            proof=proof,
            metadata=metadata,
        )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "item": item,
            "summary": runtime.db.stage_state_summary(challenge_id),
        }
    except ValueError as exc:
        return _error("invalid_stage_state", str(exc))
    except Exception as exc:  # noqa: BLE001
        LOG.exception("record_stage_state failed")
        return _error("stage_state_record_failed", str(exc))


@mcp.tool()
def attack_tree_plan(challenge_id: str) -> dict[str, Any]:
    """Return the ranked attack-tree frontier (parent/child hypotheses, proof gates, next branch)."""
    try:
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        tree = engine.attack_tree(challenge_id, record_event=True)
        return {"ok": True, "challenge_id": challenge_id, **tree}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("attack_tree_plan failed")
        return _error("attack_tree_plan_failed", str(exc))


@mcp.tool()
def list_stage_state(
    challenge_id: str,
    kind: str = "",
    stage: str = "",
    status: str = "",
    limit: int = 200,
) -> dict[str, Any]:
    """List typed cross-stage state for a challenge and return its summary."""
    try:
        runtime, engine = _engine()
        if not runtime.db.get_challenge(challenge_id):
            return _error("not_found", f"challenge not found: {challenge_id}")
        result = engine.list_stage_state(
            challenge_id, kind=kind, stage=stage, status=status, limit=limit
        )
        return {"ok": True, "challenge_id": challenge_id, **result}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("list_stage_state failed")
        return _error("stage_state_list_failed", str(exc))


@mcp.tool()
def investigation_export(challenge_id: str, write_files: bool = True) -> dict[str, Any]:
    """Export a reproducible JSON + Markdown investigation report (graph, hypotheses, steps)."""
    try:
        runtime, engine = _engine()
        challenge = runtime.db.get_challenge(challenge_id)
        if not challenge:
            return _error("not_found", f"challenge not found: {challenge_id}")
        result = engine.export(challenge, write_files=write_files)
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "paths": result["paths"],
            "payload": result["payload"] if not write_files else {
                key: value for key, value in result["payload"].items() if key != "events"
            },
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("investigation_export failed")
        return _error("investigation_export_failed", str(exc))


@mcp.tool()
def run_technique(
    challenge_id: str,
    technique_id: str,
    allow_network: bool = False,
    allow_execution: bool = False,
    timeout: int = 0,
) -> dict[str, Any]:
    """Run one registered local technique synchronously for hypothesis-driven investigation.

    Network and binary-execution techniques require explicit opt-in flags. The
    result is persisted to candidates/findings/hypotheses like an autonomous
    step, but does not create a background solve run.
    """
    try:
        if timeout and not 1 <= timeout <= 3600:
            return _error("invalid_timeout", "timeout must be 1-3600 seconds.")
        runtime, engine = _engine()
        challenge = runtime.db.get_challenge(challenge_id)
        if not challenge:
            return _error("not_found", f"challenge not found: {challenge_id}")
        result = engine.run_registered_technique(
            challenge,
            technique_id.strip(),
            allow_network=bool(allow_network),
            allow_execution=bool(allow_execution),
            timeout=timeout or None,
        )
        return {"ok": True, "challenge_id": challenge_id, **result}
    except PermissionError as exc:
        return _error("not_authorized", str(exc))
    except ValueError as exc:
        return _error("invalid_technique", str(exc))
    except Exception as exc:  # noqa: BLE001
        LOG.exception("run_technique failed")
        return _error("technique_failed", str(exc))
