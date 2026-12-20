"""Capability-aware model routing, fallback chains, and outcome tracking.

The MCP server runs inside an MCP host that owns the actual LLM connection.
This module does not pretend to call models directly. It lets an operator
declare multiple model profiles (provider/model/capabilities/context/cost),
computes the requirement vector for a CTF task, chooses a primary profile and
fallback chain from configuration plus recorded outcomes, and persists per-
profile success/token telemetry for later routing and benchmarking.
"""

from __future__ import annotations

import json
import logging
import re
from pathlib import Path
from typing import Any

from .config import Settings
from .db import Database

LOG = logging.getLogger(__name__)

COMPLEXITY_RANK = {"easy": 1, "medium": 2, "hard": 3, "expert": 4}
COMPLEXITY_CONTEXT = {"easy": 8_000, "medium": 32_000, "hard": 64_000, "expert": 128_000}

CATEGORY_TASKS = {
    "crypto": "cryptanalysis",
    "pwn": "exploitation",
    "reverse": "reverse_engineering",
    "forensics": "forensics",
    "stego": "steganography",
    "web": "web_exploitation",
    "osint": "osint",
    "misc": "misc_puzzle",
    "active-directory": "active_directory",
}

SYNONYMS = {
    "long-context": "long_context",
    "longcontext": "long_context",
    "math": "mathematical",
    "mathematics": "mathematical",
    "maths": "mathematical",
    "coding": "code",
    "systems": "systems",
    "verification": "verification",
    "verify": "verification",
    "fast": "fast",
    "routing": "fast",
}


def _normalize_capability(value: str) -> str:
    lowered = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    return SYNONYMS.get(lowered, lowered)


def _complexity(value: Any) -> str:
    text = str(value or "medium").strip().lower()
    return text if text in COMPLEXITY_RANK else "medium"


def requirements_for(
    task_type: str = "auto",
    *,
    complexity: str = "medium",
    category: str = "",
    context_tokens: int | None = None,
) -> dict[str, Any]:
    complexity = _complexity(complexity)
    task = str(task_type or "auto").strip().lower().replace("-", "_").replace(" ", "_")
    category = str(category or "").strip().lower()
    if task in {"auto", "challenge", "solve", "autonomous_solve"}:
        task = CATEGORY_TASKS.get(category, "general")
    requirements: list[str] = []
    if task in {"recon", "triage", "file_identification", "classification"}:
        requirements = ["fast"] if complexity == "easy" else ["reasoning"]
    elif task in {"classification", "challenge_analysis", "challenge_understanding"}:
        requirements = ["reasoning"]
    elif task in {"skill_selection", "planning", "strategy"}:
        requirements = ["reasoning"] + (["long_context"] if complexity in {"hard", "expert"} else [])
    elif task in {"verification", "solution_verification", "exploit_review"}:
        requirements = ["reasoning", "verification"]
    elif task in {
        "exploitation", "pwn", "binary_exploitation", "shellcode", "heap_exploitation",
    }:
        requirements = ["reasoning", "systems", "code"]
    elif task in {"cryptanalysis", "crypto"}:
        requirements = ["reasoning", "mathematical"]
    elif task in {"reverse_engineering", "reverse"}:
        requirements = ["reasoning", "systems", "code"]
    elif task in {"web_exploitation", "web"}:
        requirements = ["reasoning", "code"]
    elif task in {"forensics", "steganography", "stego"}:
        requirements = ["reasoning", "long_context"]
    elif task in {"osint"}:
        requirements = ["reasoning", "long_context"]
    elif task in {"misc_puzzle", "misc", "active_directory", "general"}:
        requirements = ["reasoning"]
    elif task in {"multi_stage", "hybrid", "investigation"}:
        requirements = ["reasoning", "long_context", "planning"]
    else:
        requirements = ["reasoning"]
    if complexity == "expert" and "long_context" not in requirements and task in {
        "exploitation", "cryptanalysis", "reverse_engineering", "multi_stage", "hybrid",
    }:
        requirements.append("long_context")
    if complexity == "hard" and task in {"multi_stage", "hybrid"} and "long_context" not in requirements:
        requirements.append("long_context")
    # de-duplicate preserving order
    requirements = list(dict.fromkeys(_normalize_capability(item) for item in requirements))
    tokens = int(context_tokens) if context_tokens else COMPLEXITY_CONTEXT[complexity]
    return {
        "task_type": task,
        "complexity": complexity,
        "category": category,
        "requirements": requirements,
        "estimated_context_tokens": max(1000, tokens),
    }


