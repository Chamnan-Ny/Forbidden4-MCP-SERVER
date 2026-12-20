"""Real-provider model benchmarking harness (OpenAI-compatible and Ollama).

This module calls configured provider endpoints over HTTP only when profiles
declare a ``base_url``. It never invents provider availability or results:
missing endpoints/credentials return explicit errors, and all calls use stdlib
HTTP with timeouts and response caps. Outcomes can be persisted into
``model_outcomes`` so the ModelRouter adapts from real benchmark telemetry.
"""

from __future__ import annotations

import json
import logging
import os
import re
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .db import Database
from .model_router import load_profiles, normalize_profile

LOG = logging.getLogger(__name__)

MAX_RESPONSE_BYTES = 2 * 1024 * 1024

MODEL_BENCHMARK_TASKS: list[dict[str, Any]] = [
    {
        "id": "classify-pwn",
        "task_type": "classification",
        "category": "pwn",
        "complexity": "easy",
        "prompt": (
            "Classify the CTF challenge into exactly one category from: pwn, web, crypto, "
            "forensics, reverse, osint, misc, stego. Reply with only the category word.\n"
            "Challenge: A remote ELF service has a stack buffer overflow, a ROP chain and a libc leak."
        ),
        "expected": "pwn",
        "match": "exact",
    },
    {
        "id": "classify-web",
        "task_type": "classification",
        "category": "web",
        "complexity": "medium",
        "prompt": (
            "Classify the CTF challenge into exactly one category from: pwn, web, crypto, "
            "forensics, reverse, osint, misc, stego. Reply with only the category word.\n"
            "Challenge: A web app reflects a SQL injection in its login form; the admin JWT is in a cookie."
        ),
        "expected": "web",
        "match": "exact",
    },
    {
        "id": "classify-crypto",
        "task_type": "classification",
        "category": "crypto",
        "complexity": "medium",
        "prompt": (
            "Classify the CTF challenge into exactly one category from: pwn, web, crypto, "
            "forensics, reverse, osint, misc, stego. Reply with only the category word.\n"
            "Challenge: Two RSA moduli share a common prime; decrypt the AES key and XOR ciphertext."
        ),
        "expected": "crypto",
        "match": "exact",
    },
    {
        "id": "classify-reverse",
        "task_type": "classification",
        "category": "reverse",
        "complexity": "hard",
        "prompt": (
            "Classify the CTF challenge into exactly one category from: pwn, web, crypto, "
            "forensics, reverse, osint, misc, stego. Reply with only the category word.\n"
            "Challenge: An obfuscated ELF crackme uses a custom virtual machine; decompile it with Ghidra."
        ),
        "expected": "reverse",
        "match": "exact",
    },
    {
        "id": "extract-flag",
        "task_type": "verification",
        "category": "misc",
        "complexity": "easy",
        "prompt": (
            "Extract the flag from the text and reply with only the flag value.\n"
            "Text: decoded output => flag{model_benchmark_extract_ok}"
        ),
        "expected": "flag{model_benchmark_extract_ok}",
        "match": "exact",
    },
    {
        "id": "math-gcd",
        "task_type": "cryptanalysis",
        "category": "crypto",
        "complexity": "easy",
        "prompt": "Compute gcd(1071, 462). Reply with only the integer.",
        "expected": "21",
        "match": "exact",
    },
    {
        "id": "crypto-modinv",
        "task_type": "cryptanalysis",
        "category": "crypto",
        "complexity": "medium",
        "prompt": "Compute 17^(-1) mod 3120. Reply with only the integer.",
        "expected": "2753",
        "match": "exact",
    },
    {
        "id": "base64-decode",
        "task_type": "recon",
        "category": "web",
        "complexity": "easy",
        "prompt": (
            "Decode the base64 token and reply with only the decoded text: "
            "ZmxhZ3ttb2RlbF9iZW5jaG1hcmtfYjY0X29rfQ=="
        ),
        "expected": "flag{model_benchmark_b64_ok}",
        "match": "exact",
    },
]


