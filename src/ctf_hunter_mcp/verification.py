"""Candidate validation, local evidence scoring, and optional CTFd verification."""

from __future__ import annotations

import base64
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from .config import Settings
from .db import Database
from .flags import GENERIC_RE, KNOWN_PREFIXES, _prefix_ok, compile_flag_regex

STATUS_ORDER = {"verified": 0, "strong_candidate": 1, "candidate": 2, "rejected": 3}

_ACCEPT_KEYS = ("settled", "accepted", "verified", "correct", "success")
_TRUTHY = {"true", "1", "yes", "accepted", "settled", "verified", "correct", "ok"}


def _truthy(value: object) -> bool:
    return value is True or str(value).strip().lower() in _TRUTHY


def extract_service_acceptance(text: str) -> dict[str, str] | None:
    """Find a service acceptance object in a raw transcript.

    Accepts either ``{"settled": true, "flag": "..."}`` or an accepted response
    whose ``flag``/``secret`` field contains a flag-shaped value.  Returns the
    candidate and the exact JSON object as text; it does not verify anything by
    itself.
    """
    raw = (text or "").strip()
    if not raw:
        return None
    objects: list[dict] = []
    try:
        loaded = json.loads(raw)
        if isinstance(loaded, dict):
            objects.append(loaded)
        elif isinstance(loaded, list):
            objects.extend(item for item in loaded if isinstance(item, dict))
    except (TypeError, ValueError):
        pass
    if not objects:
        decoder = json.JSONDecoder()
        index = 0
        while index < len(raw):
            start = raw.find("{", index)
            if start < 0:
                break
            try:
                value, end = decoder.raw_decode(raw[start:])
            except ValueError:
                index = start + 1
                continue
            if isinstance(value, dict):
                objects.append(value)
            index = start + max(1, end)
    stack: list[dict] = []
    for item in objects:
        stack.append(item)
        for value in item.values():
            if isinstance(value, dict):
                stack.append(value)
            elif isinstance(value, list):
                stack.extend(entry for entry in value if isinstance(entry, dict))
    while stack:
        item = stack.pop()
        accepted = any(_truthy(item.get(key)) for key in _ACCEPT_KEYS)
        if not accepted:
            for value in item.values():
                if isinstance(value, dict):
                    stack.append(value)
                elif isinstance(value, list):
                    stack.extend(entry for entry in value if isinstance(entry, dict))
            continue
        candidate = str(
            item.get("flag") or item.get("secret") or item.get("value") or ""
        ).strip()
        if not candidate:
            for value in item.values():
                if isinstance(value, str) and GENERIC_RE.fullmatch(value.strip()):
                    candidate = value.strip()
                    break
        if candidate:
            return {"candidate": candidate, "response": json.dumps(item, ensure_ascii=False)}
    return None

PLACEHOLDER_CHALLENGE_NAMES = {
    "ctfd live verification",
    "ctfd final verification",
    "ctfd fresh verification",
    "ctfd verification",
    "live verification",
    "final verification",
    "dummy challenge",
    "test challenge",
}

# Flag-shaped samples embedded in source/docstrings such as
# ``FLAG{...redacted...}`` or ``flag{your_flag_here}`` are placeholders, not
# evidence of the challenge answer. Treat them as low-confidence candidates so
# the solver keeps working instead of stopping early.
_PLACEHOLDER_FLAG_RE = re.compile(
    r"(?:\.\.\.|…|redacted|placeholder|your[_ -]?(?:flag|token)|"
    r"insert[_ -]?(?:flag|token|here)|replace[_ -]?me|example[_ -]?flag|"
    r"sample[_ -]?flag|dummy[_ -]?flag|todo)",
    re.IGNORECASE,
)


