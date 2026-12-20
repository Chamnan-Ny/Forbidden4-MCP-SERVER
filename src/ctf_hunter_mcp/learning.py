"""Convert solved challenges into durable, flag-free knowledge records."""

from __future__ import annotations

import json
import logging
import re
import time
from pathlib import Path
from typing import Any

from .classifier import classify
from .db import Database
from .ingestion import sanitize_text
from .playbooks import PlaybookStore, make_technique_id, merge_playbook_data
from .techniques import REGISTRY

LOG = logging.getLogger(__name__)


def _clean(value: str, limit: int = 900) -> str:
    return sanitize_text(str(value or ""))[:limit].strip()


def _contains_redacted_flag(value: str) -> bool:
    return "<REDACTED_FLAG>" in (value or "")


def _safe_step(
    phase: str,
    title: str,
    action: str,
    *,
    expected: str = "",
    command: str = "",
    code: str = "",
) -> dict[str, Any]:
    return {
        "phase": phase,
        "title": _clean(title, 180),
        "action": _clean(action, 1200),
        "command": command,
        "code": code,
        "language": "text" if not (command or code) else ("bash" if command else "python"),
        "expected": _clean(expected, 500),
        "fallback": "",
        "precondition": "",
    }


def _challenge_context(db: Database, challenge: dict) -> dict[str, Any]:
    attachments = db.list_attachments(challenge["id"])
    try:
        hints = json.loads(challenge.get("hints_json") or "[]")
    except (TypeError, json.JSONDecodeError):
        hints = []
    classification = classify(
        description=challenge.get("description", ""),
        hints=hints if isinstance(hints, list) else [],
        attachments=attachments,
        requested=challenge.get("category", "auto"),
    )
    return {
        "attachments": attachments,
        "hints": hints if isinstance(hints, list) else [],
        "classification": classification,
    }