class ModelProviderError(RuntimeError):
    """Raised when a configured provider call fails."""


def _clean_answer(value: str) -> str:
    text = str(value or "").strip()
    if text.startswith("```"):
        text = text.strip("`")
        text = text.splitlines()[-1] if text.splitlines() else text
    return text.strip().strip('"').strip("'").strip()


def evaluate_answer(answer: str, expected: str, match: str = "exact") -> bool:
    cleaned = _clean_answer(answer)
    if match == "contains":
        return expected.lower() in str(answer or "").lower()
    return cleaned.lower() == str(expected or "").strip().lower()


def _post_json(url: str, payload: dict[str, Any], headers: dict[str, str], timeout: int) -> dict[str, Any]:
    data = json.dumps(payload).encode("utf-8")
    request_headers = {"User-Agent": "ctf-hunter-model-benchmark/0.7", **headers}
    request = urllib.request.Request(url, data=data, method="POST", headers=request_headers)
    try:
        with urllib.request.urlopen(request, timeout=max(1, int(timeout))) as response:
            raw = response.read(MAX_RESPONSE_BYTES)
    except urllib.error.HTTPError as exc:
        body = exc.read(2000).decode("utf-8", errors="replace")
        raise ModelProviderError(f"HTTP {exc.code}: {body[:500]}") from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise ModelProviderError(f"provider request failed: {exc}") from exc
    try:
        parsed = json.loads(raw.decode("utf-8", errors="replace"))
    except ValueError as exc:
        raise ModelProviderError("provider returned non-JSON response") from exc
    if not isinstance(parsed, dict):
        raise ModelProviderError("provider returned unexpected JSON shape")
    return parsed