def normalize_profile(name: str, raw: dict[str, Any]) -> dict[str, Any]:
    capabilities = raw.get("capabilities") or []
    if isinstance(capabilities, str):
        capabilities = [item.strip() for item in capabilities.split(",") if item.strip()]
    capabilities = list(dict.fromkeys(
        _normalize_capability(item) for item in capabilities if str(item).strip()
    ))
    fallbacks = raw.get("fallbacks") or raw.get("fallback") or []
    if isinstance(fallbacks, str):
        fallbacks = [item.strip() for item in fallbacks.split(",") if item.strip()]
    context_window = int(raw.get("context_window") or 0)
    cost_in = float(raw.get("cost_in_per_mtok") or raw.get("cost_per_mtok") or 0.0)
    cost_out = float(raw.get("cost_out_per_mtok") or raw.get("cost_per_mtok") or 0.0)
    provider = str(raw.get("provider") or "unspecified")
    api_style = str(raw.get("api_style") or "").strip().lower()
    if api_style in {"anthropic-compatible", "anthropic_compatible", "anthropic-messages", "messages", "claude"}:
        api_style = "anthropic"
    if api_style not in {"openai", "ollama", "anthropic"}:
        api_style = "ollama" if provider.strip().lower() == "ollama" else "openai"
    api_key_env = str(raw.get("api_key_env") or "").strip()
    if api_key_env and not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", api_key_env):
        api_key_env = ""
    return {
        "name": str(name),
        "provider": provider,
        "model": str(raw.get("model") or name),
        "capabilities": capabilities,
        "context_window": max(0, context_window),
        "cost_in_per_mtok": max(0.0, cost_in),
        "cost_out_per_mtok": max(0.0, cost_out),
        "speed_tier": str(raw.get("speed_tier") or "balanced"),
        "fallbacks": [str(item) for item in fallbacks],
        "enabled": bool(raw.get("enabled", True)),
        "notes": str(raw.get("notes") or ""),
        # Provider endpoint metadata for the optional benchmark harness.
        # api_key_env stores an environment variable NAME, never the secret.
        "base_url": str(raw.get("base_url") or "").strip(),
        "api_style": api_style,
        "api_key_env": api_key_env,
    }


