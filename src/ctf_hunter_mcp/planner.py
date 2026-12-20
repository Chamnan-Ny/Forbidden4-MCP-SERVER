"""Technique selection, hypotheses, and external-MCP routing."""

from __future__ import annotations

import hashlib
import logging
import re
from pathlib import Path
from typing import Iterable

from .config import Settings
from .db import Database
from .integrations import routes as external_routes
from .models import SolveBudget
from .playbooks import (
    PlaybookStore,
    challenge_conditions_hash,
    retrieve_for_challenge,
)
from .specialists import static_recommendations
from .techniques import REGISTRY, Technique
from .techniques.base import TechniqueContext, text_sources

LOG = logging.getLogger(__name__)


HYPOTHESES = {
    "crypto": [
        "The description or attachment contains an encoding chain (base64/hex/base32/Base58).",
        "A short ciphertext is a classical cipher (Caesar/ROT/Vigenere/Atbash/Morse).",
        "RSA parameters are present and one factor is recoverable (small factor, close primes, small d).",
        "A key is reused or XOR is used with a short repeating key.",
    ],
    "forensics": [
        "The artifact contains network traffic with HTTP/DNS payloads or exported objects.",
        "Deleted/embedded files can be carved from the container.",
        "Memory or disk strings expose credentials, commands, or the flag.",
        "Logs reveal the attack path, a hidden endpoint, or a token.",
        "Mixed local timestamp offsets hide the real order; normalize every source to UTC before comparing.",
        "Chat exports preserve edit histories and deleted-message shadows that expose the real actor.",
        "A sealed/verdict blob often uses key material built from the confirmed actor plus the exact UTC event time.",
    ],
    "stego": [
        "Image/audio LSB planes contain a text payload.",
        "PNG text chunks or metadata contain a hidden message.",
        "Data is appended after a valid image/document end marker.",
        "A password-protected stego tool was used with an empty/common passphrase.",
    ],
    "web": [
        "The target exposes source, backups, robots.txt, or a debug endpoint.",
        "A parameter is vulnerable to SQL injection, LFI, SSTI, or command injection.",
        "The flag is in a JavaScript bundle, HTML comment, API response, or cookie.",
        "Access control can be bypassed with a direct object reference.",
    ],
    "reverse": [
        "The binary compares input against a derived constant or flag string.",
        "Strings are encoded/transformed (XOR/reverse/base64) and recovered statically.",
        "Packing or a custom VM requires decompiler/xref work in Ghidra or IDA.",
        "The validation logic can be reproduced in Python without executing the binary.",
    ],
    "pwn": [
        "A stack overflow gives control of the return address or a win function.",
        "A format-string or heap primitive exposes memory or arbitrary write.",
        "The binary leaks libc or a PIE base, enabling ROP.",
        "The remote service returns the flag after a local exploit succeeds.",
    ],
    "osint": [
        "The challenge text contains a username, email, domain, or metadata seed.",
        "A public profile or repository references the challenge author or flag.",
        "DNS/WHOIS/certificate-transparency records reveal the next host.",
        "Metadata (EXIF/author/software) links artifacts to a public identity.",
    ],
    "misc": [
        "The payload is a custom encoding or esoteric language.",
        "A program/puzzle must be solved rather than exploited.",
        "A structured file (JSON/env/config) contains a hidden token.",
        "The flag is hidden in an archive, QR code, or unusual file format.",
    ],
}