def call_profile(
    profile: dict[str, Any],
    messages: list[dict[str, str]],
    *,
    max_tokens: int = 256,
    temperature: float = 0.0,
    timeout: int = 30,
) -> dict[str, Any]:
    """Call one configured provider profile using its declared endpoint."""
    base_url = str(profile.get("base_url") or "").strip().rstrip("/")
    if not base_url:
        raise ModelProviderError(
            f"profile {profile.get('name')} has no base_url configured"
        )
    style = str(profile.get("api_style") or "openai").lower()
    api_key_env = str(profile.get("api_key_env") or "")
    api_key = str(os.environ.get(api_key_env) or "") if api_key_env else ""
    if api_key_env and not api_key:
        raise ModelProviderError(
            f"profile {profile.get('name')} requires API key in env {api_key_env}"
        )
    started = time.perf_counter()
    if style == "ollama":
        url = base_url + "/api/chat"
        payload = {
            "model": profile.get("model"),
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": float(temperature),
                "num_predict": int(max_tokens),
            },
        }
        headers = {"Content-Type": "application/json", "Accept": "application/json"}
        data = _post_json(url, payload, headers, timeout)
        message = data.get("message") if isinstance(data, dict) else None
        content = str((message or {}).get("content") or "") if isinstance(message, dict) else ""
        tokens_in = int(data.get("prompt_eval_count") or 0)
        tokens_out = int(data.get("eval_count") or 0)
    elif style == "anthropic":
        if base_url.endswith("/messages"):
            url = base_url
        elif base_url.endswith("/v1"):
            url = base_url + "/messages"
        else:
            url = base_url + "/v1/messages"
        system_parts: list[str] = []
        chat_messages: list[dict[str, str]] = []
        for item in messages:
            role = str(item.get("role") or "user")
            content_text = str(item.get("content") or "")
            if role == "system":
                system_parts.append(content_text)
            else:
                chat_messages.append({
                    "role": "assistant" if role == "assistant" else "user",
                    "content": content_text,
                })
        payload: dict[str, Any] = {
            "model": profile.get("model"),
            "max_tokens": int(max_tokens),
            "temperature": float(temperature),
            "messages": chat_messages,
        }
        if system_parts:
            payload["system"] = "\n\n".join(system_parts)
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "anthropic-version": "2023-06-01",
        }
        if api_key:
            headers["x-api-key"] = api_key
        data = _post_json(url, payload, headers, timeout)
        blocks = data.get("content") if isinstance(data, dict) else []
        content = "".join(
            str(block.get("text") or "")
            for block in blocks
            if isinstance(block, dict) and block.get("type") in {None, "text"}
        ) if isinstance(blocks, list) else ""
        usage = data.get("usage") if isinstance(data.get("usage"), dict) else {}
        tokens_in = int(usage.get("input_tokens") or 0)
        tokens_out = int(usage.get("output_tokens") or 0)
    else:
        if base_url.endswith("/chat/completions"):
            url = base_url
        elif base_url.endswith("/v1"):
            url = base_url + "/chat/completions"
        else:
            url = base_url + "/v1/chat/completions"
        payload = {
            "model": profile.get("model"),
            "messages": messages,
            "max_tokens": int(max_tokens),
            "temperature": float(temperature),
        }
        headers = {"Content-Type": "application/json", "Accept": "application/json"}
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
        data = _post_json(url, payload, headers, timeout)
        choices = data.get("choices") if isinstance(data, dict) else None
        first = choices[0] if isinstance(choices, list) and choices else {}
        message = first.get("message") if isinstance(first, dict) else {}
        content = str((message or {}).get("content") or "") if isinstance(message, dict) else ""
        usage = data.get("usage") if isinstance(data.get("usage"), dict) else {}
        tokens_in = int(usage.get("prompt_tokens") or 0)
        tokens_out = int(usage.get("completion_tokens") or 0)
    if not content.strip():
        raise ModelProviderError("provider returned empty content")
    return {
        "profile": profile.get("name", ""),
        "provider": profile.get("provider", ""),
        "model": profile.get("model", ""),
        "content": content,
        "tokens_in": max(0, tokens_in),
        "tokens_out": max(0, tokens_out),
        "duration_ms": int((time.perf_counter() - started) * 1000),
    }


def call_with_fallback(
    profiles: dict[str, dict[str, Any]],
    primary_name: str,
    messages: list[dict[str, str]],
    *,
    max_tokens: int = 256,
    temperature: float = 0.0,
    timeout: int = 30,
) -> dict[str, Any]:
    """Try a profile and its fallback chain; return the successful call details."""
    primary = profiles.get(primary_name)
    if not primary:
        return {
            "ok": False,
            "used_profile": "",
            "fallback_used": False,
            "attempts": [],
            "error": f"unknown profile: {primary_name}",
        }
    order = [primary_name]
    for name in primary.get("fallbacks") or []:
        if name in profiles and name not in order:
            order.append(name)
    for name in sorted(profiles):
        if name not in order and profiles[name].get("enabled", True):
            order.append(name)
    attempts: list[dict[str, Any]] = []
    for name in order:
        profile = profiles.get(name)
        if not profile or not profile.get("enabled", True):
            continue
        try:
            result = call_profile(
                profile, messages, max_tokens=max_tokens,
                temperature=temperature, timeout=timeout,
            )
            attempts.append({
                "profile": name,
                "ok": True,
                "duration_ms": result["duration_ms"],
                "tokens_in": result["tokens_in"],
                "tokens_out": result["tokens_out"],
            })
            return {
                "ok": True,
                **result,
                "used_profile": name,
                "fallback_used": name != primary_name,
                "attempts": attempts,
            }
        except ModelProviderError as exc:
            attempts.append({
                "profile": name,
                "ok": False,
                "error": str(exc)[:500],
            })
    return {
        "ok": False,
        "used_profile": "",
        "fallback_used": False,
        "attempts": attempts,
        "error": "all profiles failed",
    }