def is_placeholder_flag(value: str) -> bool:
    text = str(value or "").strip()
    if _PLACEHOLDER_FLAG_RE.search(text):
        return True
    if "{" in text and "}" in text:
        inner = text.split("{", 1)[1].rsplit("}", 1)[0].strip().lower()
        if re.fullmatch(
            r"[\W_]*(?:password|passwd|flag|token|secret|answer|example|sample|dummy|placeholder|redacted)[\W_]*",
            inner,
        ):
            return True
    return False


def _format_result(challenge: dict, value: str) -> dict:
    regex = challenge.get("flag_regex", "")
    if regex:
        try:
            pattern = compile_flag_regex(regex)
        except ValueError as exc:
            return {"known": True, "valid": False, "error": str(exc), "source": "challenge"}
        return {"known": True, "valid": bool(pattern.fullmatch(value)), "source": "challenge", "pattern": regex}
    match = GENERIC_RE.fullmatch(value)
    if match:
        prefix = match.group(1).lower()
        valid = _prefix_ok(match.group(1), match.group(2))
        return {
            "known": True,
            "valid": valid,
            "source": "builtin",
            "pattern": GENERIC_RE.pattern,
            "known_prefix": prefix in KNOWN_PREFIXES,
        }
    return {"known": False, "valid": None, "source": "none", "pattern": ""}


def _attachment_evidence(
    db: Database, challenge: dict, value: str, *, max_files: int = 20
) -> list[dict]:
    refs: list[dict] = []
    workspace = Path(challenge["workspace"])
    needle = value.encode()
    for attachment in db.list_attachments(challenge["id"])[:max_files]:
        path = Path(attachment["stored_path"])
        if not path.is_absolute():
            path = workspace / path
        try:
            data = path.read_bytes()
        except OSError:
            continue
        offset = data.find(needle)
        if offset >= 0:
            refs.append({
                "type": "attachment",
                "source": attachment["name"],
                "offset": offset,
                "sha256": attachment["sha256"],
            })
    return refs


