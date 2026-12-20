"""Real-HTTP model benchmark harness tested against a local mock provider."""

from __future__ import annotations

import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.model_benchmark import (
    ModelProviderError,
    call_profile,
    call_with_fallback,
    evaluate_answer,
    render_model_benchmark_markdown,
    run_model_benchmark,
)
from ctf_hunter_mcp.model_router import normalize_profile


class _ProviderHandler(BaseHTTPRequestHandler):
    requests: list[dict] = []

    def log_message(self, format, *args):  # noqa: A002
        return

    def _json(self, code: int, payload: dict) -> None:
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _answer(self, prompt: str) -> str:
        if "gcd(1071, 462)" in prompt:
            return "21"
        if "deterministic_review" in prompt or "independent CTF flag" in prompt.lower():
            return json.dumps({
                "agrees": True,
                "verdict": "confirmed_artifact",
                "reason": "artifact evidence verified",
            })
        if "Classify the CTF" in prompt and "buffer overflow" in prompt:
            return "pwn"
        if "base64 token" in prompt:
            return "flag{model_benchmark_b64_ok}"
        if "Compute 17^(-1) mod 3120" in prompt:
            return "2753"
        if "Extract the flag" in prompt:
            return "flag{model_benchmark_extract_ok}"
        return "unknown"

    def do_POST(self):  # noqa: N802
        length = int(self.headers.get("Content-Length") or 0)
        payload = json.loads(self.rfile.read(length).decode("utf-8"))
        type(self).requests.append({"path": self.path, "payload": payload, "headers": dict(self.headers)})
        if self.path == "/v1/chat/completions":
            model = payload.get("model")
            if model == "fail-model":
                self._json(500, {"error": {"message": "simulated provider failure"}})
                return
            prompt = payload["messages"][-1]["content"]
            content = self._answer(prompt)
            self._json(200, {
                "choices": [{"message": {"role": "assistant", "content": content}}],
                "usage": {"prompt_tokens": 11, "completion_tokens": 3},
            })
            return
        if self.path == "/api/chat":
            prompt = payload["messages"][-1]["content"]
            self._json(200, {
                "message": {"role": "assistant", "content": self._answer(prompt)},
                "prompt_eval_count": 9,
                "eval_count": 2,
            })
            return
        if self.path in {"/messages", "/v1/messages"}:
            auth = ""
            for key, value in self.headers.items():
                if key.lower() == "x-api-key":
                    auth = value
            if auth != "test-anthropic-key":
                self._json(401, {"type": "error", "error": {"type": "authentication_error", "message": "bad key"}})
                return
            prompt = payload["messages"][-1]["content"]
            self._json(200, {
                "content": [{"type": "text", "text": self._answer(prompt)}],
                "usage": {"input_tokens": 10, "output_tokens": 4},
            })
            return
        self._json(404, {"error": "not found"})


@pytest.fixture
def provider_server():
    _ProviderHandler.requests = []
    server = ThreadingHTTPServer(("127.0.0.1", 0), _ProviderHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}", _ProviderHandler.requests
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)


def _profiles(base_url: str) -> dict[str, dict]:
    return {
        "good": normalize_profile("good", {
            "provider": "openai-compatible",
            "model": "good-model",
            "base_url": base_url,
            "api_style": "openai",
            "capabilities": ["reasoning", "fast"],
            "context_window": 128000,
            "fallbacks": ["local"],
        }),
        "failing": normalize_profile("failing", {
            "provider": "openai-compatible",
            "model": "fail-model",
            "base_url": base_url,
            "api_style": "openai",
            "capabilities": ["reasoning", "systems"],
            "context_window": 128000,
            "fallbacks": ["good"],
        }),
        "local": normalize_profile("local", {
            "provider": "ollama",
            "model": "local-model",
            "base_url": base_url,
            "api_style": "ollama",
            "capabilities": ["reasoning", "code"],
            "context_window": 128000,
        }),
    }


