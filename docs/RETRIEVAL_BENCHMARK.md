# Retrieval benchmark

`scripts/benchmark_retrieval.py` compares three retrieval paths on the same
labelled query set:

1. **Exact FTS** — `search(..., hybrid=false, expand=false)`.
2. **Hybrid single query** — FTS candidates reranked by concept/title overlap,
   validation, recency, and prior outcomes.
3. **Multi-query RRF** — primary hybrid query plus a cross-category fallback and
   alternate query views. One head slot is reserved for a strong
   broader/cross-category match; the rest of the tail is expanded with weighted
   reciprocal rank fusion.

## Reproduce

```bash
.venv/bin/python scripts/benchmark_retrieval.py --repeat 3 \
  --report reports/retrieval-benchmark.json
```

The 20 queries cover crypto, web, pwn, forensics, stego, OSINT/AD, reverse, and
misc. Each case has a hand-labelled expected title substring, a category hint,
and optional alternate query views. The script reports Recall@5/10, MRR, mean
and p95 latency, duplicate rate, and the queries with no match.

## Latest measured run

Index: 42,271 documents, 2,467 playbooks. Environment: 8 GB class Linux VM,
SQLite FTS5, warm page cache. `--repeat 3`.

| Path | Recall@5 | Recall@10 | MRR | Mean latency | P95 latency |
| --- | ---: | ---: | ---: | ---: | ---: |
| Exact FTS | 0.85 | 0.90 | 0.727 | 8 ms | 14 ms |
| Hybrid single | 0.85 | 0.90 | 0.760 | 14 ms | 20 ms |
| Multi-query RRF | 0.90 | 1.00 | 0.776 | 60 ms | 100 ms |

Duplicate rate was 0.0 for all paths. Exact FTS missed `heap fastbin double
free` and `SUID privilege escalation`; hybrid single missed the same two;
multi-query found both, with the fastbin technique coming from the broader
category and the SUID write-up from the cross-category fallback.

## Interpretation and limits

- The gain is concentrated in the tail: multi-query improves Recall@10 by 0.10
  and MRR by 0.049 over exact FTS, and Recall@5 by 0.05. It costs roughly
  50 ms per query on this index.
- The set is small and hand-labelled. Treat the numbers as a regression guard,
  not a universal quality score.
- `search_playbooks` defaults to the fast hybrid path. Multi-query is opt-in
  because most interactive lookups do not need the extra latency.
- Related-technique expansion is appended only after the ranked results and is
  bounded by `limit`; it does not displace the primary head.
- The comparison is lexical/concept-based. No embedding model is installed or
  claimed.