def verify(
    db: Database,
    settings: Settings,
    challenge: dict,
    candidate: str,
    *,
    source: str = "",
    method: str = "",
    platform_status: str = "",
    platform: str = "",
    evidence: list[dict] | None = None,
) -> dict:
    value = (candidate or "").strip()
    if not value or len(value) > 1024:
        return {
            "candidate": value,
            "status": "rejected",
            "confidence": 0.0,
            "reason": "empty or oversized candidate",
            "format": {"known": False, "valid": None},
            "evidence": [],
        }
    fmt = _format_result(challenge, value)
    refs: list[dict] = []
    stored = db.get_candidate(challenge["id"], value)
    if stored:
        refs.extend(stored.get("evidence_json") or [])
        if stored.get("source"):
            refs.append({"type": "candidate", "source": stored["source"], "method": stored.get("method", "")})
    for finding in db.list_findings(challenge["id"], limit=500):
        if finding["kind"] in ("flag_candidate", "flag", "candidate") and finding["value"] == value:
            refs.append({"type": "finding", "source": finding["source"], "kind": finding["kind"]})
    refs.extend(_attachment_evidence(db, challenge, value))
    refs.extend(evidence or [])
    description = challenge.get("description", "")
    hints = challenge.get("hints_json", "")
    in_text = value in description or value in hints
    if in_text:
        refs.append({"type": "challenge_text", "source": "description/hints"})

    # Deduplicate evidence by type+source+offset.
    unique_refs = []
    seen = set()
    for ref in refs:
        key = (ref.get("type"), ref.get("source"), ref.get("offset"))
        if key not in seen:
            seen.add(key)
            unique_refs.append(ref)

    provenance: dict = {}
    try:
        from .provenance import evaluate_attachments

        provenance = evaluate_attachments(db, challenge, value)
    except Exception:
        provenance = {}

    platform_value = (platform_status or "").strip().lower()
    decoy_values: set[str] = set()
    for finding in db.list_findings(challenge["id"], limit=2000):
        if str(finding.get("kind", "")).startswith("decoy"):
            decoy_values.add(str(finding.get("value", "")))
            try:
                metadata = finding.get("metadata_json") or {}
                for flag in metadata.get("flags", []) if isinstance(metadata, dict) else []:
                    decoy_values.add(str(flag))
            except Exception:  # noqa: BLE001
                pass
    is_decoy = value in decoy_values
    service_accepted = (
        platform == "challenge_service"
        and platform_value in ("settled", "accepted", "verified", "correct", "ok")
    )
    if platform_value in ("correct", "already_solved", "already solved") or service_accepted:
        status, confidence = "verified", 0.99
        reason = (
            "Official platform accepted the flag."
            if platform != "challenge_service"
            else "The challenge service itself accepted the standing order (settled)."
        )
    elif platform_value in ("incorrect", "wrong"):
        status, confidence = "rejected", 0.01
        reason = "Official platform rejected the flag."
    elif is_decoy:
        status, confidence = "rejected", 0.02
        reason = "Candidate appears only in an embedded decoy/prompt-injection claim, not in artifact bytes."
    elif provenance.get("level") == "decoy":
        status, confidence = "rejected", 0.05
        reason = "Decoy flag: " + "; ".join(provenance.get("reasons", [])[:3])
        unique_refs.append(
            {
                "type": "provenance",
                "source": str(provenance.get("attachment") or "binary"),
                "level": provenance.get("level"),
                "score": provenance.get("score"),
                "reasons": provenance.get("reasons", [])[:5],
            }
        )
    elif is_placeholder_flag(value):
        status, confidence = "candidate", 0.12
        reason = (
            "Flag-shaped redacted/placeholder sample; not treated as evidence "
            "of the real flag."
        )
    elif fmt.get("known") and fmt.get("valid") is False:
        status, confidence = "rejected", 0.05
        reason = "Candidate does not match the declared flag format."
    else:
        strong = bool(fmt.get("valid", True)) and any(
            ref.get("type") in ("attachment", "finding", "candidate", "artifact")
            and not any(label in str(ref.get("source", "")).lower()
                        for label in ("description", "hint", "challenge_text"))
            for ref in unique_refs
        )
        if strong:
            status, confidence = "strong_candidate", 0.82
            reason = "Matches the flag format and was recovered from challenge bytes or a recorded artifact."
        elif fmt.get("known") and fmt.get("valid"):
            status, confidence = "candidate", 0.42
            reason = "Matches the flag format but lacks artifact-level corroboration."
        else:
            status, confidence = "candidate", 0.25
            reason = "Plausible candidate; no declared format or artifact evidence."
        if in_text and not strong:
            confidence = min(confidence, 0.35)
        if provenance.get("level") == "strong_binary_candidate" and status == "candidate":
            status, confidence = "strong_candidate", max(confidence, 0.85)
            reason = "Matches the format and is reachable from a normal binary success path."

    if unique_refs:
        confidence = min(0.97, confidence + min(0.08, 0.02 * len(unique_refs)))
    review = review_candidate(
        db,
        challenge,
        value,
        status=status,
        format_result=fmt,
        refs=unique_refs,
        platform_status=platform_value,
    )
    unique_refs.append({
        "type": "independent_review",
        "source": "verification_review",
        "verdict": review["verdict"],
        "requires_followup": review["requires_followup"],
        "checks": review["checks"],
    })
    model_review = {}
    try:
        model_review = model_review_candidate(
            settings,
            challenge,
            value,
            status=status,
            deterministic_review=review,
            refs=unique_refs,
        )
    except Exception as exc:  # noqa: BLE001 - optional reviewer must not break verify
        model_review = {
            "enabled": bool(getattr(settings, "model_review_enabled", False)),
            "configured": False,
            "ok": False,
            "error": f"{type(exc).__name__}: {exc}"[:400],
        }
    if (
        model_review.get("enabled")
        and model_review.get("configured")
        and model_review.get("ok")
    ):
        unique_refs.append({
            "type": "model_review",
            "source": str(model_review.get("profile") or "model_review"),
            "agrees": model_review.get("agrees"),
            "verdict": model_review.get("verdict", ""),
            "reason": str(model_review.get("reason") or "")[:400],
        })
    result = {
        "candidate": value,
        "status": status,
        "confidence": round(confidence, 3),
        "reason": reason,
        "format": fmt,
        "evidence": unique_refs[:30],
        "independent_review": review,
        "model_review": model_review,
        "source": source or (stored or {}).get("source", ""),
        "method": method or (stored or {}).get("method", ""),
        "platform": platform,
        "platform_status": platform_value,
        "decoy": is_decoy,
        "placeholder": is_placeholder_flag(value),
        "provenance": provenance,
    }
    if stored is None and fmt.get("valid") is not False:
        try:
            db.add_candidate(
                challenge["id"],
                value=value,
                source=result["source"],
                method=result["method"],
                confidence=result["confidence"],
                evidence=unique_refs[:30],
            )
        except Exception:
            pass
    verification_id = db.add_verification(
        challenge["id"],
        candidate=value,
        status=status,
        reason=reason,
        confidence=result["confidence"],
        source=result["source"],
        method=result["method"],
        platform=platform,
        platform_status=platform_value,
        evidence=unique_refs[:30],
    )
    result["verification_id"] = verification_id
    return result


