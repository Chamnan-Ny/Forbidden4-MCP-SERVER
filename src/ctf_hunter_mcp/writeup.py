"""Markdown write-up generation from persisted evidence."""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

from .config import Settings
from .db import Database
from .verification import candidate_list


_SECRET_PATTERNS = [
    (re.compile(
        r'(?i)\b(validationKey|decryptionKey|password|passwd|pwd|secret|token|'
        r'api[_-]?key|connectionstring)\b\s*[=:]\s*["\']?([^\s"\'&,;]{4,})'
    ), r'\1=<REDACTED>'),
    (re.compile(r'\b[0-9a-fA-F]{32}:[0-9a-fA-F]{32}\b'), '<REDACTED_NT_HASH>'),
    (re.compile(
        r'-----BEGIN (?:RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----.*?'
        r'-----END (?:RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----', re.S
    ), '<REDACTED_PRIVATE_KEY>'),
    (re.compile(r'(?i)\b(aad3b435b51404eeaad3b435b51404ee:[0-9a-f]{32})\b'), '<REDACTED_NT_HASH>'),
]


def redact_secrets(text: str) -> str:
    """Remove credential-like values from a report while preserving flags."""
    for pattern, replacement in _SECRET_PATTERNS:
        text = pattern.sub(replacement, text)
    return text


def _escape(value: object) -> str:
    return str(value if value is not None else "").replace("|", "\\|").replace("\n", " ")


def _table(headers: list[str], rows: list[list[object]]) -> str:
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    for row in rows:
        lines.append("| " + " | ".join(_escape(item) for item in row) + " |")
    return "\n".join(lines)


