"""Reproducible retrieval-quality benchmark for the write-up knowledge base.

Builds a temporary store with topical write-ups plus duplicate copies, runs
queries before and after ``prune_writeup_duplicates``, and reports recall@5,
MRR, top-1 relevance, and the share of top-5 slots wasted on duplicate copies.
"""

from __future__ import annotations

import hashlib
import json
import statistics
import tempfile
import time
from pathlib import Path
from typing import Any

from .config import Settings
from .playbooks import PlaybookStore

TOPICS: list[tuple[str, str, str]] = [
    ("sqli", "web", "SQL injection union select login bypass database dump"),
    ("jwt", "web", "JWT none algorithm confusion forge cookie authentication"),
    ("rsa", "crypto", "RSA common modulus attack small exponent decrypt ciphertext"),
    ("aes", "crypto", "AES CBC padding oracle recover plaintext block"),
    ("heap", "pwn", "heap tcache poisoning use-after-free double free glibc"),
    ("rop", "pwn", "stack buffer overflow rop chain libc leak canary"),
    ("pcap", "forensics", "pcap wireshark tcp stream carve transferred files"),
    ("stego", "stego", "LSB steganography steghide spectrogram audio image"),
    ("geo", "osint", "OSINT geolocation coordinates photo landmark whois"),
    ("rev", "reverse", "ghidra decompile bytecode virtual machine obfuscated firmware"),
    ("voip", "forensics", "SIP RTP VoIP pcap STUN TURN SRTP codec audio extraction"),
    ("ics", "forensics", "Modbus DNP3 S7comm PLC OT capture register writes"),
    ("webauthn", "web", "WebAuthn FIDO2 passkey challenge origin RP ID CTAP2"),
    ("pqc", "crypto", "ML-KEM Kyber ML-DSA Dilithium side channel fault decapsulation"),
    ("cloudflare", "misc", "Cloudflare Workers Firebase Firestore Supabase RLS PostgREST key"),
]


def _make_store(root: Path) -> PlaybookStore:
    settings = Settings(
        workspace=root,
        challenges_dir=root / "challenges",
        reports_dir=root / "reports",
        knowledge_dir=root / "knowledge",
        data_dir=root / "data",
        cache_dir=root / "cache",
    )
    return PlaybookStore(settings)


def _doc_text(topic: str, query: str, variant: int) -> str:
    extra = (
        "Use the first technique with a detailed script and a sanity check."
        if variant == 0
        else "Validate with an alternate technique and compare every intermediate value."
    )
    return f"# {topic} writeup {variant}\n\n{query}.\n\n{extra}\n\n{query}.\n"


def _evaluate(
    store: PlaybookStore,
    queries: list[dict[str, Any]],
    canonical_by_source: dict[str, str],
    duplicate_sources: set[str],
) -> dict[str, Any]:
    top_k = 5
    recalls: list[float] = []
    reciprocal_ranks: list[float] = []
    top1_hits = 0
    duplicate_slots = 0
    slots = 0
    latencies: list[float] = []
    for item in queries:
        started = time.perf_counter()
        results = store.search(item["query"], limit=top_k)
        latencies.append((time.perf_counter() - started) * 1000.0)
        relevant = set(item["relevant"])
        seen: set[str] = set()
        first_rank = 0
        for rank, result in enumerate(results[:top_k], start=1):
            source = str(result.get("source") or "")
            slots += 1
            if source in duplicate_sources:
                duplicate_slots += 1
            doc = canonical_by_source.get(source)
            if doc in relevant:
                seen.add(doc)
                if not first_rank:
                    first_rank = rank
        recalls.append(len(seen) / len(relevant))
        reciprocal_ranks.append(1.0 / first_rank if first_rank else 0.0)
        if results and str(results[0].get("source") or "") in canonical_by_source:
            top1_hits += int(canonical_by_source[str(results[0]["source"])] in relevant)
    with store._connect() as conn:
        index_docs = int(
            conn.execute(
                "SELECT COUNT(*) FROM documents WHERE kind = 'writeup'"
            ).fetchone()[0]
        )
    return {
        "queries": len(queries),
        "top_k": top_k,
        "index_docs": index_docs,
        "recall_at_5": round(sum(recalls) / len(recalls), 4),
        "mrr": round(sum(reciprocal_ranks) / len(reciprocal_ranks), 4),
        "top1_relevant": round(top1_hits / len(queries), 4),
        "duplicate_slot_rate": round(duplicate_slots / max(1, slots), 4),
        "latency_ms_median": round(statistics.median(latencies), 3),
    }


def run_benchmark() -> dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix="ctf-hunter-retrieval-") as folder:
        root = Path(folder)
        store = _make_store(root)
        canonical_by_source: dict[str, str] = {}
        duplicate_sources: set[str] = set()
        queries: list[dict[str, Any]] = []

        for topic, category, query_text in TOPICS:
            relevant: list[str] = []
            for variant in (0, 1):
                doc_name = f"{topic}-{variant}"
                relevant.append(doc_name)
                body = _doc_text(topic, query_text, variant)
                canonical = root / f"{doc_name}.md"
                canonical.write_text(
                    f"---\nurl: https://bench.example/{doc_name}\ncategory: {category}\n---\n" + body,
                    encoding="utf-8",
                )
                store.ingest_writeup(canonical, category=category)
                canonical_by_source[str(canonical.resolve())] = doc_name

                # One duplicate copy per document (same body/hash, different path).
                duplicate = root / "mirror" / doc_name / "index.md"
                duplicate.parent.mkdir(parents=True, exist_ok=True)
                duplicate.write_text(body, encoding="utf-8")
                source = str(duplicate.resolve())
                prefix = f"writeup:{hashlib.sha1(source.encode()).hexdigest()[:12]}"
                store._upsert(
                    doc_id=f"{prefix}:1",
                    kind="writeup",
                    title=f"{topic} writeup {variant}",
                    category=category,
                    source=source,
                    body=body,
                    metadata={"path": source},
                )
                with store._connect() as conn:
                    store._register_writeup(
                        conn,
                        url="",
                        content_hash=store.lookup_writeup(
                            url=f"https://bench.example/{doc_name}"
                        )["matches"][0]["content_hash"],
                        title=f"{topic} writeup {variant}",
                        title_key="",
                        category=category,
                        source=source,
                        doc_prefix=prefix,
                        chunks=1,
                    )
                    conn.commit()
                duplicate_sources.add(source)
            queries.append({"query": query_text, "relevant": relevant})

        before = _evaluate(store, queries, canonical_by_source, duplicate_sources)
        prune = store.prune_writeup_duplicates(dry_run=False, confirm=True)
        after = _evaluate(store, queries, canonical_by_source, duplicate_sources)
        return {
            "ok": True,
            "documents_before": len(canonical_by_source) + len(duplicate_sources),
            "documents_removed": prune.get("documents_removed", 0),
            "index_reduction_ratio": round(
                1 - after["index_docs"] / max(1, before["index_docs"]), 3
            ),
            "quality_preserved": bool(
                after["recall_at_5"] >= before["recall_at_5"]
                and after["mrr"] >= before["mrr"]
            ),
            "before": before,
            "after": after,
            "delta": {
                "recall_at_5": round(after["recall_at_5"] - before["recall_at_5"], 4),
                "mrr": round(after["mrr"] - before["mrr"], 4),
                "duplicate_slot_rate": round(
                    after["duplicate_slot_rate"] - before["duplicate_slot_rate"], 4
                ),
            },
        }


if __name__ == "__main__":
    print(json.dumps(run_benchmark(), indent=2))