TECHNIQUE_SIGNAL_HINTS: dict[str, tuple[str, ...]] = {
    "crypto.aes_seed_oracle": (
        "aes(", "aes-ecb", "aes ecb", "known-plaintext", "known plaintext",
        "oracle", "small seed", "seed", "flag.enc",
    ),
    "crypto.rsa": (
        "rsa", "modulus", "prime", "ciphertext", "n =", "n=", "e =", "c =",
    ),
    "crypto.xor_single": ("xor", "single-byte", "single byte"),
    "crypto.classical": (
        "caesar", "vigenere", "substitution", "rot13", "frequency", "atbash",
    ),
    "crypto.jwt": ("jwt", "eyj", "claims"),
    "crypto.decode_chain": (
        "base64", "base32", "base58", "hex", "encoded", "encoding", "decode",
    ),
    "crypto.hash_lookup": (
        "md5", "sha1", "sha256", "sha512", "hash", "password", "hex digest",
        "hex string", "single hex", "find the password",
    ),
    "crypto.identity_time_keyforge": (
        "sealed", "keyforge", "verdict", "identity", "event time", "leak",
    ),
    "crypto.lcg_truncated": (
        "lcg", "linear congruential", "truncated", "high bits", "top bits",
        "leak_bits", "readings", "fpylll", "keystream", "future states",
    ),
    "reverse.stack_vm": (
        "stack machine", "stack-machine", "bytecode", "opcode", "push",
        "custom vm", "vm", "virtual machine", "rodata",
    ),
    "reverse.crypto_chain_oracle": (
        "fermat", "wiener", "berlekamp", "subset-sum", "lfsr", "phase_omega",
        "hilbert", "aes-256-cbc", "eigenstate", "multi-stage crypto",
    ),
    "misc.split_flag_assembly": (
        "split flag", "decoded form", "comments", "developer note", "base64",
        "fragment", "flag is hidden on this page", "view source",
    ),
    "osint.artifact_clue_assembly": (
        "osint", "artifact", "alias", "vendor", "registry", "calendar",
        "photo", "leaked", "clue", "correlation", "forum",
    ),
    "forensics.ooxml_kdf_pipeline": (
        "xlsm", "xlsx", "docm", "macro", "ooxml", "workbook", "lnk", "msg",
        "hkdf", "aes-gcm", "embedded object", "office", "escrow",
    ),
    "stego.steghide": (
        "steghide", "stegseek", "embedded secret", "passphrase", "appended data",
    ),
    "misc.esolang": (
        "brainfuck", "ook", "esolang", "program prints", "befunge",
    ),
    "reverse.python": ("pyc", "bytecode", "marshal", "python source", ".py"),
    "reverse.static": (
        "elf", "binary", "ghidra", "decompile", "disassemble", "wasm",
        "android", "apk", "pe32", "crackme", "obfuscated",
    ),
    "reverse.transform_strings": (
        "rot13", "reversed", "transform", "obfuscated", "encoded string",
    ),
    "pwn.checksec": (
        "buffer overflow", "rop", "canary", "pie", "seccomp", "heap",
        "libc", "ret2", "shellcode", "use-after-free", "uaf", "tcache",
    ),
    "pwn.cyclic_markers": ("buffer overflow", "cyclic", "offset", "crash"),
    "forensics.pcap": ("pcap", "pcapng", "wireshark", "tshark", "packet", "dns", "http"),
    "forensics.git": ("git ", ".git", "commit history", "repository"),
    "forensics.logs": ("log", "audit", "cloudtrail", "eventlog", "evtx"),
    "metadata.exif": ("exif", "jpeg", "jpg", "photo", "camera"),
    "stego.indexed_palette_mask": (
        "indexed", "palette", "polyglot", "concatenated png", "mask", "ocr",
    ),
    "stego.image_lsb": ("lsb", "pixel", "bit plane", "palette", "png", "image"),
    "stego.png_chunks": ("png", "chunk", "polyglot", "trailing", "itext"),
    "stego.audio_lsb": ("wav", "audio", "spectrogram", "dtmf", "sstv"),
    "archive.extract": ("zip", "archive", "tar", "gzip", "nested", "extract"),
    "carve.signatures": ("carve", "deleted", "fragment", "sector", "disk image", "forensic"),
    "misc.encodings": ("encoding", "brainfuck", "esolang", "morse", "rot47"),
    "misc.json_secrets": ("json", "config", "secret", ".env"),
    "osint.indicators": ("osint", "username", "domain", "email", "whois", "dns"),
}