def render_writeup(db: Database, settings: Settings, challenge: dict) -> str:
    attachments = db.list_attachments(challenge["id"])
    classification = db.latest_classification(challenge["id"])
    runs = db.list_runs(challenge["id"], limit=10)
    findings = db.list_findings(challenge["id"], limit=300)
    candidates = candidate_list(db, challenge["id"])
    verifications = db.list_verifications(challenge["id"], limit=50)
    latest_run = runs[0] if runs else None
    steps = db.list_steps(latest_run["id"]) if latest_run else []
    manual_steps = db.list_manual_steps(challenge["id"])
    verified = next((item for item in candidates if item["status"] == "verified"), None)
    strong = next((item for item in candidates if item["status"] == "strong_candidate"), None)
    any_candidate = candidates[0] if candidates else None

    if verified:
        banner = "VERIFIED — accepted by an official platform response."
        flag_value = verified["value"]
    elif strong:
        banner = "STRONG CANDIDATE — recovered from challenge evidence; not platform-verified."
        flag_value = strong["value"]
    elif any_candidate:
        banner = "UNVERIFIED CANDIDATE — no artifact-level corroboration."
        flag_value = any_candidate["value"]
    else:
        banner = "NO VERIFIED FLAG — solve budget exhausted or no candidate found."
        flag_value = ""

    lines = [
        f"# {challenge['name']}",
        "",
        f"> **Flag status:** {banner}",
    ]
    if flag_value:
        lines.append(f"> **Flag candidate:** `{flag_value}`")
    lines.extend([
        "",
        "## Challenge",
        "",
        _table(
            ["Field", "Value"],
            [
                ["ID", challenge["id"]],
                ["Category", challenge["category"]],
                ["Target", challenge.get("target") or "(none)"],
                ["Source", challenge.get("source_url") or "(none)"],
                ["Workspace", challenge["workspace"]],
                ["Created", challenge["created_at"]],
            ],
        ),
        "",
        "### Description",
        "",
        challenge.get("description") or "_(empty)_",
        "",
    ])
    hints = []
    try:
        hints = json.loads(challenge.get("hints_json") or "[]")
    except json.JSONDecodeError:
        pass
    if hints:
        lines.extend(["### Hints", ""] + [f"- {hint}" for hint in hints] + [""])

    lines.extend(["## Attachments", ""])
    if attachments:
        lines.append(_table(
            ["Name", "Size", "Kind", "SHA-256"],
            [[item["name"], item["size"], item["kind"], item["sha256"]] for item in attachments],
        ))
    else:
        lines.append("_No attachments._")
    lines.append("")

    lines.extend(["## Classification", ""])
    if classification:
        lines.append(_table(
            ["Primary", "Secondary", "Confidence", "Complexity", "Signals"],
            [[
                classification["primary_category"],
                ", ".join(classification["secondary"]),
                classification["confidence"],
                classification["complexity"],
                ", ".join(classification["signals"][:10]),
            ]],
        ))
    else:
        lines.append("_Not classified._")
    lines.append("")

    lines.extend(["## Solve Run", ""])
    if latest_run:
        progress = latest_run.get("progress_json") or {}
        lines.append(_table(
            ["Run", "Status", "Techniques", "Started", "Finished", "Stop reason"],
            [[
                latest_run["id"],
                latest_run["status"],
                f"{progress.get('completed', 0)}/{progress.get('total', 0)}",
                latest_run["started_at"],
                latest_run.get("finished_at") or "",
                progress.get("stop_reason", ""),
            ]],
        ))
    else:
        if manual_steps:
            lines.append(f"_Manual analysis: {len(manual_steps)} recorded step(s); no autonomous run._")
        else:
            lines.append("_No solve run yet._")
    lines.append("")

    lines.extend(["## Technique Timeline", ""])
    timeline_rows: list[list[object]] = []
    for index, step in enumerate(steps, start=1):
        timeline_rows.append([
            index,
            "autonomous",
            step.get("title") or step["technique_id"],
            step["status"],
            step["duration_ms"],
            (step.get("summary") or step.get("error") or "")[:300],
        ])
    offset = len(timeline_rows)
    for index, step in enumerate(manual_steps, start=1):
        timeline_rows.append([
            offset + index,
            "manual",
            step.get("title") or step.get("phase", ""),
            step.get("status", ""),
            step.get("duration_ms", 0),
            (step.get("action") or step.get("output") or "")[:300],
        ])
    if timeline_rows:
        lines.append(_table(
            ["#", "Source", "Technique", "Status", "ms", "Summary"],
            timeline_rows,
        ))
    else:
        lines.append("_No steps recorded._")
    lines.append("")

    lines.extend(["## Findings", ""])
    grouped: dict[str, list[dict]] = {}
    for finding in findings:
        if finding["kind"].startswith("clue:"):
            continue
        grouped.setdefault(finding["kind"], []).append(finding)
    if grouped:
        for kind, items in grouped.items():
            lines.append(f"### {kind}")
            lines.append("")
            for item in items[:20]:
                meta = item.get("metadata_json") or {}
                sensitive = isinstance(meta, dict) and bool(meta.get("sensitive"))
                value = "<REDACTED>" if sensitive else redact_secrets(item["value"])[:300]
                source = redact_secrets(item["source"])
                detail = redact_secrets(json.dumps(meta, ensure_ascii=False))[:500] if meta else ""
                lines.append(f"- `{value}` — source: `{source}` — {detail}")
            lines.append("")
    else:
        if candidates:
            lines.append("### flag_candidate")
            lines.append("")
            for item in candidates[:20]:
                lines.append(
                    f"- `{redact_secrets(item['value'])[:300]}` — source: "
                    f"`{redact_secrets(item['source'])}` — method: `{item['method']}`"
                )
            lines.append("")
        else:
            lines.append("_No findings._")
            lines.append("")

    lines.extend(["## Flag Candidates", ""])
    visible = [item for item in candidates if item["status"] != "rejected"]
    rejected = [item for item in candidates if item["status"] == "rejected"]
    if visible:
        lines.append(_table(
            ["Rank", "Candidate", "Status", "Confidence", "Source", "Method"],
            [[
                item.get("rank", ""), item["value"], item["status"],
                item["confidence"], item["source"], item["method"],
            ] for item in visible[:30]],
        ))
    elif rejected:
        lines.append("_No non-rejected candidates._")
    else:
        lines.append("_No candidates._")
    if rejected:
        lines.append(f"\n_{len(rejected)} rejected format/platform candidate(s) kept in the audit trail._")
    lines.append("")

    lines.extend(["## Evidence Chain", ""])
    evidence_rows: list[list[object]] = []
    seen_evidence: set[tuple] = set()
    for item in candidates:
        for ref in item.get("evidence_json") or []:
            if not isinstance(ref, dict):
                continue
            key = (
                ref.get("type"), ref.get("source"), ref.get("offset"),
                ref.get("row"), ref.get("member"), ref.get("note"),
            )
            if key in seen_evidence:
                continue
            seen_evidence.add(key)
            evidence_rows.append([
                item["value"],
                ref.get("type", ""),
                ref.get("source", ""),
                ref.get("offset", ""),
                ref.get("member", ""),
                ref.get("row", ""),
                (ref.get("note") or ref.get("sha256") or "")[:200],
            ])
    if evidence_rows:
        lines.append(_table(
            ["Candidate", "Type", "Source", "Offset", "Member", "Row", "Note/SHA-256"],
            evidence_rows[:40],
        ))
    else:
        lines.append("_No structured evidence attached. Use `attach_evidence` after decrypting the container._")
    lines.append("")

    lines.extend(["## Verification History", ""])
    if verifications:
        lines.append(_table(
            ["Candidate", "Status", "Confidence", "Platform", "Reason"],
            [[item["candidate"], item["status"], item["confidence"],
              item.get("platform_status") or item.get("platform") or "", item["reason"]]
             for item in verifications[:20]],
        ))
    else:
        lines.append("_No verification records._")
    lines.append("")

    handoffs = []
    if latest_run:
        progress = latest_run.get("progress_json") or {}
        handoffs = progress.get("external_handoffs", [])
    lines.extend(["## External MCP Handoffs", ""])
    if handoffs:
        for item in handoffs:
            lines.append(f"- **{item.get('mcp', item.get('tool', 'external'))}**: {item.get('reason', '')}")
            for action in item.get("next_actions", [])[:6]:
                lines.append(f"  - {action}")
    else:
        lines.append("_None._")
    lines.append("")

    clues = [item for item in findings if item["kind"].startswith("clue:")][:40]
    lines.extend(["## Investigation Leads", ""])
    if clues:
        for item in clues:
            lines.append(f"- `{item['kind'].split(':', 1)[-1]}`: `{item['value'][:300]}` ({item['source']})")
    else:
        lines.append("_None._")
    lines.extend([
        "",
        "## Reproducibility",
        "",
        "1. The challenge workspace preserves imported files under `attachments/` with SHA-256 hashes.",
        "2. Every technique is recorded with status, duration, and a bounded output summary in SQLite.",
        "3. Re-run a solve with `start_autonomous_solve` or `execute_ctf_workflow`; identical previously failed techniques are skipped unless the files change.",
        "4. A flag is only **verified** after an official platform acceptance. A strong candidate is evidence-backed but unverified.",
        "",
        f"_Generated {datetime.now(timezone.utc).isoformat()} by ctf-hunter-mcp._",
        "",
    ])
    return redact_secrets("\n".join(lines))


def write_report(db: Database, settings: Settings, challenge: dict) -> dict:
    settings.reports_dir.mkdir(parents=True, exist_ok=True)
    markdown = render_writeup(db, settings, challenge)
    slug = re.sub(
        r"[^a-z0-9._-]+", "-", str(challenge.get("name") or "").lower()
    ).strip("-")[:50] or "challenge"
    path = settings.reports_dir / f"{challenge['id']}-{slug}.md"
    path.write_text(markdown, encoding="utf-8")
    return {"path": str(path), "bytes": len(markdown.encode()), "markdown": markdown}