def _review_artifact_refs(
    db: Database, challenge: dict, value: str, refs: list[dict]
) -> dict:
    needle = value.encode()
    workspace = Path(challenge["workspace"])
    attachments = {}
    for item in db.list_attachments(challenge["id"])[:40]:
        path = Path(item["stored_path"])
        if not path.is_absolute():
            path = workspace / path
        attachments[str(item["name"])] = (path, str(item.get("sha256") or ""))
    checked = 0
    valid = 0
    failures: list[str] = []
    for ref in refs:
        if ref.get("type") not in {"attachment", "artifact"}:
            continue
        checked += 1
        name = str(ref.get("source") or "")
        entry = attachments.get(name)
        if not entry:
            failures.append(f"unknown_attachment:{name[:80]}")
            continue
        path, expected_sha = entry
        try:
            data = path.read_bytes()
        except OSError:
            failures.append(f"unreadable:{name[:80]}")
            continue
        import hashlib

        if expected_sha and hashlib.sha256(data).hexdigest() != expected_sha:
            failures.append(f"sha_mismatch:{name[:80]}")
            continue
        offset = int(ref.get("offset") if ref.get("offset") is not None else -1)
        if offset < 0 or data[offset:offset + len(needle)] != needle:
            failures.append(f"offset_mismatch:{name[:80]}")
            continue
        valid += 1
    return {"checked": checked, "valid": valid, "failures": failures[:10]}


def review_candidate(
    db: Database,
    challenge: dict,
    value: str,
    *,
    status: str,
    format_result: dict,
    refs: list[dict],
    platform_status: str = "",
) -> dict:
    """Independent deterministic evidence review of a candidate.

    This is a second-pass check over the same evidence graph rather than a
    model vote: it re-hashes attachment refs, verifies byte offsets, confirms
    whether a non-text source exists, and flags description/hint-only leaks.
    """
    artifact_review = _review_artifact_refs(db, challenge, value, refs)
    ref_types = sorted({str(ref.get("type") or "") for ref in refs})
    description_refs = [
        ref for ref in refs
        if ref.get("type") == "challenge_text"
        or any(label in str(ref.get("source") or "").lower()
               for label in ("description", "hint", "challenge_text"))
    ]
    trusted_db_refs = [
        ref for ref in refs
        if ref.get("type") in {"candidate", "finding", "artifact", "provenance"}
        and str(ref.get("source") or "").strip()
        and not any(label in str(ref.get("source") or "").lower()
                    for label in ("description", "hint", "challenge_text"))
    ]
    platform_value = (platform_status or "").strip().lower()
    platform_accepted = status == "verified" and platform_value in {
        "correct", "already_solved", "already solved", "settled",
        "accepted", "verified", "ok",
    }
    if status == "verified":
        verdict = "verified"
    elif status == "rejected":
        verdict = "rejected"
    elif artifact_review["valid"] > 0:
        verdict = "confirmed_artifact"
    elif trusted_db_refs:
        verdict = "confirmed_derived"
    elif description_refs or not refs:
        verdict = "needs_more_evidence"
    else:
        verdict = "needs_more_evidence"
    requires_followup = (
        status in {"candidate", "strong_candidate"}
        and verdict == "needs_more_evidence"
    )
    return {
        "verdict": verdict,
        "requires_followup": requires_followup,
        "checks": {
            "format_valid": bool(format_result.get("valid", True)),
            "ref_types": ref_types,
            "artifact_refs_checked": artifact_review["checked"],
            "artifact_refs_valid": artifact_review["valid"],
            "artifact_failures": artifact_review["failures"],
            "trusted_db_refs": len(trusted_db_refs),
            "description_or_hint_refs": len(description_refs),
            "description_leak": bool(description_refs) and not (
                artifact_review["valid"] > 0 or trusted_db_refs
            ),
            "platform_accepted": platform_accepted,
        },
        "reviewer": "deterministic-evidence-v1",
    }