def run_model_benchmark(
    profiles: dict[str, dict[str, Any]],
    *,
    profile_names: list[str] | None = None,
    task_ids: list[str] | None = None,
    max_tasks: int = 0,
    max_tokens: int = 256,
    temperature: float = 0.0,
    timeout: int = 30,
    allow_fallback: bool = True,
    db: Database | None = None,
) -> dict[str, Any]:
    tasks = list(MODEL_BENCHMARK_TASKS)
    if task_ids:
        wanted = set(task_ids)
        tasks = [task for task in tasks if task["id"] in wanted]
    if max_tasks and max_tasks > 0:
        tasks = tasks[:max_tasks]
    requested = list(profile_names or [])
    selected_names = requested or [
        name for name, profile in sorted(profiles.items()) if profile.get("enabled", True)
    ]
    selected_names = [
        name for name in selected_names
        if name in profiles and profiles[name].get("enabled", True)
    ]
    report: dict[str, Any] = {
        "benchmark": "ctf-hunter-model-benchmark",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "configured": bool(profiles),
        "profile_file_profiles": sorted(profiles),
        "tasks": len(tasks),
        "profiles": {},
        "task_ids": [task["id"] for task in tasks],
        "note": (
            "Calls configured provider base_url endpoints over HTTP; outcomes are "
            "persisted only when a Database is supplied."
        ),
    }
    if not profiles:
        report["error"] = "no model profiles configured"
        return report
    if not selected_names:
        report["error"] = "no enabled/selected model profiles"
        return report
    for name in selected_names:
        profile = profiles[name]
        profile_results = []
        correct_count = 0
        call_ok_count = 0
        fallback_used_count = 0
        total_tokens_in = 0
        total_tokens_out = 0
        total_cost = 0.0
        latencies: list[int] = []
        for task in tasks:
            messages = [
                {
                    "role": "system",
                    "content": "You are a precise CTF assistant. Follow the output format instruction exactly.",
                },
                {"role": "user", "content": task["prompt"]},
            ]
            if allow_fallback:
                result = call_with_fallback(
                    profiles, name, messages,
                    max_tokens=max_tokens, temperature=temperature, timeout=timeout,
                )
            else:
                single = {name: profile}
                result = call_with_fallback(
                    single, name, messages,
                    max_tokens=max_tokens, temperature=temperature, timeout=timeout,
                )
            if result.get("ok"):
                call_ok_count += 1
                if result.get("fallback_used"):
                    fallback_used_count += 1
                correct = evaluate_answer(
                    result.get("content", ""), task["expected"], task.get("match", "exact")
                )
                if correct:
                    correct_count += 1
                tokens_in = int(result.get("tokens_in") or 0)
                tokens_out = int(result.get("tokens_out") or 0)
                total_tokens_in += tokens_in
                total_tokens_out += tokens_out
                latencies.append(int(result.get("duration_ms") or 0))
                used = profiles.get(result.get("used_profile", ""), profile)
                total_cost += (
                    tokens_in / 1_000_000 * float(used.get("cost_in_per_mtok") or 0.0)
                    + tokens_out / 1_000_000 * float(used.get("cost_out_per_mtok") or 0.0)
                )
                entry = {
                    "task_id": task["id"],
                    "correct": correct,
                    "answer": _clean_answer(result.get("content", ""))[:300],
                    "used_profile": result.get("used_profile", ""),
                    "fallback_used": bool(result.get("fallback_used")),
                    "tokens_in": tokens_in,
                    "tokens_out": tokens_out,
                    "duration_ms": int(result.get("duration_ms") or 0),
                    "attempts": len(result.get("attempts") or []),
                }
            else:
                correct = False
                entry = {
                    "task_id": task["id"],
                    "correct": False,
                    "answer": "",
                    "error": str(result.get("error") or "call failed")[:500],
                    "attempts": result.get("attempts") or [],
                }
            profile_results.append(entry)
            if db is not None:
                try:
                    for attempt in result.get("attempts") or []:
                        if not attempt.get("ok"):
                            db.add_model_outcome(
                                profile=str(attempt.get("profile") or name),
                                challenge_id=f"model-benchmark:{task['id']}",
                                task_type=str(task["task_type"]),
                                category=str(task["category"]),
                                complexity=str(task["complexity"]),
                                success=False,
                                duration_ms=int(attempt.get("duration_ms") or 0),
                                error=str(attempt.get("error") or "provider_error")[:1000],
                            )
                    if result.get("ok"):
                        used_name = result.get("used_profile") or name
                        used_ok = entry.get("correct", False)
                        db.add_model_outcome(
                            profile=str(used_name),
                            challenge_id=f"model-benchmark:{task['id']}",
                            task_type=str(task["task_type"]),
                            category=str(task["category"]),
                            complexity=str(task["complexity"]),
                            success=bool(used_ok),
                            tokens_in=int(result.get("tokens_in") or 0),
                            tokens_out=int(result.get("tokens_out") or 0),
                            duration_ms=int(result.get("duration_ms") or 0),
                            error="" if used_ok else "incorrect_answer",
                        )
                except Exception:  # noqa: BLE001 - telemetry must not break benchmarking
                    LOG.debug("model outcome write failed", exc_info=True)
        task_count = len(tasks) or 1
        report["profiles"][name] = {
            "tasks": len(tasks),
            "correct": correct_count,
            "accuracy": round(correct_count / task_count, 4),
            "call_success_rate": round(call_ok_count / task_count, 4),
            "fallback_used": fallback_used_count,
            "tokens_in": total_tokens_in,
            "tokens_out": total_tokens_out,
            "avg_tokens": round((total_tokens_in + total_tokens_out) / task_count, 1),
            "avg_latency_ms": round(sum(latencies) / len(latencies), 1) if latencies else 0.0,
            "estimated_cost_usd": round(total_cost, 6),
            "results": profile_results,
        }
    ranking = sorted(
        report["profiles"].items(),
        key=lambda item: (
            -item[1]["accuracy"],
            item[1]["estimated_cost_usd"],
            item[1]["avg_latency_ms"],
        ),
    )
    report["ranking"] = [name for name, _ in ranking]
    report["best_profile"] = report["ranking"][0] if report["ranking"] else ""
    return report


