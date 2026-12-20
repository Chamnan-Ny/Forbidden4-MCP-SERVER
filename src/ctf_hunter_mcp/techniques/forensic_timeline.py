"""Forensic timeline correlation and identity+time key forging techniques."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from .. import keyforge as key_forge
from .. import timeline as timeline_mod
from .base import TechniqueContext, register


def _attachment_paths(ctx: TechniqueContext) -> list[Path]:
    paths: list[Path] = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if path.is_file():
            paths.append(path)
    return paths


@register(
    id="forensics.timeline_correlation",
    title="Cross-source timeline and identity attribution",
    categories=["forensics", "osint", "misc"],
    priority=94,
    cost=2,
    description=(
        "Normalize mixed local-offset timestamps to UTC, merge chat exports, "
        "rendered HTML, CDN logs and EXIF, link handles to UIDs/IPs/user agents, "
        "and rank likely leakers and exact event times."
    ),
)
def forensics_timeline_correlation(ctx: TechniqueContext):
    result = timeline_mod.reconstruct(
        _attachment_paths(ctx), challenge_name=ctx.challenge.get("name", "")
    )
    if not result.get("event_count"):
        return ctx.result(
            "forensics.timeline_correlation",
            status="no_signal",
            summary="No timestamped chat/log/EXIF evidence found.",
        )
    for suspect in result.get("suspects", [])[:20]:
        ctx.add_finding(
            "timeline_suspect",
            str(suspect.get("handle", "")),
            "timeline",
            confidence=float(suspect.get("confidence", 0.5)),
            metadata=suspect,
        )
    if result.get("likely_leaker"):
        ctx.add_finding(
            "timeline_leak_candidate",
            str(result["likely_leaker"]),
            "timeline",
            confidence=0.8,
            metadata={
                "likely_event_time": result.get("likely_event_time", ""),
                "primary_event": result.get("primary_event"),
                "suspects": result.get("suspects", [])[:10],
            },
        )
    preview: list[str] = []
    if result.get("likely_leaker") and result.get("likely_event_time"):
        preview = [
            item["material"]
            for item in key_forge.identity_time_materials(
                str(result["likely_leaker"]),
                result["likely_event_time"],
                extra_tokens=[ctx.challenge.get("name", "")],
                max_materials=500,
            )[:30]
        ]
    output = {
        "event_count": result.get("event_count", 0),
        "sources": result.get("sources", []),
        "identities": result.get("identities", [])[:30],
        "suspects": result.get("suspects", [])[:15],
        "leak_events": result.get("leak_events", [])[:15],
        "likely_leaker": result.get("likely_leaker", ""),
        "likely_event_time": result.get("likely_event_time", ""),
        "primary_event": result.get("primary_event"),
        "key_material_preview": preview,
        "warnings": result.get("warnings", []),
    }
    return ctx.result(
        "forensics.timeline_correlation",
        summary=(
            f"{result.get('event_count', 0)} events; "
            f"likely leaker={result.get('likely_leaker', '') or 'unknown'}; "
            f"event_time={result.get('likely_event_time', '') or 'unknown'}"
        ),
        output=output,
    )


def _sealed_candidates(ctx: TechniqueContext) -> list[Path]:
    candidates: list[Path] = []
    for path in _attachment_paths(ctx):
        try:
            size = path.stat().st_size
        except OSError:
            continue
        if not 8 <= size <= 2 * 1024 * 1024:
            continue
        name = path.name.lower()
        suffix = path.suffix.lower()
        if suffix in {".locked", ".sealed", ".enc", ".encrypted", ".blob", ".b64"} or any(
            term in name for term in ("locked", "sealed", "verdict", "encrypted", "blob")
        ):
            candidates.append(path)
    return candidates


@register(
    id="crypto.identity_time_keyforge",
    title="Identity+event-time key forge",
    categories=["crypto", "forensics", "misc"],
    priority=92,
    cost=3,
    description=(
        "For a sealed/verdict blob, build key material from the attributed "
        "identity and exact UTC event time with exhaustive separators and "
        "hash/encoding transforms, then test XOR/RC4/AES/ChaCha layouts."
    ),
)
def crypto_identity_time_keyforge(ctx: TechniqueContext):
    sealed = _sealed_candidates(ctx)
    if not sealed:
        return ctx.result(
            "crypto.identity_time_keyforge",
            status="no_signal",
            summary="No sealed/verdict-like blob found.",
        )
    timeline_result = timeline_mod.reconstruct(
        _attachment_paths(ctx), challenge_name=ctx.challenge.get("name", "")
    )
    identity = str(timeline_result.get("likely_leaker", ""))
    event_time = str(timeline_result.get("likely_event_time", ""))
    if not identity or not event_time:
        return ctx.result(
            "crypto.identity_time_keyforge",
            status="no_signal",
            summary="Sealed blob found, but no identity/event-time attribution.",
            output={"sealed_blobs": [str(path) for path in sealed[:10]]},
        )
    total_tested = 0
    all_hits: list[dict] = []
    outputs: list[dict] = []
    ledger = key_forge.SearchLedger(ctx.workspace)
    for path in sealed[:10]:
        try:
            blob, encoding = key_forge.decode_blob(path.read_bytes())
        except OSError:
            continue
        materials = key_forge.identity_time_materials(
            identity, event_time,
            extra_tokens=[ctx.challenge.get("name", "")],
            max_materials=50_000,
        )
        search = key_forge.run_search(blob, materials, max_candidates=50_000)
        total_tested += int(search.get("tested_count", 0))
        ledger.record(
            ciphertext_sha256=hashlib.sha256(blob).hexdigest(),
            identity=identity,
            event_time=event_time,
            known_prefixes=key_forge.KNOWN_PREFIXES,
            tested_separators=search.get("tested_separators", []),
            tested_hash_modes=search.get("tested_hash_modes", []),
            tested_ciphers=search.get("tested_ciphers", []),
            tested_count=int(search.get("tested_count", 0)),
            hits=search.get("hits", []),
            truncated=bool(search.get("truncated")),
            encoding=encoding,
            materials_preview=[item["material"] for item in materials[:20]],
        )
        for hit in search.get("hits", []):
            all_hits.append(hit)
            ctx.add_finding(
                "key_forge_hit",
                str(hit.get("plaintext", ""))[:1000],
                f"keyforge:{path.name}",
                confidence=0.95,
                metadata=hit,
            )
            ctx.scan_text(
                str(hit.get("plaintext", "")),
                f"keyforge:{path.name}",
            )
        outputs.append({
            "path": str(path),
            "encoding": encoding,
            "tested": search.get("tested_count", 0),
            "hits": len(search.get("hits", [])),
            "gaps": key_forge.expected_gaps(
                tested_separators=search.get("tested_separators", []),
                tested_hash_modes=search.get("tested_hash_modes", []),
                tested_ciphers=search.get("tested_ciphers", []),
            ),
        })
    if not all_hits:
        return ctx.result(
            "crypto.identity_time_keyforge",
            status="ok",
            summary=f"Tested {total_tested} key/cipher combinations; no flag-shaped plaintext.",
            output={
                "identity": identity,
                "event_time": event_time,
                "tested": total_tested,
                "blobs": outputs,
                "ledger_path": str(ledger.path),
            },
        )
    return ctx.result(
        "crypto.identity_time_keyforge",
        summary=f"Recovered {len(all_hits)} key-forge hit(s) for {identity} @ {event_time}.",
        output={
            "identity": identity,
            "event_time": event_time,
            "tested": total_tested,
            "hits": all_hits[:20],
            "blobs": outputs,
            "ledger_path": str(ledger.path),
        },
    )