def test_call_profile_openai_and_ollama_and_errors(provider_server):
    base_url, requests = provider_server
    profiles = _profiles(base_url)
    messages = [{"role": "user", "content": "Compute gcd(1071, 462). Reply with only the integer."}]
    openai_result = call_profile(profiles["good"], messages)
    assert openai_result["content"].strip() == "21"
    assert openai_result["tokens_in"] == 11
    assert openai_result["tokens_out"] == 3
    assert openai_result["model"] == "good-model"
    ollama_result = call_profile(profiles["local"], messages)
    assert ollama_result["content"] == "21"
    assert ollama_result["tokens_in"] == 9
    assert ollama_result["tokens_out"] == 2
    assert any(item["path"] == "/api/chat" for item in requests)
    with pytest.raises(ModelProviderError):
        call_profile(profiles["failing"], messages)
    no_url = normalize_profile("nourl", {"model": "x", "capabilities": ["reasoning"]})
    with pytest.raises(ModelProviderError, match="base_url"):
        call_profile(no_url, messages)
    keyed = normalize_profile(
        "keyed", {"model": "x", "base_url": base_url, "api_key_env": "MISSING_MODEL_KEY_ENV"}
    )
    with pytest.raises(ModelProviderError, match="API key"):
        call_profile(keyed, messages)


def test_model_review_candidate_with_mock_provider(provider_server, tmp_path):
    from ctf_hunter_mcp.config import Settings
    from ctf_hunter_mcp.verification import model_review_candidate

    base_url, requests = provider_server
    profiles_path = tmp_path / "profiles.json"
    profiles_path.write_text(json.dumps({
        "profiles": {
            "reviewer": {
                "provider": "openai-compatible",
                "model": "good-model",
                "base_url": base_url,
                "api_style": "openai",
                "capabilities": ["reasoning", "verification"],
            }
        }
    }), encoding="utf-8")
    settings = Settings(
        workspace=tmp_path / "ws",
        challenges_dir=tmp_path / "c",
        reports_dir=tmp_path / "r",
        knowledge_dir=tmp_path / "k",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        model_profiles_file=profiles_path,
        model_review_enabled=True,
        model_review_profile="reviewer",
        model_review_timeout_seconds=10,
    )
    review = model_review_candidate(
        settings,
        {"name": "Review mock", "category": "web"},
        "flag{review_mock_ok}",
        status="strong_candidate",
        deterministic_review={
            "verdict": "confirmed_artifact",
            "checks": {"format_valid": True, "artifact_refs_valid": 1},
        },
        refs=[{"type": "attachment", "source": "artifact.txt", "offset": 0}],
    )
    assert review["enabled"] is True and review["configured"] is True
    assert review["ok"] is True
    assert review["agrees"] is True
    assert review["verdict"] == "confirmed_artifact"
    assert review["profile"] == "reviewer"
    assert any(
        "independent CTF flag" in str(item["payload"].get("messages", [{}])[0].get("content", "")).lower()
        or "system" in str(item["payload"].get("messages", [{}])[0])
        for item in requests
    )

    disabled = Settings(
        workspace=tmp_path / "ws",
        challenges_dir=tmp_path / "c",
        reports_dir=tmp_path / "r",
        knowledge_dir=tmp_path / "k",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        model_profiles_file=profiles_path,
        model_review_enabled=False,
    )
    skipped = model_review_candidate(
        disabled, {"name": "x", "category": "web"}, "flag{x}",
        status="candidate", deterministic_review={}, refs=[],
    )
    assert skipped["enabled"] is False and skipped["skipped"] is True


def test_model_review_candidate_provider_error_is_advisory(provider_server, tmp_path):
    from ctf_hunter_mcp.config import Settings
    from ctf_hunter_mcp.verification import model_review_candidate

    base_url, _requests = provider_server
    profiles_path = tmp_path / "profiles.json"
    profiles_path.write_text(json.dumps({
        "profiles": {
            "broken": {
                "provider": "openai-compatible",
                "model": "fail-model",
                "base_url": base_url,
                "api_style": "openai",
                "capabilities": ["reasoning", "verification"],
            }
        }
    }), encoding="utf-8")
    settings = Settings(
        workspace=tmp_path / "ws",
        challenges_dir=tmp_path / "c",
        reports_dir=tmp_path / "r",
        knowledge_dir=tmp_path / "k",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        model_profiles_file=profiles_path,
        model_review_enabled=True,
        model_review_profile="broken",
        model_review_timeout_seconds=10,
    )
    review = model_review_candidate(
        settings,
        {"name": "Broken provider", "category": "misc"},
        "flag{still_evidence_backed}",
        status="strong_candidate",
        deterministic_review={"verdict": "confirmed_artifact", "checks": {}},
        refs=[],
    )
    assert review["enabled"] is True
    assert review["configured"] is True
    assert review["ok"] is False
    assert review["error"]