KIND_TECHNIQUE_BOOSTS: dict[str, tuple[str, ...]] = {
    "archive": ("archive.extract", "carve.signatures", "triage.files"),
    "pcap": ("forensics.pcap",),
    "image": ("stego.image_lsb", "stego.indexed_palette_mask", "stego.png_chunks", "metadata.exif"),
    "audio": ("stego.audio_lsb",),
    "elf": ("pwn.checksec", "reverse.static"),
    "pe": ("reverse.static",),
    "wasm": ("reverse.static",),
    "python-bytecode": ("reverse.python",),
    "database": ("forensics.logs", "misc.json_secrets"),
    "text": ("crypto.decode_chain", "misc.encodings"),
    "disk": ("carve.signatures",),
    "memory": ("forensics.logs", "carve.signatures"),
}

TEXT_SAMPLE_KINDS = {"text", "json", "xml", "html", "script", "source", "database"}
TEXT_SAMPLE_SUFFIXES = {
    ".txt", ".log", ".json", ".jsonl", ".xml", ".html", ".htm", ".csv",
    ".py", ".js", ".ts", ".php", ".c", ".cpp", ".h", ".java", ".md",
    ".yaml", ".yml", ".toml", ".ini", ".conf", ".sql", ".sh",
}


def _attachment_signal_sample(
    challenge: dict, attachments: list[dict], *, max_files: int = 8, max_chars: int = 4000
) -> str:
    """Read a bounded text sample from small text-ish attachments for signal boost."""
    workspace = Path(str(challenge.get("workspace") or "")).expanduser()
    parts: list[str] = []
    if not str(workspace):
        return ""
    for attachment in attachments[:max_files]:
        kind = str(attachment.get("kind") or "").lower()
        name = str(attachment.get("name") or "")
        suffix = Path(name).suffix.lower()
        if kind not in TEXT_SAMPLE_KINDS and suffix not in TEXT_SAMPLE_SUFFIXES:
            continue
        raw_path = Path(str(attachment.get("stored_path") or ""))
        path = raw_path if raw_path.is_absolute() else workspace / raw_path
        try:
            data = path.read_bytes()[:max_chars]
        except OSError:
            continue
        if b"\x00" in data[:512]:
            continue
        text = data.decode("utf-8", errors="ignore")
        if text:
            parts.append(text[:max_chars])
            if sum(len(item) for item in parts) >= max_chars * 2:
                break
    return "\n".join(parts)[: max_chars * 2]


def _signal_boost(
    technique_id: str,
    signal_text: str,
    artifact_kinds: set[str],
    *,
    categories: Iterable[str],
    primary: str,
    secondary: list[str],
) -> int:
    technique_categories = {str(item).lower() for item in categories}
    matching = {str(primary).lower(), *[str(item).lower() for item in secondary]}
    # A generic "all" category does not make a technique on-category for signal
    # boosting; otherwise generic decoders would be boosted ahead of direct
    # reverse/crypto techniques on unrelated text attachments.
    on_category = bool((technique_categories - {"all"}) & matching)
    hit = 0
    for phrase in TECHNIQUE_SIGNAL_HINTS.get(technique_id, ()):
        if phrase in signal_text:
            hit += 12
    if hit:
        hit = min(48, hit)
    if technique_id == "misc.esolang" and re.search(r"[+\-<>\[\].,]{12,}", signal_text):
        # A dense run of Brainfuck/Ook-like instruction characters in a text
        # attachment is a much stronger signal than generic prose.
        hit = max(hit, 40)
    for kind in artifact_kinds:
        if technique_id in KIND_TECHNIQUE_BOOSTS.get(kind, ()):
            hit += 10
    if not on_category:
        # Off-category signals only nudge ranking slightly; they must not push
        # a cross-domain helper ahead of on-category techniques in tight
        # parallel budgets (which would count as unnecessary work).
        hit = hit // 4
    return min(56, hit)


def _stats_map(db: Database, category: str) -> dict[str, dict]:
    return {item["key"]: item for item in db.technique_stats(category=category, limit=200)}


