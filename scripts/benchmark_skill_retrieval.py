#!/usr/bin/env python3
"""Measure retrieval quality over the active skill corpus (title + triggers)."""
from __future__ import annotations

import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def run_skill_retrieval_benchmark(*, per_category: int = 6, limit: int = 5) -> dict[str, Any]:
    from ctf_hunter_mcp.config import get_settings
    from ctf_hunter_mcp.skills import SkillStore

    settings = get_settings()
    store = SkillStore(settings)
    store.sync()
    active = store.active_documents()
    with store.store._connect() as conn:
        indexed = int(
            conn.execute("SELECT COUNT(*) FROM documents WHERE kind = 'skill'").fetchone()[0]
        )
    by_category: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for doc in active:
        by_category[str(doc.get("category") or "misc")].append(doc)
    selected: list[tuple[str, dict[str, Any]]] = []
    for category in sorted(by_category):
        docs = sorted(by_category[category], key=lambda item: str(item.get("doc_id") or ""))
        if len(docs) > per_category:
            step = max(1, len(docs) // per_category)
            docs = docs[::step][:per_category]
        selected.extend((category, doc) for doc in docs)

    def evaluate(mode: str) -> dict[str, Any]:
        top1 = top5 = 0
        reciprocal: list[float] = []
        per_category: dict[str, dict[str, int]] = defaultdict(lambda: {"queries": 0, "top1": 0, "top5": 0})
        failures: list[dict[str, str]] = []
        for category, doc in selected:
            meta = doc.get("metadata") or {}
            triggers = [str(item) for item in (meta.get("triggers") or []) if str(item).strip()]
            title = str(doc.get("title") or meta.get("name") or "")
            if mode == "title":
                query = title
            else:
                query = " ".join(triggers[:5]) or title
            target_id = str(doc.get("doc_id") or "")
            query_source = "title" if mode == "title" else "triggers"
            if not query.strip():
                continue
            results = store.store.search(
                query,
                category=category,
                kind="skill",
                limit=limit,
                hybrid=True,
            )
            ids = [str(item.get("doc_id") or "") for item in results]
            rank = ids.index(target_id) + 1 if target_id in ids else 0
            top1 += int(rank == 1)
            top5 += int(0 < rank <= limit)
            reciprocal.append(1.0 / rank if rank else 0.0)
            bucket = per_category[category]
            bucket["queries"] += 1
            bucket["top1"] += int(rank == 1)
            bucket["top5"] += int(0 < rank <= limit)
            if rank != 1 and len(failures) < 20:
                failures.append({
                    "target": target_id,
                    "category": category,
                    "query_source": query_source,
                    "rank": str(rank),
                    "top1": ids[0] if ids else "",
                })
        total = len(reciprocal)
        return {
            "queries": total,
            "top1_accuracy": round(top1 / max(1, total), 4),
            "top5_recall": round(top5 / max(1, total), 4),
            "mrr": round(sum(reciprocal) / max(1, total), 4),
            "by_category": {
                category: {
                    **values,
                    "top1_accuracy": round(values["top1"] / max(1, values["queries"]), 4),
                    "top5_recall": round(values["top5"] / max(1, values["queries"]), 4),
                }
                for category, values in sorted(per_category.items())
            },
            "misses": failures,
        }

    return {
        "benchmark": "ctf-hunter-skill-retrieval",
        "active_skills": len(active),
        "indexed_skills": indexed,
        "sample_per_category": per_category,
        "total_sampled": len(selected),
        "limit": limit,
        "title_query": evaluate("title"),
        "trigger_query": evaluate("triggers"),
    }


if __name__ == "__main__":
    print(json.dumps(run_skill_retrieval_benchmark(), indent=2))