def model_review_candidate(
    settings: Settings,
    challenge: dict,
    candidate: str,
    *,
    status: str,
    deterministic_review: dict,
    refs: list[dict],
) -> dict:
    """Optional model-assisted second opinion; never a vote or auto-accept.

    Disabled by default. When enabled, calls a configured provider profile
    through the existing benchmark transport and reports agree/disagree plus
    reasoning. Disagreement is advisory and can trigger more experiments, but
    platform/artifact evidence remains authoritative.
    """
    if not bool(getattr(settings, "model_review_enabled", False)):
        return {
            "enabled": False,
            "configured": False,
            "ok": False,
            "skipped": True,
            "reason": "model_review_enabled is false",
        }
    try:
        from .model_benchmark import call_with_fallback, load_env_profiles
        from .model_router import load_profiles
    except Exception as exc:  # noqa: BLE001
        return {"enabled": True, "configured": False, "ok": False, "error": str(exc)[:300]}
    profiles_path = getattr(settings, "model_profiles_file", "")
    profiles = load_profiles(profiles_path) if profiles_path else {}
    env_profiles, _env_discovery = load_env_profiles()
    # Explicit file profiles win over environment-discovered profiles.
    profiles = {**env_profiles, **profiles}
    eligible = {
        name: profile for name, profile in profiles.items()
        if profile.get("enabled", True) and str(profile.get("base_url") or "").strip()
    }
    if not eligible:
        return {
            "enabled": True,
            "configured": False,
            "ok": False,
            "reason": "no enabled model profile with base_url",
        }
    requested = str(getattr(settings, "model_review_profile", "") or "").strip()
    primary = requested if requested in eligible else sorted(eligible)[0]
    compact_refs = [
        {
            "type": str(ref.get("type") or ""),
            "source": str(ref.get("source") or "")[:160],
            "offset": ref.get("offset"),
            "verdict": ref.get("verdict"),
        }
        for ref in (refs or [])[-12:]
    ]
    payload = {
        "challenge_name": str(challenge.get("name") or "")[:200],
        "challenge_category": str(challenge.get("category") or "")[:60],
        "candidate": candidate[:300],
        "status": status,
        "format_valid": bool((deterministic_review.get("checks") or {}).get("format_valid", True)),
        "deterministic_review": deterministic_review,
        "evidence_refs": compact_refs,
    }
    messages = [
        {
            "role": "system",
            "content": (
                "You are an independent CTF flag verification reviewer. Judge only "
                "whether the supplied evidence supports the candidate. Reply with "
                "compact JSON only: {\"agrees\": true|false, \"verdict\": "
                "\"confirmed|needs_more_evidence|rejected\", \"reason\": \"...\"}."
            ),
        },
        {"role": "user", "content": json.dumps(payload, ensure_ascii=False)[:8000]},
    ]
    timeout = int(getattr(settings, "model_review_timeout_seconds", 20) or 20)
    result = call_with_fallback(
        eligible,
        primary,
        messages,
        max_tokens=200,
        temperature=0.0,
        timeout=timeout,
    )
    if not result.get("ok"):
        return {
            "enabled": True,
            "configured": True,
            "ok": False,
            "profile": primary,
            "error": str(result.get("error") or "model review failed")[:500],
            "attempts": result.get("attempts", []),
        }
    content = str(result.get("content") or "").strip()
    verdict = ""
    reason = ""
    agrees: bool | None = None
    parsed: dict = {}
    cleaned = content
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:].strip()
    try:
        loaded = json.loads(cleaned)
        if isinstance(loaded, dict):
            parsed = loaded
            if "agrees" in loaded:
                agrees = bool(loaded["agrees"]) if isinstance(loaded["agrees"], bool) else str(loaded["agrees"]).lower() in {"true", "yes", "agree", "1"}
            verdict = str(loaded.get("verdict") or loaded.get("status") or "")
            reason = str(loaded.get("reason") or loaded.get("explanation") or "")
    except (ValueError, TypeError):
        pass
    if agrees is None:
        lowered = content.lower()
        if any(word in lowered for word in ("disagree", "not supported", "reject", "needs more", "insufficient", "false")):
            agrees = False
        elif any(word in lowered for word in ("agree", "confirmed", "supported", "true")):
            agrees = True
    if not reason:
        reason = content[:400]
    return {
        "enabled": True,
        "configured": True,
        "ok": True,
        "profile": result.get("used_profile") or primary,
        "model": result.get("model") or "",
        "fallback_used": bool(result.get("fallback_used")),
        "agrees": agrees,
        "verdict": verdict or ("confirmed" if agrees else ""),
        "reason": reason[:800],
        "parsed": parsed,
        "raw_preview": content[:500],
        "tokens_in": int(result.get("tokens_in") or 0),
        "tokens_out": int(result.get("tokens_out") or 0),
    }