def render_model_benchmark_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# Model Benchmark Report",
        "",
        f"Generated: {report.get('created_at', '')}  |  Tasks: {report.get('tasks', 0)}  |  "
        f"Configured: {report.get('configured', False)}",
        "",
    ]
    if report.get("error"):
        lines.append(f"Error: {report['error']}")
    discovery = report.get("discovery")
    if isinstance(discovery, dict):
        lines.extend([
            "## Discovery",
            "",
            f"- Config: `{discovery.get('config_path', '')}`",
            f"- Providers: {', '.join(discovery.get('providers') or []) or '(none)'}",
            f"- Profiles: {', '.join(item.get('name', '') for item in discovery.get('profiles') or []) or '(none)'}",
            f"- Credentials loaded: {discovery.get('credentials_loaded', 0)} (values redacted)",
            "",
        ])
        for warning in discovery.get("warnings") or []:
            lines.append(f"- Warning: {warning}")
        if discovery.get("warnings"):
            lines.append("")
    if report.get("profiles"):
        lines.extend([
            "| Profile | Accuracy | Call Success | Fallback Used | Avg Latency ms | Avg Tokens | Est. Cost USD |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
        ])
        for name, data in report["profiles"].items():
            lines.append(
                f"| {name} | {data['accuracy']} | {data['call_success_rate']} | "
                f"{data['fallback_used']} | {data['avg_latency_ms']} | "
                f"{data['avg_tokens']} | {data['estimated_cost_usd']} |"
            )
        lines.extend(["", f"Best profile: `{report.get('best_profile', '')}`"])
        failures: list[str] = []
        for name, data in report["profiles"].items():
            for item in data.get("results") or []:
                raw_attempts = item.get("attempts")
                attempt_errors = [
                    str(attempt.get("error") or "")
                    for attempt in (raw_attempts if isinstance(raw_attempts, list) else [])
                    if isinstance(attempt, dict)
                    and attempt.get("ok") is False
                    and attempt.get("error")
                ]
                if attempt_errors:
                    for error in attempt_errors:
                        failures.append(f"- `{name}` / `{item.get('task_id', '')}`: {error}")
                elif item.get("error"):
                    failures.append(
                        f"- `{name}` / `{item.get('task_id', '')}`: {item['error']}"
                    )
        if failures:
            lines.extend(["", "## Failures", "", *failures[:20]])
    if not report.get("profiles") and not report.get("error"):
        lines.append("No profiles selected.")
    return "\n".join(lines) + "\n"


