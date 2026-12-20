"""MCP tools for skill management, tool capabilities, resources, and model routing."""

from __future__ import annotations

import logging
from typing import Any

from .app import mcp
from .capabilities import CapabilityManager, recommended_budget, resource_snapshot
from .model_router import ModelRouter
from .runtime import get_runtime
from .skill_manager import SkillManager
from .skills import SkillStore

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


# ================================================================ skills
@mcp.tool()
def skill_manager_status(limit: int = 20) -> dict[str, Any]:
    """Show structured skill registry overview, hierarchy counts, and validation hint."""
    try:
        runtime = get_runtime()
        manager = SkillManager(runtime.settings)
        overview = manager.overview()
        hierarchy = manager.hierarchy()
        registry = manager.registry(limit=max(1, min(int(limit), 200)))
        return {
            "ok": True,
            "overview": overview,
            "hierarchy_counts": {
                category: data["counts"] for category, data in hierarchy["categories"].items()
            },
            "sample": registry["skills"],
            "dependency_edges": hierarchy["dependency_edges"][:200],
            "next": "skill_validate / skill_activate / skill_hierarchy / skill_weaknesses",
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("skill_manager_status failed")
        return _error("skill_manager_status_failed", str(exc))


@mcp.tool()
def skill_validate(
    skill_id: str = "",
    category: str = "",
    limit: int = 100,
    include_ok: bool = False,
) -> dict[str, Any]:
    """Validate skill metadata, instructions, references, dependencies, duplicates, and tools."""
    try:
        if not 1 <= limit <= 2000:
            return _error("invalid_limit", "limit must be 1-2000.")
        runtime = get_runtime()
        manager = SkillManager(runtime.settings)
        result = manager.validate_all(
            skill_id=skill_id.strip(),
            category=category.strip(),
            limit=int(limit),
            include_ok=bool(include_ok),
        )
        if skill_id and result["checked"] == 0:
            return _error("not_found", f"skill not found: {skill_id}")
        return {"ok": True, **result}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("skill_validate failed")
        return _error("skill_validate_failed", str(exc))


@mcp.tool()
def skill_activate(
    challenge_id: str,
    limit: int = 6,
    evidence_terms: list[str] | None = None,
    include_dependencies: bool = True,
) -> dict[str, Any]:
    """Dynamically rank and activate relevant skills (plus dependencies) for a challenge."""
    try:
        if not 1 <= limit <= 20:
            return _error("invalid_limit", "limit must be 1-20.")
        runtime = get_runtime()
        challenge = runtime.db.get_challenge(challenge_id)
        if not challenge:
            return _error("not_found", f"challenge not found: {challenge_id}")
        attachments = runtime.db.list_attachments(challenge_id)
        classification = runtime.db.latest_classification(challenge_id)
        if not classification:
            from .classifier import classify
            import json

            try:
                hints = json.loads(challenge.get("hints_json") or "[]")
            except json.JSONDecodeError:
                hints = []
            classification = classify(
                description=challenge.get("description", ""),
                hints=hints,
                attachments=attachments,
                requested=challenge.get("category", "auto"),
            )
        manager = SkillManager(runtime.settings)
        activated = manager.activate(
            challenge,
            classification,
            attachments=attachments,
            evidence_terms=evidence_terms or [],
            limit=int(limit),
            include_dependencies=bool(include_dependencies),
        )
        selected = [item for item in activated if item.get("selected")]
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "classification": {
                "primary": classification.get("primary"),
                "secondary": classification.get("secondary", []),
                "signals": classification.get("signals", [])[:12],
            },
            "count": len(activated),
            "selected_count": len(selected),
            "selected_ids": [item["id"] for item in selected],
            "selected_categories": sorted({item["category"] for item in selected}),
            "skills": activated,
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("skill_activate failed")
        return _error("skill_activate_failed", str(exc))


@mcp.tool()
def skill_dependencies(skill_id: str) -> dict[str, Any]:
    """Resolve a skill's transitive dependencies with cycle/missing detection."""
    try:
        value = (skill_id or "").strip()
        if not value:
            return _error("missing_skill_id", "skill_id is required.")
        runtime = get_runtime()
        manager = SkillManager(runtime.settings)
        result = manager.resolve_dependencies([value])
        if not result["order"]:
            return _error("not_found", f"skill not found: {value}")
        return {"ok": True, "skill_id": value.removeprefix("skill:"), **result}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("skill_dependencies failed")
        return _error("skill_dependencies_failed", str(exc))


@mcp.tool()
def skill_hierarchy(category: str = "") -> dict[str, Any]:
    """Return the skill hierarchy grouped by category and level (category/technique/advanced)."""
    try:
        runtime = get_runtime()
        manager = SkillManager(runtime.settings)
        return {"ok": True, **manager.hierarchy(category=category.strip())}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("skill_hierarchy failed")
        return _error("skill_hierarchy_failed", str(exc))


@mcp.tool()
def skill_weaknesses(limit: int = 20, min_runs: int = 1) -> dict[str, Any]:
    """Identify weak/failing skills from run telemetry with improvement recommendations."""
    try:
        if not 1 <= limit <= 200:
            return _error("invalid_limit", "limit must be 1-200.")
        runtime = get_runtime()
        manager = SkillManager(runtime.settings)
        result = manager.weak_skills(limit=int(limit), min_runs=max(1, int(min_runs)))
        return {"ok": True, **result}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("skill_weaknesses failed")
        return _error("skill_weaknesses_failed", str(exc))


# ================================================================ tools/resources
@mcp.tool()
def tool_capabilities(refresh: bool = False, category: str = "") -> dict[str, Any]:
    """Inventory available binaries/Python modules, versions, categories, and alternatives."""
    try:
        runtime = get_runtime()
        manager = CapabilityManager(runtime.settings)
        inventory = manager.inventory(force=bool(refresh), category=category.strip())
        return {"ok": True, **inventory}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("tool_capabilities failed")
        return _error("tool_capabilities_failed", str(exc))


@mcp.tool()
def tool_alternatives(tool: str = "", include_missing: bool = True) -> dict[str, Any]:
    """Return alternative tools for a missing/unavailable tool (or all missing tools)."""
    try:
        runtime = get_runtime()
        manager = CapabilityManager(runtime.settings)
        if tool.strip():
            return {"ok": True, **manager.alternatives_for(tool.strip())}
        inventory = manager.inventory()
        missing = []
        for name in inventory["missing"]:
            detail = manager.alternatives_for(name)
            if not include_missing:
                detail["alternatives"] = [
                    item for item in detail["alternatives"] if item.get("available")
                ]
            missing.append(detail)
        return {
            "ok": True,
            "tool": "",
            "missing_count": len(missing),
            "missing": missing[:100],
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("tool_alternatives failed")
        return _error("tool_alternatives_failed", str(exc))


@mcp.tool()
def install_tool(
    tool: str,
    approve: bool = False,
    dry_run: bool = True,
    timeout: int = 300,
) -> dict[str, Any]:
    """Plan or execute an allow-listed package install for a missing tool.

    Dry-run by default. Execution requires both approve=true and
    CTF_HUNTER_ALLOW_TOOL_INSTALL=true; only static allow-listed recipes run,
    as argv without a shell, and availability is re-verified after install.
    """
    try:
        if not 10 <= timeout <= 1800:
            return _error("invalid_timeout", "timeout must be 10-1800 seconds.")
        runtime = get_runtime()
        manager = CapabilityManager(runtime.settings)
        result = manager.install_tool(
            tool.strip(), approve=bool(approve), dry_run=bool(dry_run), timeout=int(timeout)
        )
        return {"ok": bool(result.get("ok")), **result}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("install_tool failed")
        return _error("install_tool_failed", str(exc))


@mcp.tool()
def resource_status() -> dict[str, Any]:
    """Show CPU, load, memory, disk, active runs, and sandbox availability."""
    try:
        runtime = get_runtime()
        return {
            "ok": True,
            **resource_snapshot(runtime.settings, runtime.db),
        }
    except Exception as exc:  # noqa: BLE001
        LOG.exception("resource_status failed")
        return _error("resource_status_failed", str(exc))


@mcp.tool()
def adaptive_budget(
    challenge_id: str = "",
    complexity: str = "",
    artifact_count: int = 0,
) -> dict[str, Any]:
    """Recommend resource-aware solve budgets from challenge complexity and current resources."""
    try:
        if not 0 <= artifact_count <= 100_000:
            return _error("invalid_artifact_count", "artifact_count must be >= 0.")
        runtime = get_runtime()
        classification: dict[str, Any] = {}
        attachments: list[dict[str, Any]] = []
        if challenge_id:
            challenge = runtime.db.get_challenge(challenge_id)
            if not challenge:
                return _error("not_found", f"challenge not found: {challenge_id}")
            classification = runtime.db.latest_classification(challenge_id) or {}
            attachments = runtime.db.list_attachments(challenge_id)
            if not artifact_count:
                try:
                    artifact_count = len(runtime.db.list_artifacts(challenge_id))
                except Exception:  # noqa: BLE001
                    artifact_count = 0
        if complexity:
            classification = {**classification, "complexity": complexity.strip().lower()}
        resources = resource_snapshot(runtime.settings, runtime.db)
        budget = recommended_budget(
            classification,
            attachments=attachments,
            artifact_count=artifact_count,
            resources=resources,
            settings=runtime.settings,
        )
        return {"ok": True, "challenge_id": challenge_id, "budget": budget, "resources": resources}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("adaptive_budget failed")
        return _error("adaptive_budget_failed", str(exc))


# ================================================================ model router
@mcp.tool()
def model_router_status() -> dict[str, Any]:
    """Show configured model profiles, capabilities, context windows, costs, and outcomes."""
    try:
        runtime = get_runtime()
        router = ModelRouter(runtime.settings, runtime.db)
        return {"ok": True, **router.status()}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("model_router_status failed")
        return _error("model_router_status_failed", str(exc))


@mcp.tool()
def route_model(
    task_type: str = "auto",
    complexity: str = "medium",
    category: str = "",
    context_tokens: int = 0,
    budget: str = "balanced",
    challenge_id: str = "",
) -> dict[str, Any]:
    """Recommend a primary model profile and fallback chain for a task complexity/category."""
    try:
        if context_tokens < 0 or context_tokens > 10_000_000:
            return _error("invalid_context_tokens", "context_tokens must be 0..10000000.")
        if budget not in {"balanced", "cost"}:
            return _error("invalid_budget", "budget must be 'balanced' or 'cost'.")
        runtime = get_runtime()
        if challenge_id:
            challenge = runtime.db.get_challenge(challenge_id)
            if not challenge:
                return _error("not_found", f"challenge not found: {challenge_id}")
            classification = runtime.db.latest_classification(challenge_id) or {}
            category = category or str(
                classification.get("primary") or classification.get("primary_category") or
                challenge.get("category") or ""
            )
            complexity = complexity or str(classification.get("complexity") or "medium")
        router = ModelRouter(runtime.settings, runtime.db)
        result = router.route(
            task_type or "auto",
            complexity=complexity,
            category=category,
            context_tokens=context_tokens or None,
            budget=budget,
        )
        return {"ok": True, **result}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("route_model failed")
        return _error("route_model_failed", str(exc))


@mcp.tool()
def benchmark_model_profiles(
    profile_names: list[str] | None = None,
    task_ids: list[str] | None = None,
    max_tasks: int = 0,
    max_tokens: int = 256,
    timeout_seconds: int = 30,
    allow_fallback: bool = True,
    record: bool = True,
) -> dict[str, Any]:
    """Benchmark configured model endpoints on local deterministic CTF tasks.

    Calls each enabled/selected profile's declared base_url (OpenAI-compatible or
    Ollama) with timeout and fallback support, computes accuracy/latency/token/
    cost metrics, and records outcomes in model_outcomes when record=true.
    Returns configured=false honestly when no profiles are configured.
    """
    try:
        if not 0 <= max_tasks <= 100:
            return _error("invalid_max_tasks", "max_tasks must be 0-100.")
        if not 1 <= max_tokens <= 4096:
            return _error("invalid_max_tokens", "max_tokens must be 1-4096.")
        if not 1 <= timeout_seconds <= 300:
            return _error("invalid_timeout", "timeout_seconds must be 1-300.")
        from .model_benchmark import run_model_benchmark

        runtime = get_runtime()
        router = ModelRouter(runtime.settings, runtime.db)
        profiles = router.profiles()
        report = run_model_benchmark(
            profiles,
            profile_names=profile_names,
            task_ids=task_ids,
            max_tasks=int(max_tasks),
            max_tokens=int(max_tokens),
            timeout=int(timeout_seconds),
            allow_fallback=bool(allow_fallback),
            db=runtime.db if record else None,
        )
        return {"ok": not bool(report.get("error")), **report}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("benchmark_model_profiles failed")
        return _error("model_benchmark_failed", str(exc))


@mcp.tool()
def record_model_outcome(
    profile: str,
    success: bool,
    challenge_id: str = "",
    task_type: str = "",
    category: str = "",
    complexity: str = "",
    tokens_in: int = 0,
    tokens_out: int = 0,
    duration_ms: int = 0,
    error: str = "",
) -> dict[str, Any]:
    """Record a model/profile solve outcome for routing statistics and benchmarking."""
    try:
        if not profile.strip():
            return _error("missing_profile", "profile is required.")
        if tokens_in < 0 or tokens_out < 0 or duration_ms < 0:
            return _error("invalid_metrics", "token counts and duration must be >= 0.")
        runtime = get_runtime()
        router = ModelRouter(runtime.settings, runtime.db)
        return router.outcome(
            profile=profile.strip(),
            challenge_id=challenge_id,
            task_type=task_type,
            category=category,
            complexity=complexity,
            success=bool(success),
            tokens_in=int(tokens_in),
            tokens_out=int(tokens_out),
            duration_ms=int(duration_ms),
            error=error,
        )
    except Exception as exc:  # noqa: BLE001
        LOG.exception("record_model_outcome failed")
        return _error("record_model_outcome_failed", str(exc))
