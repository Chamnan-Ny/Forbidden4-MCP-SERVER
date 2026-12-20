#!/usr/bin/env python3
"""Repeatable retrieval benchmark: exact FTS baseline vs multi-query RRF."""

from __future__ import annotations

import argparse
import json
import statistics
import time
from pathlib import Path

from ctf_hunter_mcp.config import get_settings
from ctf_hunter_mcp.playbooks import PlaybookStore

CASES = [
    {
        "query": "AES PIN key derivation block reversal",
        "expected": "AES Is Secure",
        "category": "crypto",
        "variants": ["AES key derived from a PIN", "block reversal encrypted PIN brute force"],
    },
    {
        "query": "Kerberos delegation",
        "expected": "Kerberos Delegation - Unconstrained Delegation",
        "category": "",
        "variants": ["unconstrained Kerberos delegation abuse", "domain controller delegation"],
    },
    {
        "query": "SQL injection login bypass",
        "expected": "Login SQL injection bypass",
        "category": "web",
        "variants": ["SQL injection authentication bypass", "login form SQLi"],
    },
    {
        "query": "heap fastbin double free",
        "expected": "fastbin dup consolidate",
        "category": "pwn",
        "variants": ["double free fastbin chunk overlap", "heap fastbin attack"],
    },
    {
        "query": "RSA common modulus shared prime",
        "expected": "Common Factor",
        "category": "crypto",
        "variants": ["RSA shared prime gcd", "common modulus attack"],
    },
    {
        "query": "iOS iTunes backup Manifest.db",
        "expected": "Ouroboros",
        "category": "",
        "variants": ["mobile iTunes backup hashed filenames", "Manifest.db forensics"],
    },
    {
        "query": "JWT alg none",
        "expected": "JWT",
        "category": "web",
        "variants": ["JSON web token algorithm confusion", "JWT none signature bypass"],
    },
    {
        "query": "SSTI Jinja sandbox",
        "expected": "SSTI",
        "category": "web",
        "variants": ["server side template injection Jinja", "template sandbox escape"],
    },
    {
        "query": "SSRF internal metadata",
        "expected": "SSRF",
        "category": "web",
        "variants": ["server side request forgery metadata endpoint", "internal service discovery"],
    },
    {
        "query": "log poisoning LFI",
        "expected": "LFI to RCE",
        "category": "web",
        "variants": ["local file inclusion log poisoning", "LFI to RCE via logs"],
    },
    {
        "query": "ret2libc ROP",
        "expected": "ret2libc",
        "category": "pwn",
        "variants": ["return to libc exploitation", "ROP chain libc leak"],
    },
    {
        "query": "Kerberoasting",
        "expected": "Kerberoast",
        "category": "",
        "variants": ["Kerberos SPN service account cracking", "AS-REP roasting"],
    },
    {
        "query": "pcap HTTP exfiltration",
        "expected": "pcap",
        "category": "forensics",
        "variants": ["packet capture HTTP data exfiltration", "Wireshark HTTP objects"],
    },
    {
        "query": "PNG LSB steganography",
        "expected": "LSB",
        "category": "stego",
        "variants": ["image least significant bit payload", "PNG hidden data"],
    },
    {
        "query": "SUID privilege escalation",
        "expected": "Breaking the Cave Lab",
        "category": "misc",
        "variants": ["Linux SUID binary privesc", "setuid root escalation"],
    },
    {
        "query": "ADCS ESC8 certificate relay",
        "expected": "ESC8",
        "category": "",
        "variants": ["Active Directory certificate services relay", "AD CS ESC8"],
    },
    {
        "query": "V8 type confusion",
        "expected": "V8",
        "category": "pwn",
        "variants": ["browser type confusion exploit", "V8 JavaScript engine bug"],
    },
    {
        "query": "kernel UAF",
        "expected": "Kernel",
        "category": "pwn",
        "variants": ["Linux kernel use after free", "kernel heap exploitation"],
    },
    {
        "query": "format string leak",
        "expected": "format string",
        "category": "pwn",
        "variants": ["printf format string vulnerability", "format string arbitrary read"],
    },
    {
        "query": "race condition web",
        "expected": "race",
        "category": "web",
        "variants": ["concurrent request race condition", "TOCTOU web exploit"],
    },
]


def _rank(docs: list[dict], expected: str) -> int | None:
    needle = expected.lower()
    for index, doc in enumerate(docs, start=1):
        if needle in str(doc.get("title") or "").lower():
            return index
    return None


def measure(store: PlaybookStore, *, multi: bool, repeat: int, hybrid: bool = False) -> dict:
    ranks: list[int | None] = []
    latencies: list[float] = []
    duplicates = 0
    returned = 0
    for case in CASES:
        docs: list[dict] = []
        for _ in range(repeat):
            started = time.perf_counter()
            if multi:
                docs = store.search_multi(
                    case["query"],
                    category=case["category"],
                    kind="playbook",
                    limit=10,
                    variants=case.get("variants") or [],
                    include_related=True,
                )
            else:
                docs = store.search(
                    case["query"],
                    category=case["category"],
                    kind="playbook",
                    limit=10,
                    hybrid=hybrid,
                    expand=hybrid,
                )
            latencies.append((time.perf_counter() - started) * 1000)
        ids = [doc.get("doc_id") for doc in docs]
        duplicates += len(ids) - len(set(ids))
        returned += len(ids)
        ranks.append(_rank(docs, case["expected"]))
    recall5 = sum(1 for rank in ranks if rank and rank <= 5) / len(CASES)
    recall10 = sum(1 for rank in ranks if rank and rank <= 10) / len(CASES)
    mrr = statistics.mean([1.0 / rank if rank else 0.0 for rank in ranks])
    return {
        "recall_at_5": round(recall5, 4),
        "recall_at_10": round(recall10, 4),
        "mrr": round(mrr, 4),
        "latency_ms_avg": round(statistics.mean(latencies), 3),
        "latency_ms_p95": round(sorted(latencies)[int(len(latencies) * 0.95) - 1], 3),
        "duplicate_rate": round(duplicates / max(1, returned), 4),
        "queries": len(CASES),
        "missing": [case["query"] for case, rank in zip(CASES, ranks) if not rank],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--report", default="")
    args = parser.parse_args()
    settings = get_settings()
    store = PlaybookStore(settings)
    baseline = measure(store, multi=False, repeat=max(1, args.repeat))
    hybrid_single = measure(store, multi=False, repeat=max(1, args.repeat), hybrid=True)
    improved = measure(store, multi=True, repeat=max(1, args.repeat))
    with store._connect() as conn:
        documents = conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
        attempts = conn.execute("SELECT COUNT(*) FROM attempt_feedback").fetchone()[0]
        relations = conn.execute("SELECT COUNT(*) FROM technique_relations").fetchone()[0]
    report = {
        "documents": documents,
        "playbooks": store.count_playbooks(),
        "attempt_feedback_rows": attempts,
        "relations": relations,
        "baseline_exact_fts": baseline,
        "hybrid_single": hybrid_single,
        "multi_query_rrf": improved,
        "delta": {
            "recall_at_5": round(improved["recall_at_5"] - baseline["recall_at_5"], 4),
            "recall_at_10": round(improved["recall_at_10"] - baseline["recall_at_10"], 4),
            "mrr": round(improved["mrr"] - baseline["mrr"], 4),
            "latency_ms_avg": round(improved["latency_ms_avg"] - baseline["latency_ms_avg"], 3),
        },
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    if args.report:
        path = Path(args.report).expanduser()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"report: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