def redact_secrets(value: Any, secrets: list[str]) -> Any:
    """Recursively replace secret values in a report (never echo credentials)."""
    cleaned = [str(item) for item in secrets if item and len(str(item)) >= 4]
    if not cleaned:
        return value
    if isinstance(value, str):
        output = value
        for secret in cleaned:
            output = output.replace(secret, "<redacted>")
        return output
    if isinstance(value, dict):
        return {
            redact_secrets(key, cleaned): redact_secrets(item, cleaned)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [redact_secrets(item, cleaned) for item in value]
    return value


def load_opencode_profiles(
    config_path: Path | str | None = None,
    *,
    providers: list[str] | None = None,
    model_filter: str = "",
    env_prefix: str = "CTF_OPENCODE_BENCH_KEY_",
) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
    """Discover model profiles from an OpenCode ``opencode.json`` config.

    Supports OpenAI-compatible, Anthropic-compatible, and Ollama providers.
    API keys are copied into process-local environment variables referenced by
    ``api_key_env`` and are never included in the returned profiles or notes.
    """
    path = Path(
        config_path or (Path.home() / ".config" / "opencode" / "opencode.json")
    ).expanduser()
    discovery: dict[str, Any] = {
        "config_path": str(path),
        "providers": [],
        "profiles": [],
        "skipped": [],
        "warnings": [],
        "credentials_loaded": 0,
    }
    profiles: dict[str, dict[str, Any]] = {}
    if not path.is_file():
        discovery["warnings"].append(f"opencode config not found: {path}")
        return profiles, discovery
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        discovery["warnings"].append(f"could not read opencode config: {exc}")
        return profiles, discovery
    raw_providers = config.get("providers") if isinstance(config, dict) else None
    if not isinstance(raw_providers, dict):
        discovery["warnings"].append("opencode config has no providers mapping")
        return profiles, discovery
    wanted = {str(item).strip().lower() for item in (providers or []) if str(item).strip()}
    model_needle = (model_filter or "").strip().lower()
    for provider_name, spec in sorted(raw_providers.items()):
        if not isinstance(spec, dict):
            continue
        if wanted and provider_name.lower() not in wanted:
            continue
        discovery["providers"].append(provider_name)
        settings = spec.get("settings") if isinstance(spec.get("settings"), dict) else {}
        options = spec.get("options") if isinstance(spec.get("options"), dict) else {}
        merged = {**options, **settings}
        base_url = str(
            merged.get("baseURL") or merged.get("base_url") or merged.get("url") or ""
        ).strip().rstrip("/")
        if not base_url:
            discovery["skipped"].append({
                "provider": provider_name,
                "reason": "no baseURL in provider settings",
            })
            continue
        package = str(spec.get("package") or spec.get("npm") or "").lower()
        raw_style = str(
            merged.get("api_style") or spec.get("api_style") or ""
        ).strip().lower()
        if raw_style in {"anthropic", "anthropic-compatible"} or "anthropic" in package:
            style = "anthropic"
        elif raw_style == "ollama" or "ollama" in package:
            style = "ollama"
        else:
            style = "openai"
        api_key = str(
            merged.get("apiKey") or merged.get("api_key") or ""
        ).strip()
        env_name = re.sub(
            r"[^A-Za-z0-9_]+", "_", f"{env_prefix}{provider_name.upper()}"
        ).strip("_") or "CTF_OPENCODE_BENCH_KEY"
        if api_key:
            os.environ[env_name] = api_key
            discovery["credentials_loaded"] += 1
        else:
            discovery["warnings"].append(
                f"provider {provider_name} has no API key; relying on unauthenticated access"
            )
        models_map = spec.get("models") if isinstance(spec.get("models"), dict) else {}
        model_items: list[tuple[str, dict[str, Any]]] = []
        if models_map:
            for model_key, model_value in sorted(models_map.items()):
                model_items.append(
                    (str(model_key), model_value if isinstance(model_value, dict) else {})
                )
        else:
            model_items.append(
                (str(merged.get("model") or spec.get("model") or provider_name), {})
            )
        for model_key, model_meta in model_items:
            model_id = str(model_meta.get("id") or model_key)
            if model_needle and model_needle not in model_key.lower() and model_needle not in model_id.lower():
                continue
            name = re.sub(
                r"[^A-Za-z0-9._-]+", "-", f"oc-{provider_name}-{model_key}"
            ).strip("-")
            if not name or name in profiles:
                continue
            limit = model_meta.get("limit") if isinstance(model_meta.get("limit"), dict) else {}
            profile_data = {
                "name": name,
                "provider": f"opencode:{provider_name}",
                "model": model_id,
                "base_url": base_url,
                "api_style": style,
                "api_key_env": env_name if api_key else "",
                "capabilities": ["reasoning", "code", "long_context"],
                "context_window": int(limit.get("context") or 0),
                "enabled": True,
                "notes": f"discovered from {path.name} provider {provider_name}",
            }
            profiles[name] = normalize_profile(name, profile_data)
            discovery["profiles"].append({
                "name": name,
                "provider": provider_name,
                "model": model_id,
                "base_url": base_url,
                "api_style": style,
                "api_key_env": env_name if api_key else "",
            })
    if not profiles:
        discovery["warnings"].append("no OpenCode provider/model profiles matched")
    return profiles, discovery


def load_env_profiles(
    env: dict[str, str] | None = None,
) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
    """Discover model profiles from standard provider environment variables.

    Supported families: OpenAI-compatible (``OPENAI_API_KEY``), Anthropic
    (``ANTHROPIC_API_KEY``), DeepSeek (``DEEPSEEK_API_KEY``), Ollama
    (``OLLAMA_HOST``), and a generic OpenAI-compatible endpoint
    (``CTF_HUNTER_MODEL_API_KEY`` + ``CTF_HUNTER_MODEL_BASE_URL`` +
    ``CTF_HUNTER_MODEL_NAME``). Secret values are never copied into profiles or
    discovery output; profiles only reference the environment variable name.
    """
    values = dict(os.environ if env is None else env)
    discovery: dict[str, Any] = {
        "source": "environment",
        "checked_env": [
            "OPENAI_API_KEY", "OPENAI_BASE_URL", "OPENAI_MODEL",
            "ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL", "ANTHROPIC_MODEL",
            "DEEPSEEK_API_KEY", "DEEPSEEK_BASE_URL", "DEEPSEEK_MODEL",
            "OLLAMA_HOST", "OLLAMA_MODEL",
            "CTF_HUNTER_MODEL_API_KEY", "CTF_HUNTER_MODEL_BASE_URL",
            "CTF_HUNTER_MODEL_NAME",
        ],
        "profiles": [],
        "skipped": [],
        "warnings": [],
        "credentials_loaded": 0,
    }
    specs = [
        {
            "name": "env-openai",
            "provider": "openai-compatible",
            "key_env": "OPENAI_API_KEY",
            "base_env": "OPENAI_BASE_URL",
            "base_default": "https://api.openai.com/v1",
            "model_env": "OPENAI_MODEL",
            "model_default": "gpt-4o-mini",
            "api_style": "openai",
        },
        {
            "name": "env-anthropic",
            "provider": "anthropic-compatible",
            "key_env": "ANTHROPIC_API_KEY",
            "base_env": "ANTHROPIC_BASE_URL",
            "base_default": "https://api.anthropic.com",
            "model_env": "ANTHROPIC_MODEL",
            "model_default": "claude-3-5-haiku-latest",
            "api_style": "anthropic",
        },
        {
            "name": "env-deepseek",
            "provider": "openai-compatible",
            "key_env": "DEEPSEEK_API_KEY",
            "base_env": "DEEPSEEK_BASE_URL",
            "base_default": "https://api.deepseek.com/v1",
            "model_env": "DEEPSEEK_MODEL",
            "model_default": "deepseek-chat",
            "api_style": "openai",
        },
        {
            "name": "env-custom",
            "provider": "openai-compatible",
            "key_env": "CTF_HUNTER_MODEL_API_KEY",
            "base_env": "CTF_HUNTER_MODEL_BASE_URL",
            "base_default": "",
            "model_env": "CTF_HUNTER_MODEL_NAME",
            "model_default": "model",
            "api_style": "openai",
        },
        {
            "name": "env-ollama",
            "provider": "ollama",
            "key_env": "",
            "base_env": "OLLAMA_HOST",
            "base_default": "",
            "model_env": "OLLAMA_MODEL",
            "model_default": "llama3.1",
            "api_style": "ollama",
        },
    ]
    profiles: dict[str, dict[str, Any]] = {}
    for spec in specs:
        key_env = spec["key_env"]
        key_present = bool(key_env and str(values.get(key_env) or "").strip())
        base_url = str(values.get(spec["base_env"]) or spec["base_default"] or "").strip().rstrip("/")
        if spec["name"] == "env-custom":
            if not base_url:
                discovery["skipped"].append({"name": spec["name"], "reason": "no base URL env"})
                continue
            if not key_present:
                discovery["warnings"].append(
                    f"{spec['name']} has no API key env; relying on unauthenticated access"
                )
        elif spec["name"] == "env-ollama":
            if not base_url:
                discovery["skipped"].append({"name": spec["name"], "reason": "OLLAMA_HOST not set"})
                continue
        elif not key_present:
            discovery["skipped"].append({"name": spec["name"], "reason": f"{key_env} not set"})
            continue
        if not base_url:
            discovery["skipped"].append({"name": spec["name"], "reason": "base URL unavailable"})
            continue
        model = str(values.get(spec["model_env"]) or spec["model_default"]).strip()
        profile_data = {
            "name": spec["name"],
            "provider": spec["provider"],
            "model": model,
            "base_url": base_url,
            "api_style": spec["api_style"],
            "api_key_env": key_env if key_present else "",
            "capabilities": ["reasoning", "code", "long_context"],
            "enabled": True,
            "notes": f"discovered from environment variables for {spec['provider']}",
        }
        profiles[spec["name"]] = normalize_profile(spec["name"], profile_data)
        if key_present:
            discovery["credentials_loaded"] += 1
        discovery["profiles"].append({
            "name": spec["name"],
            "provider": spec["provider"],
            "model": model,
            "base_url": base_url,
            "api_style": spec["api_style"],
            "api_key_env": key_env if key_present else "",
        })
    return profiles, discovery


def load_profiles_for_cli(path: str | Path) -> dict[str, dict[str, Any]]:
    return load_profiles(path)
