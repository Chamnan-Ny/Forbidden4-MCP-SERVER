#!/usr/bin/env python3
"""Semantic retrieval benchmark: description/artifact/behavior queries.

This set deliberately avoids exact title tokens. It measures whether the
retriever can use aliases, artifacts, behaviors, and related concepts.
"""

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
        "query": "A PNG looks normal but the height is wrong and invisible characters are hidden in the decoded text",
        "expected": "Hidden Patronus",
        "category": "forensics",
        "variants": ["png height mismatch invisible unicode", "image metadata hidden zero width"],
    },
    {
        "query": "The binary blocks open and read, but the flag can still be leaked through allowed syscalls",
        "expected": "SeccompTools",
        "category": "pwn",
        "variants": ["seccomp filter bypass allowed syscalls", "sandbox blocks open read write"],
    },
    {
        "query": "Firmware volumes, DXE modules and Secure Boot under OVMF need to be reversed",
        "expected": "UEFI — firmware reversing and Secure Boot",
        "category": "reverse",
        "variants": ["uefi ffs dxe smm firmware reversing", "secure boot ovmf analysis"],
    },
    {
        "query": "Find secrets in commit history across many repositories without cloning everything",
        "expected": "GitHub dorking and wide source-code search",
        "category": "osint",
        "variants": ["github dork commit history secrets", "code search across repositories"],
    },
    {
        "query": "A stereo recording has text drawn in the high frequency spectrum",
        "expected": "No Bit Sings Alone",
        "category": "crypto",
        "variants": ["audio spectrogram hidden text", "high frequency wav payload"],
    },
    {
        "query": "An ext4 image has contradictory auth logs and a backdated cache modification time",
        "expected": "The False Timeline",
        "category": "forensics",
        "variants": ["ext4 timeline tampering auth log", "backdated mtime incident reconstruction"],
    },
    {
        "query": "The same object appears in AWS GCP and Azure with different hash encodings",
        "expected": "Mirror Sites",
        "category": "forensics",
        "variants": ["cross cloud object hash aws gcp azure", "etag md5hash content-md5"],
    },
    {
        "query": "Small ICMP echo payloads carry base64 chunks that reconstruct a message",
        "expected": "Deadface CTF — ICMP and DNS exfiltration from pcap",
        "category": "forensics",
        "variants": ["icmp exfiltration base64 payload", "ping covert channel pcap"],
    },
    {
        "query": "Domain controller logs show service ticket abuse and AES256 SMB admin share access",
        "expected": "Kerberos pass-the-key",
        "category": "misc",
        "variants": ["kerberos service ticket abuse smb shares", "pass the key aes256"],
    },
    {
        "query": "A capture holds a TLS client_random and a request id that derive a key with scrypt and AES-GCM",
        "expected": "The Third Key Phase",
        "category": "forensics",
        "variants": ["tls client random request id scrypt aes gcm", "pcap encrypted upload key derivation"],
    },
]


def _metrics(rows: list[dict], cases: list[dict]) -> dict:
    recalls5 = []
    recalls10 = []
    reciprocal = []
    latencies = []
    missing = []
    duplicates = 0
    seen_total = 0
    for row in rows:
        titles = [str(item.get("title") or "").lower() for item in row["results"]]
        expected = row["expected"].lower()
        rank = next((index + 1 for index, title in enumerate(titles) if expected in title), None)
        recalls5.append(1.0 if rank and rank <= 5 else 0.0)
        recalls10.append(1.0 if rank and rank <= 10 else 0.0)
        reciprocal.append(1.0 / rank if rank else 0.0)
        latencies.append(row["latency_ms"])
        if rank is None:
            missing.append(row["query"])
        seen_total += len(titles)
        duplicates += len(titles) - len(set(titles))
    return {
        "recall_at_5": round(sum(recalls5) / len(recalls5), 4),
        "recall_at_10": round(sum(recalls10) / len(recalls10), 4),
        "mrr": round(sum(reciprocal) / len(reciprocal), 4),
        "latency_ms_avg": round(statistics.mean(latencies), 3),
        "latency_ms_p95": round(sorted(latencies)[max(0, int(len(latencies) * 0.95) - 1)], 3),
        "duplicate_rate": round(duplicates / max(1, seen_total), 4),
        "queries": len(cases),
        "missing": missing,
    }


def _run(store: PlaybookStore, case: dict, path: str, repeat: int) -> dict:
    latencies = []
    results = []
    for _ in range(repeat):
        started = time.perf_counter()
        if path == "exact":
            results = store.search(
                case["query"], category=case.get("category", ""), kind="playbook",
                limit=10, hybrid=False, expand=False,
            )
        elif path == "hybrid":
            results = store.search(
                case["query"], category=case.get("category", ""), kind="playbook",
                limit=10, hybrid=True, expand=True,
            )
        else:
            results = store.search_multi(
                case["query"], category=case.get("category", ""), kind="playbook",
                limit=10, variants=case.get("variants"), include_related=True,
            )
        latencies.append((time.perf_counter() - started) * 1000)
    return {
        "query": case["query"],
        "expected": case["expected"],
        "category": case.get("category", ""),
        "results": [
            {
                "title": item.get("title", ""),
                "category": item.get("category", ""),
                "score": item.get("rrf_score") or item.get("relevance_score") or 0,
                "reasons": item.get("match_reasons") or item.get("match_explanation", ""),
            }
            for item in results
        ],
        "latency_ms": round(statistics.mean(latencies), 3),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=2)
    parser.add_argument("--report", default="")
    args = parser.parse_args()
    settings = get_settings()
    store = PlaybookStore(settings)
    report = {"documents": 0, "playbooks": 0, "cases": len(CASES), "paths": {}}
    with store._connect() as conn:
        report["documents"] = conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
        report["playbooks"] = conn.execute(
            "SELECT COUNT(*) FROM documents WHERE kind='playbook'"
        ).fetchone()[0]
    for path in ("exact", "hybrid", "multi"):
        rows = [_run(store, case, path, args.repeat) for case in CASES]
        report["paths"][path] = {
            "summary": _metrics(rows, CASES),
            "rows": rows,
        }
    text = json.dumps(report, indent=2, ensure_ascii=False)
    print(text)
    if args.report:
        target = Path(args.report).expanduser()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        print(f"report: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