def is_placeholder_challenge_name(name: str) -> bool:
    normalized = re.sub(r"[^a-z0-9]+", " ", (name or "").lower()).strip()
    return normalized in PLACEHOLDER_CHALLENGE_NAMES or (
        "verification" in normalized and ("ctfd" in normalized or "dummy" in normalized)
    )


def probe_ctfd(settings: Settings) -> dict:
    """Read-only CTFd probe: reachable, challenge names, placeholder guard."""
    if not settings.ctfd_url:
        return {"configured": False, "reachable": False, "safe_to_submit": False, "error": "CTFd URL missing."}
    url = settings.ctfd_url.rstrip("/") + "/api/v1/challenges"
    headers = {
        "Accept": "application/json",
        "User-Agent": "ctf-hunter-mcp/0.3",
    }
    if settings.ctfd_token:
        headers["Authorization"] = f"Token {settings.ctfd_token}"
    request = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            raw = response.read(2 * 1024 * 1024)
    except urllib.error.HTTPError as exc:
        body = exc.read(1000).decode("utf-8", errors="replace")
        return {
            "configured": True, "reachable": True, "http_status": exc.code,
            "safe_to_submit": False, "error": body,
            "placeholder_challenges": [], "challenge_count": 0, "real_challenge_count": 0,
        }
    except (urllib.error.URLError, OSError) as exc:
        return {
            "configured": True, "reachable": False, "safe_to_submit": False,
            "error": str(exc), "placeholder_challenges": [],
            "challenge_count": 0, "real_challenge_count": 0,
        }
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return {
            "configured": True, "reachable": True, "safe_to_submit": False,
            "error": "non-JSON response", "placeholder_challenges": [],
            "challenge_count": 0, "real_challenge_count": 0,
        }
    data = payload.get("data") if isinstance(payload, dict) else None
    names = []
    if isinstance(data, list):
        for item in data:
            if isinstance(item, dict) and item.get("name"):
                names.append(str(item["name"]))
    placeholders = [name for name in names if is_placeholder_challenge_name(name)]
    real = [name for name in names if name not in placeholders]
    host = ""
    try:
        host = urllib.parse.urlparse(settings.ctfd_url).hostname or ""
    except ValueError:
        pass
    local = host in {"127.0.0.1", "localhost", "::1"}
    return {
        "configured": True,
        "reachable": True,
        "url_host": host,
        "local": local,
        "challenge_count": len(names),
        "challenge_names": names[:50],
        "placeholder_challenges": placeholders,
        "real_challenge_count": len(real),
        "safe_to_submit": bool(real),
        "warning": (
            "Only placeholder/local verification challenges were found; do not treat a submission as event verification."
            if placeholders and not real else ""
        ),
    }


