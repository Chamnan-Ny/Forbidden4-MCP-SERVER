# Semantic retrieval and step→tool mapping

## Retrieval layers

`PlaybookStore.search` now builds a query profile from:

- **tokens** — normalized words minus CTF stopwords;
- **aliases / behaviors** — conservative phrase expansions such as
  `hidden in the pixels → lsb, steganography`,
  `blocks open → seccomp, sandbox`,
  `high frequency → spectrogram, audio`;
- **artifacts** — `.png`, `.pcap`, `.wav`, `.evtx`, `.dmp`, etc. (extension and
  word forms);
- **phrases** — adjacent token pairs.

Candidate generation keeps the strict FTS query first. The primary search also
runs a bounded semantic-expansion FTS pass; cross-category fallback and
alternate views stay strict to avoid flooding. If FTS returns nothing, a
semantic LIKE fallback and a bounded category scan are used.

`_hybrid_rank` scores:

| Component | Weight |
|---|---:|
| BM25 position | 0.40 |
| token overlap | 0.20 |
| alias/concept overlap | 0.15 |
| artifact overlap | 0.10 |
| behavior overlap | 0.05 |
| title overlap | 0.05 |
| exact-phrase bonus | 0.05 |
| validation/recency/prior success | capped bonuses |

Each result now carries `match_reasons` (list) and `match_explanation` (joined),
for example:

```text
artifact: .png, image, png
alias/concept: unicode, zero width
terms: characters, invisible, hidden
validation=partially_verified
```

`retrieve_for_challenge` returns those fields with the top ranked playbooks.
`search_multi` preserves the top primary results, prefers semantic fallback
matches, and suppresses duplicate titles; the final set is small and ranked.

## Measured results

The existing 20-query benchmark is unchanged; the new 10-query semantic set
uses descriptions/artifacts/behaviors and avoids exact title tokens.

| Suite | Path | R@5 before → after | R@10 before → after | MRR before → after |
|---|---|---:|---:|---:|
| 20-query | exact | 0.75 → 0.75 | 0.80 → 0.80 | 0.700 → 0.700 |
| 20-query | hybrid | 0.75 → 0.75 | 0.85 → 0.85 | 0.764 → 0.763 |
| 20-query | multi | 0.80 → 0.80 | 0.95 → 0.95 | 0.777 → 0.779 |
| 10-query semantic | exact | 0.80 → 0.80 | 0.80 → 0.80 | 0.683 → 0.683 |
| 10-query semantic | hybrid | **0.80 → 1.00** | **0.80 → 1.00** | **0.700 → 0.740** |
| 10-query semantic | multi | 0.80 → 0.80 | **0.80 → 1.00** | **0.700 → 0.725** |

20-query recall is unchanged; the 0.0009 hybrid MRR difference is measurement
noise. Semantic recall improves by 0.20 at R@5/R@10 for hybrid and 0.20 at R@10
for multi. Latency is the measured trade-off: 20-query hybrid ~34 → ~125 ms,
20-query multi ~175 → ~502 ms, semantic hybrid ~156 → ~276 ms, semantic multi
~479 → ~1023 ms on this 8 GB VM. The exact path is unchanged (~25 ms). Reports:

- `/tmp/opencode/ctf-audit/retrieval-before-v2.json`
- `/tmp/opencode/ctf-audit/retrieval-final2.json`
- `/tmp/opencode/ctf-audit/semantic-before.json`
- `/tmp/opencode/ctf-audit/semantic-final2.json`

## Step → specialist mapping

`specialists.map_playbook_steps(playbook, manager)` maps each ordered step to
candidate specialist tools using:

1. explicit `steps[].tools` / `steps[].tool`;
2. executable names from `steps[].commands` / `steps[].command`;
3. category routes when no explicit tool exists.

It is intentionally conservative: action prose is not matched to arbitrary
tools. Candidates carry `qualified_name`, `why`, `status`, `available`, and
`skip`/`duplicate_of` for repeated tools. `execute_mapped_steps` invokes the
first usable candidate per step, dedupes identical `(server, tool, arguments)`
calls, records exceptions/`ok=false` payloads, and continues. Existing
`SpecialistManager` result caching is reused.

MCP entry point: `map_playbook_tools(playbook_id, limit, execute, dry_run)`.
