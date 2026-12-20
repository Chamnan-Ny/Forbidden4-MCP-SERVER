"""Retrieval-quality benchmark: dedupe pruning must preserve relevance."""
from __future__ import annotations

from ctf_hunter_mcp.retrieval_benchmark import run_benchmark


def test_retrieval_quality_preserved_after_prune():
    result = run_benchmark()
    assert result["ok"] is True
    assert result["quality_preserved"] is True
    assert result["before"]["index_docs"] == 60
    assert result["after"]["index_docs"] == 30
    assert result["documents_removed"] == 30
    assert result["index_reduction_ratio"] == 0.5
    assert result["before"]["recall_at_5"] == 1.0
    assert result["after"]["recall_at_5"] >= result["before"]["recall_at_5"]
    assert result["after"]["mrr"] >= result["before"]["mrr"]
    assert result["after"]["top1_relevant"] >= result["before"]["top1_relevant"]
    assert result["after"]["duplicate_slot_rate"] == 0.0
    assert result["before"]["queries"] == result["after"]["queries"] == 15