def test_env_profile_discovery_and_review_env_fallback(provider_server, monkeypatch, tmp_path):
    from ctf_hunter_mcp.config import Settings
    from ctf_hunter_mcp.model_benchmark import load_env_profiles
    from ctf_hunter_mcp.verification import model_review_candidate

    base_url, _requests = provider_server
    monkeypatch.setenv("OPENAI_API_KEY", "test-openai-key")
    monkeypatch.setenv("OPENAI_BASE_URL", base_url + "/v1")
    monkeypatch.setenv("OPENAI_MODEL", "good-model")
    profiles, discovery = load_env_profiles()
    assert "env-openai" in profiles
    assert profiles["env-openai"]["api_key_env"] == "OPENAI_API_KEY"
    assert discovery["credentials_loaded"] >= 1
    assert "test-openai-key" not in json.dumps(discovery)
    result = call_profile(
        profiles["env-openai"],
        [{"role": "user", "content": "Compute gcd(1071, 462). Reply with only the integer."}],
    )
    assert result["content"].strip() == "21"

    settings = Settings(
        workspace=tmp_path / "ws",
        challenges_dir=tmp_path / "c",
        reports_dir=tmp_path / "r",
        knowledge_dir=tmp_path / "k",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        model_profiles_file=tmp_path / "missing-profiles.json",
        model_review_enabled=True,
        model_review_profile="env-openai",
        model_review_timeout_seconds=10,
    )
    review = model_review_candidate(
        settings,
        {"name": "Env review", "category": "misc"},
        "flag{env_review_ok}",
        status="strong_candidate",
        deterministic_review={"verdict": "confirmed_artifact", "checks": {}},
        refs=[],
    )
    assert review["ok"] is True
    assert review["agrees"] is True
    assert review["profile"] == "env-openai"


def test_fallback_chain_uses_declared_profile(provider_server):
    base_url, _ = provider_server
    profiles = _profiles(base_url)
    messages = [{"role": "user", "content": "Compute gcd(1071, 462). Reply with only the integer."}]
    result = call_with_fallback(profiles, "failing", messages)
    assert result["ok"] is True
    assert result["used_profile"] == "good"
    assert result["fallback_used"] is True
    assert [attempt["profile"] for attempt in result["attempts"]] == ["failing", "good"]
    assert result["attempts"][0]["ok"] is False
    # Without fallback profiles, failure is reported honestly.
    single = {"failing": profiles["failing"]}
    failed = call_with_fallback(single, "failing", messages)
    assert failed["ok"] is False
    assert failed["used_profile"] == ""


