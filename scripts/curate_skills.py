#!/usr/bin/env python3
"""Curate structured skill metadata across the existing Markdown corpus.

Non-destructive and idempotent: only missing frontmatter fields are added
(version, level, depends_on, references, created_at, updated_at,
evaluation_status). Existing values and skill bodies are never modified.
Optionally creates category overview SKILL.md guides which technique skills can
depend on for hierarchy/dependency resolution.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROJECT = Path(__file__).resolve().parents[1]
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", re.S)
ADVANCED_RE = re.compile(
    r"(?i)(advanced|multi[-_ ]?stage|chain|exploit|heap|uaf|use.after.free|ret2|"
    r"kernel|virtual.machine|custom.vm|oracle|protocol|attack|injection)"
)

CATEGORY_GUIDES: dict[str, dict[str, Any]] = {
    "pwn": {
        "name": "PWN category workflow",
        "description": "Category-level PWN workflow: binary recon, mitigations, debugging, exploitation, and remote service validation.",
        "triggers": ["pwn", "binary exploitation", "buffer overflow", "rop", "heap", "format string"],
        "body": (
            "## Workflow\n\n"
            "1. Identify architecture, mitigations, symbols, and imported functions with `file`, `checksec`, `nm`, `strings`, and disassembly.\n"
            "2. Confirm the primitive locally in GDB/pwndbg, then reproduce against the authorized remote service.\n"
            "3. Build the minimal exploit chain (ret2win/ret2libc/ROP/heap/format string), leak required addresses, and verify the recovered flag.\n"
        ),
    },
    "forensics": {
        "name": "Forensics category workflow",
        "description": "Category-level forensics workflow: artifact triage, carving, filesystem/memory/pcap/log analysis, timeline reconstruction, and correlation.",
        "triggers": ["forensics", "pcap", "disk image", "memory dump", "carve", "logs", "timeline"],
        "body": (
            "## Workflow\n\n"
            "1. Inventory every artifact, hash it, and identify embedded signatures/archives before extracting.\n"
            "2. Analyze specialized formats (pcap, disk/memory, registry/EVTX, logs, documents, databases).\n"
            "3. Correlate clues across artifacts, normalize timestamps to UTC, and bind every candidate to exact byte/record evidence.\n"
        ),
    },
    "reverse": {
        "name": "Reverse engineering category workflow",
        "description": "Category-level reverse workflow: static triage, strings/symbols, decompilation, dynamic debugging, VM/bytecode reconstruction, and algorithm reimplementation.",
        "triggers": ["reverse", "reverse engineering", "crackme", "decompile", "disassemble", "bytecode", "virtual machine"],
        "body": (
            "## Workflow\n\n"
            "1. Triage binary format, architecture, imports, strings, and packed/VM indicators.\n"
            "2. Combine static decompilation/disassembly with dynamic debugging and controlled inputs.\n"
            "3. Reconstruct the validation algorithm, reimplement it in Python, and recover/verify the flag from evidence.\n"
        ),
    },
    "web": {
        "name": "Web category workflow",
        "description": "Category-level web workflow for authorized targets: reconnaissance, source/JS review, authentication/JWT, injection, access control, and multi-stage exploitation.",
        "triggers": ["web", "http", "sql injection", "ssrf", "ssti", "jwt", "authentication", "upload"],
        "body": (
            "## Workflow\n\n"
            "1. Scope-lock to the authorized target; map routes, headers, cookies, JS bundles, and API surfaces.\n"
            "2. Test authentication, session/JWT handling, access control, and conservative injection probes.\n"
            "3. Chain findings step by step, preserve requests/responses, and verify the flag via the challenge mechanism.\n"
        ),
    },
    "crypto": {
        "name": "Crypto category workflow",
        "description": "Category-level cryptography workflow: encodings, classical ciphers, RSA/ECC/DH analysis, symmetric modes, PRNG weaknesses, and implementation mistakes.",
        "triggers": ["crypto", "rsa", "aes", "xor", "cipher", "diffie", "nonce", "hash"],
        "body": (
            "## Workflow\n\n"
            "1. Normalize encodings and identify primitive/parameters from the artifact or oracle.\n"
            "2. Analyze mathematical structure and implementation mistakes before brute force; test small-factor, reuse, oracle, and lattice hypotheses.\n"
            "3. Decrypt/derive the secret, preserve the recipe transform history, and verify the recovered flag.\n"
        ),
    },
    "osint": {
        "name": "OSINT category workflow",
        "description": "Category-level OSINT workflow: public information discovery, metadata, geolocation, username/domain/website analysis, and multi-source correlation.",
        "triggers": ["osint", "geolocation", "username", "domain", "public information", "metadata", "social media"],
        "body": (
            "## Workflow\n\n"
            "1. Extract identifiers and metadata from challenge-provided text/images; stay within public, challenge-provided identities.\n"
            "2. Cross-reference public sources, maps/imagery, historical data, and timezone clues.\n"
            "3. Correlate multiple independent clues and format the verified answer/flag exactly as requested.\n"
        ),
    },
    "misc": {
        "name": "Misc category workflow",
        "description": "Category-level miscellaneous workflow: encoding chains, esolangs, puzzles, custom protocols, QR/barcodes, unusual formats, and hybrid logic puzzles.",
        "triggers": ["misc", "encoding", "puzzle", "esolang", "qr", "barcode", "protocol", "unusual format"],
        "body": (
            "## Workflow\n\n"
            "1. Identify the data format/encoding and try bounded recursive transformations with provenance.\n"
            "2. For custom protocols or puzzles, reconstruct the rules from samples and script the solver.\n"
            "3. Verify the result against the challenge's expected format/mechanism.\n"
        ),
    },
    "stego": {
        "name": "Steganography category workflow",
        "description": "Category-level steganography workflow: image/audio/video LSB, bit planes, metadata/chunks, spectrograms, hidden archives, polyglots, and nested payloads.",
        "triggers": ["stego", "steganography", "lsb", "hidden", "spectrogram", "png", "audio", "image"],
        "body": (
            "## Workflow\n\n"
            "1. Inspect metadata, chunks, appended data, entropy, and bit planes before expensive extraction.\n"
            "2. Test category-appropriate LSB/audio/spectrogram/polyglot/archive hypotheses and record derived artifacts.\n"
            "3. Decode nested payloads, correlate intermediate secrets, and verify the final flag.\n"
        ),
    },
    "active-directory": {
        "name": "Active Directory category workflow",
        "description": "Category-level Active Directory workflow for authorized labs: enumeration, Kerberos/NTLM, ADCS, delegation, ACLs, and path-to-domain-admin validation.",
        "triggers": ["active directory", "kerberos", "ldap", "adcs", "domain controller", "bloodhound"],
        "body": (
            "## Workflow\n\n"
            "1. Confirm engagement scope and collect domain, users, groups, shares, SPNs, and certificate templates.\n"
            "2. Analyze misconfigurations (Kerberos, ADCS ESC, ACL delegation) and select the least disruptive path.\n"
            "3. Validate the path in the authorized lab, record evidence, and recover the flag.\n"
        ),
    },
}


def _frontmatter_lines(text: str) -> tuple[list[str], int, int] | None:
    if not text.startswith("---"):
        return None
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return None
    end_index = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end_index = index
            break
    if end_index is None:
        return None
    return lines, 1, end_index


def _parse_fields(lines: list[str], start: int, end: int) -> dict[str, str]:
    fields: dict[str, str] = {}
    for raw in lines[start:end]:
        if not raw.strip() or raw.startswith((" ", "\t")) or ":" not in raw:
            continue
        key, value = raw.split(":", 1)
        fields[key.strip()] = value.strip()
    return fields


def _clean_value(value: str) -> str:
    return value.strip().strip('"').strip("'").strip()


def _derive_level(path: Path, fields: dict[str, str], id_value: str, name: str) -> str:
    if path.name == "SKILL.md":
        return "category"
    category = _clean_value(fields.get("category", ""))
    if id_value == f"{category}-category-overview" or id_value.endswith("-category-overview"):
        return "category"
    combined = f"{id_value} {name}"
    if ADVANCED_RE.search(combined):
        return "advanced"
    return "technique"


def _determine_updates(
    path: Path,
    fields: dict[str, str],
    *,
    guide_ids: set[str],
    default_date: str,
) -> dict[str, str]:
    category = _clean_value(fields.get("category", "")).lower()
    id_value = _clean_value(fields.get("id", ""))
    name = _clean_value(fields.get("name", path.stem))
    updates: dict[str, str] = {}
    if "version" not in fields or not fields["version"].strip():
        updates["version"] = "1.0.0"
    if "level" not in fields or not fields["level"].strip():
        updates["level"] = _derive_level(path, fields, id_value, name)
    if "depends_on" not in fields or not fields["depends_on"].strip():
        if path.name == "SKILL.md" or id_value.endswith("-category-overview"):
            updates["depends_on"] = "[]"
        elif category in guide_ids:
            updates["depends_on"] = f"[{category}-category-overview]"
        else:
            updates["depends_on"] = "[]"
    if "references" not in fields or not fields["references"].strip():
        updates["references"] = "[]"
    if "created_at" not in fields or not fields["created_at"].strip():
        updates["created_at"] = default_date
    if "updated_at" not in fields or not fields["updated_at"].strip():
        updates["updated_at"] = default_date
    if "evaluation_status" not in fields or not fields["evaluation_status"].strip():
        validation = _clean_value(fields.get("validation", "")).lower()
        if validation == "verified":
            updates["evaluation_status"] = "verified"
        elif validation in {"tested", "partially_verified"}:
            updates["evaluation_status"] = "tested"
        elif validation == "authored":
            updates["evaluation_status"] = "authored"
        else:
            updates["evaluation_status"] = "unverified"
    return updates


def _guide_text(category: str, guide: dict[str, Any], date: str) -> str:
    return "\n".join([
        "---",
        f"id: {category}-category-overview",
        f"name: {guide['name']}",
        f"description: {guide['description']}",
        f"category: {category}",
        "version: 1.0.0",
        "level: category",
        f"triggers: [{', '.join(guide['triggers'])}]",
        "tools: []",
        "artifacts: []",
        "requires: []",
        "auto: false",
        "trusted: true",
        "priority: 60",
        "network: false",
        "validation: authored",
        "evaluation_status: authored",
        "depends_on: []",
        "references: []",
        f"created_at: {date}",
        f"updated_at: {date}",
        "---",
        f"# {guide['name']}",
        "",
        guide["body"].strip(),
        "",
    ])


def ensure_category_guides(
    skills_dir: Path, *, apply: bool = False, date: str = ""
) -> dict[str, Any]:
    date = date or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    created: list[str] = []
    existing: list[str] = []
    for category, guide in CATEGORY_GUIDES.items():
        directory = skills_dir / category
        path = directory / "SKILL.md"
        if path.exists():
            existing.append(str(path))
            continue
        created.append(str(path))
        if apply:
            directory.mkdir(parents=True, exist_ok=True)
            path.write_text(_guide_text(category, guide, date), encoding="utf-8")
    return {"created": created, "existing": existing, "categories": len(CATEGORY_GUIDES)}


def curate_skills(
    skills_dir: Path,
    *,
    apply: bool = False,
    create_guides: bool = True,
    limit: int = 0,
) -> dict[str, Any]:
    skills_dir = Path(skills_dir).expanduser().resolve()
    if not skills_dir.is_dir():
        raise FileNotFoundError(f"skills dir not found: {skills_dir}")
    date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    guide_result: dict[str, Any] = {"created": [], "existing": [], "categories": 0}
    if create_guides:
        guide_result = ensure_category_guides(skills_dir, apply=apply, date=date)
    guide_ids = set(CATEGORY_GUIDES)
    files = sorted(skills_dir.rglob("*.md"))
    if limit and limit > 0:
        files = files[:limit]
    counts: Counter = Counter()
    by_category: Counter = Counter()
    changed_files: list[str] = []
    skipped = 0
    for path in files:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            skipped += 1
            continue
        parsed = _frontmatter_lines(text)
        if not parsed:
            skipped += 1
            continue
        lines, start, end = parsed
        fields = _parse_fields(lines, start, end)
        if "category" not in fields or "name" not in fields:
            skipped += 1
            continue
        updates = _determine_updates(
            path, fields, guide_ids=guide_ids, default_date=date
        )
        if not updates:
            continue
        if apply:
            additions = [f"{key}: {value}\n" for key, value in updates.items()]
            new_lines = lines[:end] + additions + lines[end:]
            new_text = "".join(new_lines)
            try:
                path.write_text(new_text, encoding="utf-8")
            except OSError:
                skipped += 1
                continue
        changed_files.append(str(path.relative_to(skills_dir)))
        counts.update(updates.keys())
        by_category[_clean_value(fields.get("category", "")).lower()] += 1
    return {
        "ok": True,
        "skills_dir": str(skills_dir),
        "apply": bool(apply),
        "files_scanned": len(files),
        "files_changed": len(changed_files),
        "skipped": skipped,
        "fields_added": dict(counts),
        "changed_by_category": dict(by_category),
        "guides": guide_result,
        "changed_sample": changed_files[:50],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skills-dir", default=str(PROJECT / "skills"))
    parser.add_argument("--apply", action="store_true", help="write changes (default: dry-run)")
    parser.add_argument("--no-guides", action="store_true")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--json-out", default="")
    args = parser.parse_args()
    result = curate_skills(
        Path(args.skills_dir),
        apply=bool(args.apply),
        create_guides=not args.no_guides,
        limit=max(0, args.limit),
    )
    if args.json_out:
        out = Path(args.json_out).expanduser().resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({
        key: value
        for key, value in result.items()
        if key != "changed_sample"
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