def guard_ctfd(settings: Settings, challenge_name: str = "") -> dict:
    if is_placeholder_challenge_name(challenge_name):
        return {
            "ok": False,
            "platform_status": "placeholder_platform",
            "error": "Refusing to submit to a placeholder/local verification challenge.",
        }
    probe = probe_ctfd(settings)
    if probe.get("reachable") and probe.get("challenge_count", 0) > 0 and probe.get("real_challenge_count", 0) == 0:
        return {
            "ok": False,
            "platform_status": "placeholder_platform",
            "error": "Configured CTFd contains only placeholder verification challenges.",
            "probe": probe,
        }
    return {"ok": True, "probe": probe}


def submit_ctfd(
    settings: Settings,
    platform_id: str,
    flag: str,
    *,
    challenge_name: str = "",
    allow_placeholder: bool = False,
) -> dict:
    if not settings.ctfd_url or not settings.ctfd_token:
        return {"ok": False, "platform_status": "not_configured", "error": "CTFd URL or token missing."}
    if not allow_placeholder:
        guard = guard_ctfd(settings, challenge_name)
        if not guard.get("ok"):
            return {
                "ok": False,
                "platform_status": guard.get("platform_status", "placeholder_platform"),
                "error": guard.get("error", "placeholder platform"),
                "probe": guard.get("probe", {}),
            }
    try:
        challenge_id = int(str(platform_id).strip())
    except ValueError:
        return {"ok": False, "platform_status": "invalid_platform_id", "error": "platform_id must be numeric."}
    url = settings.ctfd_url.rstrip("/") + "/api/v1/challenges/attempt"
    payload = json.dumps({"challenge_id": challenge_id, "submission": flag}).encode()
    request = urllib.request.Request(
        url,
        data=payload,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Authorization": f"Token {settings.ctfd_token}",
            "User-Agent": "ctf-hunter-mcp/0.3",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            raw = response.read(1024 * 1024)
    except urllib.error.HTTPError as exc:
        body = exc.read(2000).decode("utf-8", errors="replace")
        return {"ok": False, "platform_status": f"http_{exc.code}", "error": body}
    except (urllib.error.URLError, OSError) as exc:
        return {"ok": False, "platform_status": "unreachable", "error": str(exc)}
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return {"ok": False, "platform_status": "bad_response", "error": raw[:1000].decode("utf-8", "replace")}
    status = str((data.get("data") or {}).get("status", "unknown")).lower()
    return {"ok": True, "platform_status": status, "response": data}

def candidate_list(db: Database, challenge_id: str) -> list[dict]:
    items = db.list_candidates(challenge_id)
    for index, item in enumerate(
        sorted(items, key=lambda entry: (STATUS_ORDER.get(entry["status"], 2), -entry["confidence"])),
        start=1,
    ):
        item["rank"] = index
    return sorted(items, key=lambda entry: entry["rank"])


def rank_candidate(item: dict) -> tuple:
    return (STATUS_ORDER.get(item.get("status", "candidate"), 2), -float(item.get("confidence", 0)))