def _technique_playbook(
    challenge: dict,
    classification: dict,
    step: dict[str, Any],
    *,
    source_url: str,
) -> dict[str, Any] | None:
    technique_id = str(step.get("technique_id") or "").strip()
    if not technique_id:
        return None
    registered = REGISTRY.get(technique_id)
    title = registered.title if registered else str(step.get("title") or technique_id)
    description = (
        registered.description
        if registered and registered.description
        else f"Technique used while solving a {classification.get('primary', 'misc')} challenge."
    )
    summary = _clean(step.get("summary") or "", 800)
    if _contains_redacted_flag(summary):
        summary = "The technique produced a candidate that was verified separately."
    signals = ", ".join(str(item) for item in classification.get("signals", [])[:6])
    technique_key = re.sub(r"[^a-z0-9]+", "-", technique_id.lower()).strip("-")[:60]
    playbook_id = f"learned-{technique_key}"
    technique_uid = make_technique_id(f"technique:{technique_id}")
    return {
        "id": playbook_id,
        "technique_id": technique_uid,
        "name": title,
        "category": classification.get("primary", "misc"),
        "schema_category": classification.get("primary", "miscellaneous"),
        "subcategory": technique_key.replace("-", "_")[:80],
        "platform": "CTF challenge solve",
        "difficulty": classification.get("complexity", ""),
        "os": "",
        "services": [],
        "technologies": [],
        "description": _clean(description, 900),
        "concept": _clean(description, 900),
        "objective": f"Apply {title} when a challenge shows the same signals.",
        "prerequisites": [f"Signals: {signals}"] if signals else [],
        "indicators": [item for item in classification.get("signals", [])[:8]],
        "tools": [],
        "flag_method": {
            "method": "Candidate was verified through the challenge platform.",
            "location": "challenge result",
            "format": "challenge-specific",
        },
        "lessons_learned": [
            f"Worked on challenge {challenge['id']} ({challenge.get('name', '')})."
        ],
        "required_evidence": [
            {
                "kind": "transcript",
                "description": "Evidence from the solved challenge showing the technique in use",
                "required": True,
            }
        ],
        "estimated_time": {
            "min_minutes": 10,
            "max_minutes": 60,
            "notes": "Single-solve estimate; tune after more reproductions.",
        },
        "phases": [
            _safe_step(
                "analysis",
                "Recognize the technique",
                f"Match the challenge artifacts to: {signals or title}.",
                expected="The technique is applicable.",
            ),
            _safe_step(
                "exploitation",
                title,
                description,
                expected=summary or "A candidate or useful finding is produced.",
            ),
            _safe_step(
                "validation",
                "Confirm the result",
                "Check the candidate with the challenge flag format and submit it through the official platform.",
                expected="The platform accepts the candidate.",
            ),
        ],
        "source": {
            "repository": "ctf-hunter/solved-challenges",
            "url": source_url,
            "author": "ctf-hunter",
            "license": "project MIT",
            "path": f"challenges/{challenge['id']}",
            "commit": "",
            "retrieved_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "challenge_id": challenge["id"],
        },
        "source_urls": [source_url] if source_url else [],
        "source_repository": "ctf-hunter/solved-challenges",
        "author": "ctf-hunter",
        "license": "project MIT",
        "challenge_id": challenge["id"],
        "verification": {
            "status": "tested",
            "tested": True,
            "notes": (
                f"Technique contributed to a platform-verified solve for "
                f"challenge {challenge['id']}. General applicability was not "
                "independently reproduced."
            ),
            "evidence": summary,
            "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        },
        "validation_status": "partially_verified",
        "validation_notes": (
            "Validated in one challenge environment; not a general reproduction. "
            "No flag value is stored."
        ),
        "playbook_type": "technique",
        "when": {
            "signals": [item for item in classification.get("signals", [])[:10]],
            "services": [],
            "os": "",
        },
    }


def _challenge_fallback(
    challenge: dict,
    classification: dict,
    findings: list[dict[str, Any]],
    *,
    source_url: str,
) -> dict[str, Any]:
    useful = []
    for finding in findings:
        kind = str(finding.get("kind") or "")
        if any(token in kind.lower() for token in ("flag", "candidate")):
            continue
        value = _clean(finding.get("value") or "", 300)
        if value and not _contains_redacted_flag(value) and value not in useful:
            useful.append(value)
    description = _clean(challenge.get("description") or "", 900)
    signals = ", ".join(str(item) for item in classification.get("signals", [])[:6])
    challenge_key = re.sub(r"[^a-z0-9]+", "-", challenge["id"].lower())[:60]
    return {
        "id": f"learned-challenge-{challenge_key}",
        "technique_id": make_technique_id(f"challenge:{challenge['id']}"),
        "name": f"Solved challenge: {challenge.get('name', challenge['id'])}",
        "category": classification.get("primary", "misc"),
        "schema_category": classification.get("primary", "miscellaneous"),
        "subcategory": "challenge_solve",
        "platform": "CTF challenge solve",
        "difficulty": classification.get("complexity", ""),
        "os": "",
        "services": [],
        "technologies": [],
        "description": description or "Challenge solved through the ctf-hunter workflow.",
        "concept": description,
        "objective": "Reproduce the solve path on a challenge with the same signals.",
        "prerequisites": [f"Signals: {signals}"] if signals else [],
        "indicators": [item for item in classification.get("signals", [])[:8]],
        "tools": [],
        "flag_method": {
            "method": "Candidate was verified through the challenge platform.",
            "location": "challenge result",
            "format": "challenge-specific",
        },
        "lessons_learned": useful[:8],
        "phases": [
            _safe_step(
                "analysis",
                "Classify the challenge",
                description or f"Review the challenge and its artifacts. Signals: {signals}.",
                expected=f"Primary category: {classification.get('primary', 'misc')}.",
            ),
            _safe_step(
                "exploitation",
                "Apply the successful solve path",
                "Use the recorded findings and the matching technique playbooks.",
                expected="A verified candidate is produced.",
            ),
            _safe_step(
                "validation",
                "Confirm the result",
                "Submit the candidate through the official platform.",
                expected="The platform accepts the candidate.",
            ),
        ],
        "source": {
            "repository": "ctf-hunter/solved-challenges",
            "url": source_url,
            "author": "ctf-hunter",
            "license": "project MIT",
            "path": f"challenges/{challenge['id']}",
            "challenge_id": challenge["id"],
        },
        "source_urls": [source_url] if source_url else [],
        "source_repository": "ctf-hunter/solved-challenges",
        "author": "ctf-hunter",
        "license": "project MIT",
        "challenge_id": challenge["id"],
        "verification": {
            "status": "tested",
            "tested": True,
            "notes": f"Challenge {challenge['id']} was solved and platform-verified.",
            "evidence": "See the challenge run and write-up.",
            "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        },
        "validation_status": "partially_verified",
        "validation_notes": (
            "One challenge was solved; the reusable technique has not been "
            "independently reproduced."
        ),
        "playbook_type": "challenge",
        "when": {
            "signals": [item for item in classification.get("signals", [])[:10]],
            "services": [],
            "os": "",
        },
    }


def _slug(value: str, limit: int = 60) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(value or "").lower()).strip("-")[:limit] or "technique"


def _name_tokens(value: str) -> set[str]:
    tokens = set(re.findall(r"[a-z0-9]{2,}", str(value or "").lower()))
    return tokens - {
        "the", "and", "for", "with", "from", "into", "using", "used", "via",
        "technique", "techniques", "challenge", "solved", "writeup",
    }


def _similar_name(name: str, catalogue: list[str], threshold: float = 0.62) -> str:
    """Return an existing name that is token-similar, or an empty string."""
    tokens = _name_tokens(name)
    if not tokens:
        return ""
    for existing in catalogue:
        other = _name_tokens(existing)
        if not other:
            continue
        overlap = len(tokens & other)
        union = len(tokens | other)
        if union and overlap / union >= threshold:
            return existing
    return ""


def _technique_spec_playbook(
    challenge: dict,
    classification: dict,
    spec: dict[str, Any],
    *,
    source_url: str,
) -> dict[str, Any] | None:
    """Build one technique-level playbook from a caller-provided spec."""
    name = str(spec.get("name") or spec.get("title") or "").strip()
    if not name:
        return None
    key = _slug(name)
    category = str(spec.get("category") or classification.get("primary", "misc"))
    signals = spec.get("signals") or classification.get("signals", [])
    if isinstance(signals, str):
        signals = [signals]
    signals = [str(item) for item in signals if str(item).strip()][:10]
    description = _clean(
        spec.get("description")
        or spec.get("concept")
        or f"Technique used while solving a {category} challenge.",
        1200,
    )
    steps: list[dict[str, Any]] = []
    raw_steps = spec.get("steps") or []
    if isinstance(raw_steps, str):
        raw_steps = [raw_steps]
    for index, raw_step in enumerate(raw_steps):
        if isinstance(raw_step, str):
            raw_step = {"title": f"Step {index + 1}", "action": raw_step}
        if not isinstance(raw_step, dict):
            continue
        steps.append(
            _safe_step(
                str(raw_step.get("phase") or "exploitation"),
                str(raw_step.get("title") or f"Step {index + 1}"),
                str(raw_step.get("action") or raw_step.get("description") or ""),
                expected=str(raw_step.get("expected") or ""),
                command=str(raw_step.get("command") or ""),
                code=str(raw_step.get("code") or ""),
            )
        )
    if not steps:
        steps = [
            _safe_step(
                "analysis",
                "Recognize the technique",
                f"Match the challenge artifacts to: {', '.join(signals) or name}.",
                expected="The technique is applicable.",
            ),
            _safe_step(
                "exploitation",
                name,
                description,
                expected="The primitive or result described by the technique is produced.",
            ),
            _safe_step(
                "validation",
                "Confirm the result",
                "Check the candidate with the challenge format and the official platform.",
                expected="The candidate is accepted or corroborated by artifact evidence.",
            ),
        ]
    lessons = spec.get("lessons_learned") or [
        f"Worked on challenge {challenge['id']} ({challenge.get('name', '')})."
    ]
    if isinstance(lessons, str):
        lessons = [lessons]
    return {
        "id": f"learned-technique-{key}",
        "technique_id": make_technique_id(f"technique:{key}"),
        "name": name,
        "category": category,
        "schema_category": category,
        "subcategory": _slug(spec.get("subcategory") or key, 80),
        "platform": "CTF challenge solve",
        "difficulty": str(spec.get("difficulty") or classification.get("complexity", "")),
        "os": "",
        "services": [],
        "technologies": [str(item) for item in (spec.get("technologies") or [])][:20],
        "tools": [str(item) for item in (spec.get("tools") or [])][:30],
        "description": description,
        "concept": description,
        "objective": _clean(
            spec.get("objective") or f"Apply {name} when the same signals appear.", 500
        ),
        "prerequisites": [str(item) for item in (spec.get("prerequisites") or [])][:20],
        "indicators": signals,
        "flag_method": {
            "method": "Use the technique to recover or corroborate the challenge flag.",
            "location": "challenge result",
            "format": "challenge-specific",
        },
        "lessons_learned": [_clean(item, 500) for item in lessons][:12],
        "required_evidence": [
            {
                "kind": "transcript",
                "description": "Evidence from the solved challenge showing the technique in use",
                "required": True,
            }
        ],
        "estimated_time": {
            "min_minutes": 10,
            "max_minutes": 60,
            "notes": "Single-solve estimate; tune after more reproductions.",
        },
        "phases": steps,
        "steps": steps,
        "source": {
            "repository": "ctf-hunter/solved-challenges",
            "url": source_url,
            "author": "ctf-hunter",
            "license": "project MIT",
            "path": f"challenges/{challenge['id']}",
            "challenge_id": challenge["id"],
        },
        "source_urls": [source_url] if source_url else [],
        "source_repository": "ctf-hunter/solved-challenges",
        "author": "ctf-hunter",
        "license": "project MIT",
        "challenge_id": challenge["id"],
        "verification": {
            "status": "tested",
            "tested": True,
            "notes": _clean(
                spec.get("verification_notes")
                or f"Technique contributed to the solve of challenge {challenge['id']}; "
                "general applicability was not independently reproduced.",
                800,
            ),
            "evidence": _clean(spec.get("evidence") or "", 800),
            "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        },
        "validation_status": "partially_verified",
        "validation_notes": "Validated in one challenge environment; not a general reproduction. No flag value is stored.",
        "playbook_type": "technique",
        "when": {"signals": signals, "services": [], "os": ""},
        "success_count": 1,
    }


def _auto_technique_specs(findings: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Extract technique names from finding metadata (primitives/technique)."""
    specs: list[dict[str, Any]] = []
    seen: set[str] = set()
    for finding in findings:
        metadata = finding.get("metadata_json") or finding.get("metadata") or {}
        if isinstance(metadata, str):
            try:
                metadata = json.loads(metadata)
            except (TypeError, json.JSONDecodeError):
                metadata = {}
        if not isinstance(metadata, dict):
            continue
        values = metadata.get("primitives") or metadata.get("technique") or metadata.get("techniques")
        if isinstance(values, str):
            values = [values]
        if not isinstance(values, list):
            continue
        for value in values:
            name = str(value).strip()
            key = _slug(name)
            if not name or key in seen:
                continue
            seen.add(key)
            specs.append(
                {
                    "name": name,
                    "description": f"Technique used during the solve: {name}.",
                    "signals": [name],
                    "source_finding": finding.get("kind", ""),
                    "_auto": True,
                }
            )
    return specs


def learn_from_solve(
    store: PlaybookStore,
    db: Database,
    challenge_id: str,
    *,
    run_id: str = "",
    evidence: str = "",
    techniques: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Create or update playbooks from a platform-verified solve.

    The learned records never contain the flag value. They are marked
    ``partially_verified`` because one solve is not a general reproduction.
    """
    challenge = db.get_challenge(challenge_id)
    if not challenge:
        raise ValueError(f"challenge not found: {challenge_id}")
    if not run_id:
        runs = db.list_runs(challenge_id, limit=1)
        run_id = str(runs[0]["id"]) if runs else ""
    context = _challenge_context(db, challenge)
    classification = context["classification"]
    steps = db.list_steps(run_id) if run_id else []
    findings = db.list_findings(challenge_id, limit=500)
    source_url = str(challenge.get("source_url") or "")
    if source_url and not source_url.startswith(("http://", "https://")):
        source_url = ""

    negative_results: list[str] = []
    for step in steps:
        status = str(step.get("status") or "")
        if status not in {"failed", "timeout"}:
            continue
        text = _clean(step.get("error") or step.get("summary") or "", 500)
        if text and not _contains_redacted_flag(text) and text not in negative_results:
            negative_results.append(text)

    used: list[dict[str, Any]] = []
    seen: set[str] = set()
    for step in steps:
        technique_id = str(step.get("technique_id") or "")
        if not technique_id or technique_id in seen:
            continue
        status = str(step.get("status") or "")
        output = step.get("output_json") if isinstance(step.get("output_json"), dict) else {}
        if status != "ok" and not output.get("candidates"):
            continue
        seen.add(technique_id)
        used.append(step)

    created: list[str] = []
    updated: list[str] = []
    technique_ids: list[str] = []
    merge_results: list[dict[str, Any]] = []
    if used:
        for step in used:
            playbook = _technique_playbook(
                challenge, classification, step, source_url=source_url
            )
            if not playbook:
                continue
            if negative_results:
                playbook["negative_results"] = negative_results[:6]
            existing = store.find_playbook_by_technique_id(playbook["technique_id"])
            if existing:
                merged = merge_playbook_data(
                    existing,
                    playbook,
                    source_url=source_url,
                )
                saved = store.save_playbook(merged)
                updated.append(saved["id"])
                merge_results.append({"id": saved["id"], "action": "updated"})
            else:
                saved = store.save_playbook(
                    playbook,
                    path=store.settings.knowledge_dir
                    / "playbooks"
                    / "learned"
                    / f"{playbook['id']}.json",
                )
                created.append(saved["id"])
                merge_results.append({"id": saved["id"], "action": "created"})
            technique_ids.append(saved["technique_id"])
    else:
        playbook = _challenge_fallback(
            challenge, classification, findings, source_url=source_url
        )
        if negative_results:
            playbook["negative_results"] = negative_results[:6]
        existing = store.find_playbook_by_technique_id(playbook["technique_id"])
        if existing:
            saved = store.save_playbook(
                merge_playbook_data(existing, playbook, source_url=source_url)
            )
            updated.append(saved["id"])
            merge_results.append({"id": saved["id"], "action": "updated"})
        else:
            saved = store.save_playbook(
                playbook,
                path=store.settings.knowledge_dir
                / "playbooks"
                / "learned"
                / f"{playbook['id']}.json",
            )
            created.append(saved["id"])
            merge_results.append({"id": saved["id"], "action": "created"})
        technique_ids.append(saved["technique_id"])

    # Technique-level records: explicit specs first, then primitives recorded
    # on findings by a manual or engine solve.
    explicit_specs = [item for item in (techniques or []) if isinstance(item, dict)]
    auto_specs = _auto_technique_specs(findings)
    existing_names = set()
    for playbook_id in [*created, *updated]:
        existing = store.get_playbook(playbook_id) or {}
        name = str(existing.get("name") or "").strip().lower()
        if name:
            existing_names.add(name)
    catalogue: list[str] = []
    try:
        for item in store.list_playbooks(limit=5000):
            name = str(item.get("title") or item.get("name") or "").strip()
            if name:
                catalogue.append(name)
    except Exception:
        catalogue = []
    specs = explicit_specs
    for spec in auto_specs:
        name = str(spec.get("name") or "").strip()
        if _similar_name(name, catalogue):
            continue
        specs.append(spec)
    seen_specs: set[str] = set()
    for spec in specs:
        name = str(spec.get("name") or spec.get("title") or "").strip()
        key = _slug(name)
        if not name or key in seen_specs or name.lower() in existing_names:
            continue
        if spec.get("_auto") and _similar_name(name, catalogue):
            continue
        seen_specs.add(key)
        playbook = _technique_spec_playbook(
            challenge, classification, spec, source_url=source_url
        )
        if not playbook:
            continue
        if negative_results:
            playbook["negative_results"] = negative_results[:6]
        existing = store.find_playbook_by_technique_id(playbook["technique_id"])
        if existing:
            saved = store.save_playbook(
                merge_playbook_data(existing, playbook, source_url=source_url)
            )
            updated.append(saved["id"])
            merge_results.append({"id": saved["id"], "action": "updated"})
        else:
            saved = store.save_playbook(
                playbook,
                path=store.settings.knowledge_dir
                / "playbooks"
                / "learned"
                / f"{playbook['id']}.json",
            )
            created.append(saved["id"])
            merge_results.append({"id": saved["id"], "action": "created"})
        technique_ids.append(saved["technique_id"])
        existing_names.add(name.lower())

    result = {
        "ok": True,
        "challenge_id": challenge_id,
        "run_id": run_id,
        "created": created,
        "updated": updated,
        "technique_ids": technique_ids,
        "records": merge_results,
        "validation_status": "partially_verified",
        "validation_notes": (
            "Learned from one platform-verified solve; not a general reproduction."
        ),
        "evidence": _clean(evidence or "Platform-verified solve.", 800),
        "knowledge_confirmed": all(
            store.get_playbook(playbook_id) is not None
            for playbook_id in [*created, *updated]
        ),
    }
    try:
        report_dir = store.settings.reports_dir
        report_dir.mkdir(parents=True, exist_ok=True)
        path = report_dir / f"learning-{challenge_id}-{int(time.time())}.json"
        path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
        result["report_path"] = str(path)
    except OSError as exc:
        result["report_error"] = str(exc)
    return result