def test_run_model_benchmark_metrics_fallback_and_db_outcomes(provider_server, tmp_path):
    base_url, requests = provider_server
    profiles = _profiles(base_url)
    db = Database(tmp_path / "bench.db")
    tasks = ["classify-pwn", "math-gcd", "base64-decode"]
    report = run_model_benchmark(
        profiles,
        profile_names=["good", "failing", "local"],
        task_ids=tasks,
        max_tasks=0,
        db=db,
    )
    assert report["configured"] is True
    assert report["tasks"] == 3
    assert report["profiles"]["good"]["accuracy"] == 1.0
    assert report["profiles"]["good"]["call_success_rate"] == 1.0
    assert report["profiles"]["good"]["fallback_used"] == 0
    assert report["profiles"]["good"]["tokens_in"] == 33
    assert report["profiles"]["good"]["tokens_out"] == 9
    assert report["profiles"]["local"]["accuracy"] == 1.0
    assert report["profiles"]["local"]["tokens_in"] == 27
    failing = report["profiles"]["failing"]
    assert failing["accuracy"] == 1.0
    assert failing["call_success_rate"] == 1.0
    assert failing["fallback_used"] == 3
    assert report["best_profile"] in {"good", "failing", "local"}
    # Fallback disabled: failing profile has zero call success.
    strict = run_model_benchmark(
        profiles, profile_names=["failing"], task_ids=["math-gcd"], allow_fallback=False
    )
    assert strict["profiles"]["failing"]["call_success_rate"] == 0.0
    assert strict["profiles"]["failing"]["accuracy"] == 0.0
    stats = db.model_outcome_stats()
    assert stats["good"]["runs"] >= 3
    assert stats["failing"]["runs"] >= 1
    assert stats["local"]["runs"] >= 3
    markdown = render_model_benchmark_markdown(report)
    assert "# Model Benchmark Report" in markdown
    assert "good" in markdown and "failing" in markdown and "local" in markdown
    assert any(item["path"] == "/v1/chat/completions" for item in requests)


def test_anthropic_compatible_provider_and_opencode_discovery(
    provider_server, tmp_path, monkeypatch
):
    from ctf_hunter_mcp.model_benchmark import load_opencode_profiles

    base_url, requests = provider_server
    monkeypatch.setenv("TEST_ANTHROPIC_KEY", "test-anthropic-key")
    profile = normalize_profile("claude-test", {
        "provider": "anthropic-compatible",
        "model": "claude-haiku-test",
        "base_url": base_url + "/v1",
        "api_style": "anthropic-compatible",
        "api_key_env": "TEST_ANTHROPIC_KEY",
        "capabilities": ["reasoning"],
        "context_window": 200000,
    })
    assert profile["api_style"] == "anthropic"
    messages = [{"role": "user", "content": "Compute gcd(1071, 462). Reply with only the integer."}]
    result = call_profile(profile, messages)
    assert result["content"] == "21"
    assert result["tokens_in"] == 10
    assert result["tokens_out"] == 4
    assert result["duration_ms"] >= 0
    assert any(item["path"] in {"/messages", "/v1/messages"} for item in requests)

    config = tmp_path / "opencode.json"
    config.write_text(json.dumps({
        "providers": {
            "laalaa": {
                "name": "Laalaa Gateway",
                "package": "@opencode/ai/providers/anthropic-compatible",
                "settings": {
                    "baseURL": base_url + "/v1",
                    "apiKey": "test-anthropic-key",
                },
                "models": {
                    "claude-haiku-5.5": {"name": "Claude Haiku 5.5", "limit": {"context": 200000}},
                    "claude-opus-5": {"name": "Claude Opus 5", "limit": {"context": 200000}},
                },
            }
        }
    }), encoding="utf-8")
    discovered, discovery = load_opencode_profiles(config, model_filter="haiku")
    assert len(discovered) == 1
    name = next(iter(discovered))
    item = discovered[name]
    assert item["api_style"] == "anthropic"
    assert item["model"] == "claude-haiku-5.5"
    assert item["base_url"] == base_url + "/v1"
    assert item["api_key_env"]
    assert os.environ[item["api_key_env"]] == "test-anthropic-key"
    assert "test-anthropic-key" not in json.dumps(discovered)
    assert "test-anthropic-key" not in json.dumps(discovery)
    assert discovery["credentials_loaded"] == 1
    assert discovery["profiles"][0]["name"] == name
    # The discovered profile is callable through the same HTTP path.
    called = call_profile(item, messages)
    assert called["content"] == "21"


def test_unconfigured_benchmark_and_answer_evaluator():
    report = run_model_benchmark({})
    assert report["configured"] is False
    assert report["error"] == "no model profiles configured"
    assert "No profiles" not in render_model_benchmark_markdown(report) or "Error:" in render_model_benchmark_markdown(report)
    assert evaluate_answer(" 21\n", "21") is True
    assert evaluate_answer("flag{x}", "flag{x}", "exact") is True
    assert evaluate_answer("answer: flag{x}", "flag{x}", "contains") is True
    assert evaluate_answer("22", "21") is False