def _score(
    technique: Technique,
    *,
    primary: str,
    secondary: list[str],
    stats: dict[str, dict],
    budget: SolveBudget,
    signal_boost: int = 0,
) -> int:
    score = technique.priority
    if primary in technique.categories:
        score += 28
    if "all" in technique.categories:
        score += 12
    if any(category in technique.categories for category in secondary):
        score += 10
    score += int(signal_boost)
    if technique.requires_network and not budget.allow_network:
        score -= 100
    if technique.requires_execution and not budget.allow_execution:
        score -= 100
    stat = stats.get(technique.id, {})
    successes = int(stat.get("successes") or 0)
    if successes:
        score += min(16, successes * 2)
    # Failures are challenge-scoped evidence, not a global verdict on the
    # technique. They are surfaced through failure_records/check_dead_ends for
    # the challenge that produced them; they must not demote the technique for
    # an unrelated challenge in the same local database.
    score -= technique.cost * 2
    return score


def build_plan(
    settings: Settings,
    db: Database,
    *,
    challenge: dict,
    attachments: list[dict],
    classification: dict,
    budget: SolveBudget,
    evidence_terms: list[str] | None = None,
    exclude_ids: set[str] | None = None,
) -> list[Technique]:
    primary = classification.get("primary", "misc")
    secondary = [item for item in classification.get("secondary", []) if isinstance(item, str)]
    stats = _stats_map(db, primary)
    artifact_kinds = {
        str(item.get("kind") or "").lower() for item in attachments
        if item.get("kind")
    }
    signal_text = "\n".join([
        str(challenge.get("name") or ""),
        str(challenge.get("description") or ""),
        str(challenge.get("hints_json") or ""),
        " ".join(str(item.get("name") or "") for item in attachments),
        _attachment_signal_sample(challenge, attachments),
    ]).lower()
    scored: list[tuple[int, Technique]] = []
    excluded = set(exclude_ids or ())
    for technique in REGISTRY.values():
        if technique.id in excluded:
            continue
        if technique.requires_network and not budget.allow_network:
            continue
        if technique.requires_execution and not budget.allow_execution:
            continue
        matches = (
            technique.always
            or "all" in technique.categories
            or primary in technique.categories
            or any(category in technique.categories for category in secondary)
        )
        # A fallback set keeps the agent from getting stuck on one category.
        fallback = technique.priority >= 70 and len(scored) < budget.max_techniques * 2
        if not matches and not fallback:
            continue
        scored.append((_score(
            technique,
            primary=primary,
            secondary=secondary,
            stats=stats,
            budget=budget,
            signal_boost=_signal_boost(
                technique.id,
                signal_text,
                artifact_kinds,
                categories=technique.categories,
                primary=primary,
                secondary=secondary,
            ),
        ), technique))
    # Skills are executable procedures, not passive writeups. They compete with
    # built-in techniques but are appended after the highest-priority local
    # techniques unless their category/trigger match is strong.
    try:
        from .skills import skill_techniques

        for skill in skill_techniques(
            settings,
            challenge,
            classification,
            attachments=attachments,
            limit=4,
            evidence_terms=evidence_terms or [],
        ):
            if skill.id in excluded:
                continue
            if skill.requires_network and not budget.allow_network:
                continue
            if skill.requires_execution and not budget.allow_execution:
                continue
            score = skill.priority
            if primary in skill.categories:
                score += 28
            if any(category in skill.categories for category in secondary):
                score += 10
            scored.append((score, skill))
    except Exception:  # noqa: BLE001 - skill discovery must not break planning
        LOG.debug("skill discovery failed", exc_info=True)
    scored.sort(key=lambda item: (-item[0], item[1].cost, item[1].id))
    # Always keep the cheap initial recon scans in the plan. Category-specific
    # techniques can outscore them, and without a reservation a tight budget
    # would drop the scanners that solve most challenges in phase 1.
    core_scan_ids = {"triage.files", "scan.raw", "scan.strings"}
    core_scans = [technique for _, technique in scored if technique.id in core_scan_ids]
    remaining_scored = [technique for _, technique in scored if technique.id not in core_scan_ids]
    selected: list[Technique] = []
    seen: set[str] = set()
    for technique in [*core_scans, *remaining_scored]:
        if technique.id in seen:
            continue
        seen.add(technique.id)
        selected.append(technique)
        if len(selected) >= budget.max_techniques:
            break
    return selected