def load_profiles(path: Path | str) -> dict[str, dict[str, Any]]:
    resolved = Path(path).expanduser()
    if not resolved.is_file():
        return {}
    try:
        data = json.loads(resolved.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        LOG.warning("could not load model profiles %s: %s", resolved, exc)
        return {}
    raw_profiles = data.get("profiles") if isinstance(data, dict) and "profiles" in data else data
    profiles: dict[str, dict[str, Any]] = {}
    if isinstance(raw_profiles, list):
        for item in raw_profiles:
            if not isinstance(item, dict):
                continue
            name = str(item.get("name") or item.get("model") or "").strip()
            if name:
                profiles[name] = normalize_profile(name, item)
    elif isinstance(raw_profiles, dict):
        for name, item in raw_profiles.items():
            if isinstance(item, dict):
                profiles[str(name)] = normalize_profile(str(name), item)
    return profiles


class ModelRouter:
    def __init__(self, settings: Settings, db: Database) -> None:
        self.settings = settings
        self.db = db

    def profiles(self) -> dict[str, dict[str, Any]]:
        path = Path(self.settings.model_profiles_file).expanduser()
        return load_profiles(path)

    def status(self) -> dict[str, Any]:
        profiles = self.profiles()
        stats = self.db.model_outcome_stats()
        items = []
        for name, profile in sorted(profiles.items()):
            item = dict(profile)
            item["outcomes"] = stats.get(name, {
                "runs": 0, "successes": 0, "success_rate": 0.0, "avg_tokens": 0.0,
                "tokens_in": 0, "tokens_out": 0, "avg_duration_ms": 0.0, "last_run": "",
            })
            items.append(item)
        return {
            "configured": bool(profiles),
            "enabled": bool(getattr(self.settings, "model_routing_enabled", True)),
            "profile_file": str(self.settings.model_profiles_file),
            "profile_count": len(profiles),
            "profiles": items,
            "note": (
                "Model profiles are routing/benchmark metadata for the MCP host; "
                "ctf-hunter does not call LLM providers itself."
            ),
        }

    def _estimate_context(self, requirements: dict[str, Any], task_type: str, complexity: str) -> int:
        # Challenge payloads add to the base complexity budget for deep tasks.
        base = int(requirements["estimated_context_tokens"])
        if task_type in {"exploitation", "cryptanalysis", "reverse_engineering", "multi_stage", "hybrid"}:
            base = int(base * 1.5)
        return base

    def _score_profile(
        self,
        profile: dict[str, Any],
        requirements: dict[str, Any],
        *,
        context_tokens: int,
        budget: str,
        stats: dict[str, Any],
    ) -> dict[str, Any]:
        required = list(requirements["requirements"])
        available = set(profile.get("capabilities") or [])
        missing = [item for item in required if item not in available]
        compatible = not missing
        window = int(profile.get("context_window") or 0)
        fits_context = not window or context_tokens <= window
        reasons: list[str] = []
        score = 10.0 if compatible else 2.0
        if missing:
            reasons.append(f"missing_capabilities={','.join(missing)}")
        else:
            reasons.append("all_capabilities_matched")
        if window:
            ratio = context_tokens / max(1, window)
            if not fits_context:
                score -= 6.0
                reasons.append(f"context_overflow={context_tokens}/{window}")
            elif ratio <= 0.5:
                score += 1.0
                reasons.append("context_headroom")
        else:
            score -= 1.0
            reasons.append("context_window_unknown")
        outcome = stats.get(profile["name"])
        if outcome and outcome.get("runs"):
            success_rate = float(outcome.get("success_rate") or 0.0)
            score += (success_rate - 0.5) * 6.0
            reasons.append(f"recorded_success_rate={success_rate}")
            if outcome.get("runs", 0) >= 3 and success_rate < 0.3:
                score -= 2.0
                reasons.append("poor_recorded_history")
        cost = float(profile.get("cost_in_per_mtok") or 0.0) + float(profile.get("cost_out_per_mtok") or 0.0)
        if budget == "cost":
            score -= min(5.0, cost * 2.0)
            reasons.append("cost_weighted")
        else:
            score -= min(1.5, cost * 0.2)
        speed = str(profile.get("speed_tier") or "").lower()
        if requirements["complexity"] == "easy" and speed == "fast":
            score += 1.5
            reasons.append("fast_profile_for_easy")
        if requirements["complexity"] in {"hard", "expert"} and speed == "fast":
            score -= 1.0
            reasons.append("fast_profile_penalized_for_deep_task")
        if speed == "strong":
            score += 0.5
        return {
            "name": profile["name"],
            "provider": profile["provider"],
            "model": profile["model"],
            "capabilities": profile["capabilities"],
            "context_window": window,
            "cost_in_per_mtok": profile["cost_in_per_mtok"],
            "cost_out_per_mtok": profile["cost_out_per_mtok"],
            "speed_tier": profile["speed_tier"],
            "compatible": compatible,
            "fits_context": fits_context,
            "missing_capabilities": missing,
            "score": round(score, 3),
            "reasons": reasons,
        }

    def route(
        self,
        task_type: str = "auto",
        *,
        complexity: str = "medium",
        category: str = "",
        context_tokens: int | None = None,
        budget: str = "balanced",
        exclude: list[str] | None = None,
    ) -> dict[str, Any]:
        requirements = requirements_for(
            task_type, complexity=complexity, category=category, context_tokens=context_tokens
        )
        if not bool(getattr(self.settings, "model_routing_enabled", True)):
            return {
                "configured": bool(self.profiles()),
                "routing_enabled": False,
                "task": requirements,
                "primary": None,
                "fallbacks": [],
                "chain": [],
                "reason": "model routing disabled by CTF_HUNTER_MODEL_ROUTING_ENABLED=false",
            }
        profiles = self.profiles()
        if not profiles:
            return {
                "configured": False,
                "routing_enabled": True,
                "task": requirements,
                "primary": None,
                "fallbacks": [],
                "chain": [],
                "reason": (
                    f"no model profiles configured at {self.settings.model_profiles_file}; "
                    "the MCP host keeps control of model choice"
                ),
            }
        estimated = self._estimate_context(
            requirements, requirements["task_type"], requirements["complexity"]
        )
        estimates = {**requirements, "estimated_context_tokens": estimated}
        stats = self.db.model_outcome_stats()
        excluded = {str(item) for item in (exclude or [])}
        candidates: list[dict[str, Any]] = []
        for name, profile in profiles.items():
            if not profile.get("enabled", True) or name in excluded:
                continue
            candidates.append(self._score_profile(
                profile, estimates, context_tokens=estimated, budget=budget, stats=stats
            ))
        if not candidates:
            return {
                "configured": True,
                "routing_enabled": True,
                "task": estimates,
                "primary": None,
                "fallbacks": [],
                "chain": [],
                "reason": "all profiles are disabled or excluded",
            }
        candidates.sort(key=lambda item: (-item["compatible"], -item["fits_context"], -item["score"], item["name"]))
        primary = candidates[0]
        # Preserve declared fallbacks first, then remaining ranked candidates.
        declared = profiles.get(primary["name"], {}).get("fallbacks", [])
        by_name = {item["name"]: item for item in candidates}
        fallbacks: list[dict[str, Any]] = []
        seen = {primary["name"]}
        for name in declared:
            item = by_name.get(name)
            if item and name not in seen:
                fallbacks.append(item)
                seen.add(name)
        for item in candidates[1:]:
            if item["name"] not in seen:
                fallbacks.append(item)
                seen.add(item["name"])
        warnings = []
        if not primary["compatible"]:
            warnings.append("no profile satisfies every requirement; primary is the closest match")
        if not primary["fits_context"]:
            warnings.append("primary profile context window is smaller than the estimated context")
        return {
            "configured": True,
            "routing_enabled": True,
            "task": estimates,
            "primary": primary,
            "fallbacks": fallbacks,
            "chain": [primary["name"], *[item["name"] for item in fallbacks]],
            "budget_mode": budget,
            "warnings": warnings,
            "note": "Host/model callers should execute the primary profile and fall back down chain.",
        }

    def outcome(self, *,
                profile: str,
                challenge_id: str = "",
                task_type: str = "",
                category: str = "",
                complexity: str = "",
                success: bool = False,
                tokens_in: int = 0,
                tokens_out: int = 0,
                duration_ms: int = 0,
                error: str = "") -> dict[str, Any]:
        profile = str(profile or "").strip()
        if not profile:
            raise ValueError("profile is required")
        outcome_id = self.db.add_model_outcome(
            profile=profile,
            challenge_id=challenge_id,
            task_type=task_type,
            category=category,
            complexity=complexity,
            success=success,
            tokens_in=tokens_in,
            tokens_out=tokens_out,
            duration_ms=duration_ms,
            error=error,
        )
        known = profile in self.profiles()
        return {
            "ok": True,
            "outcome_id": outcome_id,
            "profile": profile,
            "known_profile": known,
            "stats": self.db.model_outcome_stats().get(profile, {}),
        }
