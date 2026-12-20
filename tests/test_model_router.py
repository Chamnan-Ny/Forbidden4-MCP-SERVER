"""Capability-aware model routing, fallback chains, and outcome stats."""

from __future__ import annotations

import json
from pathlib import Path

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.model_router import ModelRouter, requirements_for


def _profiles(tmp_path: Path) -> Path:
    path = tmp_path / "profiles.json"
    path.write_text(json.dumps({
        "profiles": {
            "fast": {
                "provider": "test", "model": "fast-model",
                "capabilities": ["fast", "reasoning"],
                "context_window": 32000,
                "cost_in_per_mtok": 0.1, "cost_out_per_mtok": 0.2,
                "speed_tier": "fast", "fallbacks": ["strong"],
            },
            "strong": {
                "provider": "test", "model": "strong-model",
                "capabilities": [
                    "reasoning", "systems", "code", "mathematical",
                    "long_context", "planning", "verification",
                ],
                "context_window": 200000,
                "cost_in_per_mtok": 3.0, "cost_out_per_mtok": 15.0,
                "speed_tier": "strong", "fallbacks": ["fast"],
            },
            "local": {
                "provider": "ollama", "model": "local-model",
                "capabilities": ["reasoning", "code", "long_context"],
                "context_window": 128000,
                "cost_in_per_mtok": 0.0, "cost_out_per_mtok": 0.0,
                "speed_tier": "balanced", "fallbacks": ["strong"],
            },
            "disabled": {
                "provider": "test", "model": "disabled",
                "capabilities": ["reasoning", "fast"],
                "context_window": 100000, "enabled": False,
            },
        }
    }))
    return path


def _router(tmp_path: Path, profile_file: Path) -> tuple[ModelRouter, Database, Settings]:
    settings = Settings(
        workspace=tmp_path / "workspace",
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        model_profiles_file=profile_file,
    )
    db = Database(settings.db_path)
    return ModelRouter(settings, db), db, settings


def test_requirements_mapping_for_categories_and_complexity():
    recon = requirements_for("recon", complexity="easy")
    assert recon["requirements"] == ["fast"]
    pwn = requirements_for("exploitation", complexity="hard")
    assert {"reasoning", "systems", "code"} <= set(pwn["requirements"])
    crypto = requirements_for("cryptanalysis", complexity="medium")
    assert "mathematical" in crypto["requirements"]
    hybrid = requirements_for("multi_stage", complexity="hard")
    assert {"reasoning", "long_context"} <= set(hybrid["requirements"])
    auto = requirements_for("auto", complexity="medium", category="crypto")
    assert auto["task_type"] == "cryptanalysis"
    explicit = requirements_for("auto", complexity="medium", category="web", context_tokens=5000)
    assert explicit["estimated_context_tokens"] == 5000


def test_routes_by_complexity_category_and_context(tmp_path):
    router, _, _ = _router(tmp_path, _profiles(tmp_path))
    easy = router.route("recon", complexity="easy")
    assert easy["configured"] is True
    assert easy["primary"]["name"] == "fast"
    assert easy["primary"]["compatible"] is True
    assert easy["chain"][0] == "fast"
    assert "strong" in easy["chain"]

    pwn = router.route("exploitation", complexity="hard")
    assert pwn["primary"]["name"] == "strong"
    assert pwn["primary"]["compatible"] is True
    assert pwn["fallbacks"]

    crypto = router.route("auto", complexity="medium", category="crypto")
    assert crypto["primary"]["name"] == "strong"
    assert "mathematical" in crypto["task"]["requirements"]

    # Context overflow disqualifies the small-window fast profile.
    huge = router.route("classification", complexity="medium", context_tokens=150000)
    assert huge["primary"]["name"] in {"strong", "local"}
    assert huge["primary"]["fits_context"] is True
    fast = next(
        (item for item in huge["fallbacks"] if item["name"] == "fast"), None
    )
    assert fast is not None and fast["fits_context"] is False

    excluded = router.route("exploitation", complexity="hard", exclude=["strong"])
    assert excluded["primary"]["name"] != "strong"
    status = router.status()
    assert status["configured"] is True
    assert status["profile_count"] == 4
    assert any(item["name"] == "disabled" and item["enabled"] is False for item in status["profiles"])


def test_unconfigured_routing_is_honest(tmp_path):
    router, _, _ = _router(tmp_path, tmp_path / "missing.json")
    result = router.route("exploitation", complexity="expert")
    assert result["configured"] is False
    assert result["primary"] is None
    assert result["chain"] == []
    assert "no model profiles configured" in result["reason"]
    status = router.status()
    assert status["configured"] is False


def test_outcome_tracking_updates_routing_stats(tmp_path):
    router, db, _ = _router(tmp_path, _profiles(tmp_path))
    before = router.route("exploitation", complexity="hard")["primary"]["name"]
    for _ in range(4):
        router.outcome(
            profile="local", challenge_id="ch1", task_type="exploitation",
            category="pwn", complexity="hard", success=True,
            tokens_in=100, tokens_out=50, duration_ms=200,
        )
    router.outcome(
        profile="strong", challenge_id="ch1", task_type="exploitation",
        category="pwn", complexity="hard", success=False, error="timeout",
    )
    stats = db.model_outcome_stats()
    assert stats["local"]["runs"] == 4
    assert stats["local"]["success_rate"] == 1.0
    assert stats["strong"]["runs"] == 1
    assert stats["strong"]["success_rate"] == 0.0
    assert db.model_outcome_stats()["local"]["avg_tokens"] == 150.0
    recorded = router.outcome(profile="unknown-profile", success=True)
    assert recorded["ok"] is True and recorded["known_profile"] is False
    # Routing remains valid with recorded outcomes.
    after = router.route("exploitation", complexity="hard")
    assert after["primary"] is not None
    assert after["primary"]["name"] in {"strong", "local", "fast"}
    assert before in {"fast", "strong", "local"}