def dedup_key(technique: Technique, challenge: dict, attachments: list[dict]) -> str:
    material = "|".join(sorted(item.get("sha256", "") for item in attachments))
    payload = f"{technique.id}|{challenge.get('target', '')}|{material}"
    return hashlib.sha256(payload.encode()).hexdigest()[:24]


def generate_hypotheses(classification: dict, attachments: list[dict]) -> list[str]:
    primary = classification.get("primary", "misc")
    items = list(HYPOTHESES.get(primary, HYPOTHESES["misc"]))
    kinds = {str(item.get("kind", "")) for item in attachments}
    if "pcap" in kinds:
        items.insert(0, "The pcap contains the flag in HTTP/DNS/payload bytes or an exported object.")
    if "image" in kinds:
        items.insert(0, "The image has an LSB payload or appended/chunk metadata.")
    if "elf" in kinds:
        items.insert(0, "The ELF contains a validation function and static string transformations.")
    if "archive" in kinds:
        items.insert(0, "The archive contains nested files that must be extracted and scanned.")
    return items


def strategy(
    settings: Settings,
    db: Database,
    *,
    challenge: dict,
    attachments: list[dict],
    classification: dict,
    budget: SolveBudget,
    evidence_terms: list[str] | None = None,
) -> dict:
    plan = build_plan(
        settings, db, challenge=challenge, attachments=attachments,
        classification=classification, budget=budget,
        evidence_terms=evidence_terms or [],
    )
    routes = external_routes(classification.get("primary", "misc"), classification.get("signals", []))
    # Add AD routing when the text clearly mentions Active Directory.
    description = (challenge.get("description") or "").lower()
    if any(word in description for word in ("active directory", "kerberos", "ldap", "adcs", "bloodhound")):
        routes = external_routes("web", ["active directory"] + classification.get("signals", []))
    retrieval: dict = {"query": "", "count": 0, "playbooks": []}
    try:
        retrieval = retrieve_for_challenge(
            settings,
            challenge,
            classification,
            attachments=attachments,
            findings=db.list_findings(challenge["id"], limit=20),
            limit=3,
        )
    except Exception as exc:  # noqa: BLE001 - retrieval must not break planning
        LOG.warning("playbook retrieval failed: %s", exc)
        retrieval["error"] = str(exc)
    known_dead_ends = retrieval.get("known_dead_ends", [])
    conditions_hash = challenge_conditions_hash(challenge, attachments)
    dead_end_decisions: list[dict[str, Any]] = []
    dead_end_avoided: list[str] = []
    dead_end_retries: list[str] = []
    decision_by_id: dict[str, dict[str, Any]] = {}
    challenge_id = str(challenge.get("id") or "")
    if challenge_id:
        try:
            store = PlaybookStore(settings)
            decisions = store.resolve_dead_ends(
                challenge_id,
                [(technique.id, technique.title) for technique in plan],
                conditions_hash=conditions_hash,
                description=str(challenge.get("description") or ""),
                resume=bool(settings.resume_failed_techniques),
            )
            for technique in plan:
                decision = decisions.get(
                    technique.id,
                    {
                        "action": "none",
                        "reason": "no same-challenge dead end for this technique",
                    },
                )
                entry = {
                    "technique_id": technique.id,
                    "title": technique.title,
                    **decision,
                }
                dead_end_decisions.append(entry)
                decision_by_id[technique.id] = entry
                if decision.get("action") == "skip":
                    dead_end_avoided.append(technique.id)
                elif decision.get("action") == "retry":
                    dead_end_retries.append(technique.id)
        except Exception as exc:  # noqa: BLE001 - planning must continue
            LOG.warning("dead-end resolution failed: %s", exc)
            dead_end_decisions.append(
                {
                    "technique_id": "",
                    "action": "none",
                    "reason": f"dead-end lookup failed: {exc}",
                }
            )
    next_technique = next(
        (
            item
            for item in plan
            if decision_by_id.get(item.id, {}).get("action") != "skip"
        ),
        None,
    )
    if next_technique:
        next_action = next_technique.id
    elif plan:
        next_action = (
            "No non-dead-end local technique; use external MCP routing."
        )
    else:
        next_action = "No local technique matched; use external MCP routing."

    retrieved_skills: list[dict[str, Any]] = []
    try:
        from .skill_manager import SkillManager

        activated = SkillManager(settings).activate(
            challenge, classification, attachments=attachments, limit=2
        )
        for item in activated:
            retrieved_skills.append({
                "id": item["id"],
                "name": item["name"],
                "description": item["description"],
                "category": item["category"],
                "triggers": item.get("triggers", []),
                "tools": item.get("tools", []),
                "auto": item.get("auto", False),
                "trusted": item.get("trusted", False),
                "priority": item.get("priority", 65),
                "validation": item.get("validation", "unverified"),
                "version": item.get("version", "1.0.0"),
                "level": item.get("level", "technique"),
                "depends_on": item.get("depends_on", []),
                "selected": item.get("selected", True),
                "score": item.get("score", 0.0),
                "reasons": item.get("reasons", []),
                "missing_tools": item.get("missing_tools", []),
                "source_playbook": item.get("source_playbook", ""),
                "source_type": item.get("source_type", "technique"),
                "body": (item.get("body") or "")[:6000],
            })
    except Exception:  # noqa: BLE001 - skill discovery must not break planning
        LOG.debug("skill hint discovery failed", exc_info=True)

    recommended: dict[str, Any] = {}
    model_route: dict[str, Any] = {}
    try:
        from .capabilities import recommended_budget, resource_snapshot

        artifacts = []
        try:
            artifacts = db.list_artifacts(challenge["id"], limit=1000) if challenge.get("id") else []
        except Exception:  # noqa: BLE001
            artifacts = []
        resources = resource_snapshot(settings, db)
        recommended = recommended_budget(
            classification,
            attachments=attachments,
            artifact_count=len(artifacts),
            resources=resources,
            settings=settings,
        )
    except Exception:  # noqa: BLE001 - budget recommendation is advisory
        LOG.debug("adaptive budget recommendation failed", exc_info=True)
    try:
        from .model_router import ModelRouter

        primary = classification.get("primary", "misc")
        complexity = classification.get("complexity", "medium")
        model_route = ModelRouter(settings, db).route(
            "auto", complexity=complexity, category=primary
        )
    except Exception:  # noqa: BLE001 - model routing is advisory
        LOG.debug("model route recommendation failed", exc_info=True)

    return {
        "classification": classification,
        "hypotheses": generate_hypotheses(classification, attachments),
        "planned_techniques": [
            {
                "id": technique.id,
                "title": technique.title,
                "categories": technique.categories,
                "priority": technique.priority,
                "cost": technique.cost,
                "requires_network": technique.requires_network,
                "requires_execution": technique.requires_execution,
                "external_mcp": technique.external_mcp,
            }
            for technique in plan
        ],
        "external_mcp_routes": routes,
        "specialist_recommendations": static_recommendations(
            classification.get("primary", "misc"),
            classification.get("signals", []),
            retrieval["playbooks"],
        ),
        "budget": budget.model_dump(),
        "retrieved_playbooks": retrieval["playbooks"],
        "retrieved_skills": retrieved_skills,
        "recommended_budget": recommended,
        "model_route": model_route,
        "retrieval": retrieval,
        "known_dead_ends": known_dead_ends,
        "dead_end_warnings": retrieval.get("dead_end_warnings", []),
        "dead_end_conditions_hash": conditions_hash,
        "dead_end_decisions": dead_end_decisions,
        "dead_end_avoided": dead_end_avoided,
        "dead_end_retries": dead_end_retries,
        "next_action": next_action,
    }


def evidence_summary(db: Database, challenge_id: str) -> dict:
    findings = db.list_findings(challenge_id, limit=200)
    candidates = db.list_candidates(challenge_id)
    return {
        "finding_count": len(findings),
        "candidate_count": len(candidates),
        "clue_count": sum(1 for item in findings if item["kind"].startswith("clue:")),
        "top_candidates": candidates[:5],
        "recent_findings": [
            {"kind": item["kind"], "value": item["value"][:300], "source": item["source"]}
            for item in findings[:15]
        ],
    }
