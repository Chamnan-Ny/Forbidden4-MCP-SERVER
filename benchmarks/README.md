# Fixed challenge benchmark

This directory contains the fixed, authorized, offline challenge suite used to
measure ctf-hunter end to end. The suite is intentionally small and
deterministic; it is a regression harness, not a representative sample of real
CTF difficulty.

## What is measured

| Metric | Definition |
|---|---|
| `solve_rate` | Cases where a candidate exactly equals the known synthetic flag (ground-truth oracle). |
| `system_verification_rate` | Cases where the system's own candidate status is `verified`. This is 0 offline because there is no CTFd/platform acceptance. |
| `strong_candidate_rate` | Cases where the expected flag is a `strong_candidate` or `verified`. |
| `retrieval_hit_at_5` / `retrieval_mrr` | At least one curated relevant playbook is in the top 5 / reciprocal rank of the first relevant playbook. |
| `retrieval_strict_hit_at_5` / `retrieval_strict_mrr` | The single primary playbook for the case is in the top 5 / its reciprocal rank. |
| `planned_hit_rate` | The expected technique is present in the run's plan. |
| `executed_hit_rate` | The expected technique actually executed before the solve stopped. |
| `unnecessary_rate` | Executed techniques outside the expected set plus generic triage/scan. |
| `duplicate_rate` | Repeated executions of the same technique. |
| `mean/median/p95_solve_time_s` | Wall-clock solve time per case. |
| `repeated_dead_end_rate` | For selected cases, recorded same-challenge dead ends that were attempted again on a second run. |

## Suite

`benchmarks/challenges.json` is the fixed manifest. All artifacts are generated
locally by `scripts/benchmark_challenges.py`; no external target is contacted.

| Category | Cases |
|---|---|
| crypto | Base64, single-byte XOR, small-factor RSA |
| web | JWT claims, scoped recon, SQL error leak, GraphQL schema |
| stego | PNG LSB, PNG text chunk |
| forensics | PCAP HTTP, git history, SQLite WAL, CloudTrail JSON |
| reverse | Python bytecode |
| pwn | ELF triage |
| misc | Brainfuck, nested archive |
| osint | Indicator extraction |

The **smoke** tier is 8 cases; the **full** tier is all 18.

## Commands

```bash
# Smoke run
.venv/bin/python scripts/benchmark_challenges.py \
  --tier smoke --report /tmp/benchmark-smoke.json

# Full run against the current GraphQL-stage baseline
.venv/bin/python scripts/benchmark_challenges.py \
  --tier all \
  --baseline benchmarks/baseline/challenge_suite_deadend.json \
  --report reports/benchmark-next.json

# Establish a new baseline (do this only when intentionally promoting a run)
.venv/bin/python scripts/benchmark_challenges.py \
  --tier all --baseline benchmarks/baseline/challenge_suite_deadend.json \
  --save-baseline --report reports/benchmark-next.json
```

The runner copies the current knowledge DB into an isolated data directory,
sets `CTF_HUNTER_DATA_DIR` to that copy, and resets the runtime. It never writes
to production challenges, notes, or the production `hunter.db`.

## Baselines

| File | Meaning |
|---|---|
| `baseline/challenge_suite.json` | Pre-fix challenge-suite run (15/18 solved). Used as the before reference for the classification/planner fixes. |
| `baseline/challenge_suite_postfix.json` | Post engine-fix run (17/18 solved); comparison point before GraphQL. |
| `baseline/challenge_suite_graphql.json` | GraphQL-stage run (18/18 solved, 56/121 unnecessary calls); comparison point before dead-end avoidance. |
| `baseline/challenge_suite_deadend.json` | Dead-end-skip run (18/18 solved, 0/3 repeated dead ends); use this for future comparisons. |
| `baseline/phase1_retrieval.json` | Phase 1 20-query retrieval baseline (8,890 techniques). |
| `baseline/phase1_semantic.json` | Phase 1 semantic-retrieval baseline. |
| `results/phase1-isolate.json` | Phase 1 retrieval measured with the 9 newer playbooks removed (8,890 techniques). |

Phase 1 had retrieval metrics only. The pre-fix challenge-suite run is the
first solve/tool baseline; it is not a historical Phase 1 solve baseline.

## Measured results

Three engine-fix runs and two GraphQL-stage runs produced identical solve,
retrieval, and tool metrics. Times varied slightly.

| Metric | Pre-fix | Post engine fixes | Post GraphQL | Change (pre → GraphQL) |
|---|---:|---:|---:|---:|
| Solve rate | 0.8333 (15/18) | 0.9444 (17/18) | **1.0000 (18/18)** | **+0.1667** |
| System verification | 0.0 | 0.0 | 0.0 | 0 |
| Strong candidates | 0.8333 | 0.9444 | **1.0000** | **+0.1667** |
| Retrieval hit@5 (any relevant) | 0.7778 | 0.7778 | 0.7778 | 0 |
| Retrieval strict hit@5 | 0.3889 | 0.3889 | 0.3889 | 0 |
| Planned technique hit | 0.8889 | 1.0000 | 1.0000 | **+0.1111** |
| Executed technique hit | 0.6667 | 0.7778 | 0.7778 | **+0.1111** |
| Executed technique calls | 174 | 136 | **121** | **-53** |
| Unnecessary calls | 111 | 69 | **56** | **-55** |
| Unnecessary rate | 0.6379 | 0.5074 | **0.4628** | **-0.1751** |
| Mean solve time | 2.788 s | 2.431–2.461 s | 2.294–2.448 s | **-0.34 to -0.49 s** |
| Median solve time | 1.909 s | 1.851–1.886 s | 1.786–1.831 s | **-0.078 to -0.123 s** |
| p95 solve time | 5.143 s | 5.205–5.496 s | 5.164–5.625 s | +0.02 to +0.48 s (noisy) |
| Repeated dead ends | 1.0 (3/3) | 1.0 (3/3) | 1.0 (3/3) | **0.0 (0/3)** |

The three cases gained across stages were `modern-rsa-small`, `web-sqli-error`,
and `modern-graphql-schema`. GraphQL now solves through the local `web.graphql`
technique in 1.7–2.1 s with 7 executed techniques and 3 unnecessary calls,
versus 24 executed and 17 unnecessary in the failed run.

The p95 timing delta is **not a stable regression**: engine-fix runs differ by
0.291 s and GraphQL-stage runs by 0.461 s, which are larger than the reported
deltas. Mean and median solve times improved consistently.

## Phase 1 retrieval regression and isolation

The current index has 8,899 techniques. The Phase 1 baseline was measured at
8,890. On the current index:

| Path | Baseline MRR | Current MRR | Delta |
|---|---:|---:|---:|
| exact FTS | 0.7000 | 0.6958 | -0.0042 |
| hybrid | 0.7643 | 0.7384 | -0.0259 |
| multi-query | 0.7768 | 0.7544 | -0.0224 |

Recall@5 and Recall@10 are unchanged for all three paths.

Isolation: removing the 9 playbooks added after Phase 1 (back to 8,890
techniques) restores the baseline:

| Path | Baseline MRR | Isolated MRR | Delta |
|---|---:|---:|---:|
| exact FTS | 0.7000 | 0.7000 | 0.0000 |
| hybrid | 0.7643 | 0.7634 | -0.0009 |
| multi-query | 0.7768 | 0.7794 | +0.0026 |

The Phase 1 MRR regression is therefore attributable to index growth from the
new playbooks, not to the retrieval code. Adding useful knowledge displaced
some Phase 1 results; this is a ranking/diversity trade-off that needs a
separate fix.

## Engine fixes measured by this benchmark

### 1. Classification alias

`Database.latest_classification()` returned `primary_category`, while the
planner reads `primary`. A challenge analyzed before solving therefore planned
from `misc`, producing a generic plan and omitting category techniques. The
method now returns both fields. This is the dominant cause of the measured
gains: the RSA and web-SQLi cases now plan and execute their intended
techniques.

### 2. Challenge-scoped failure scoring

The planner no longer subtracts global failure counts from a technique's
score. A failure on one challenge must not demote that technique for an
unrelated challenge in the same local database. The benchmark cannot separate
this fix from the classification alias fix because both landed together; the
pre-fix plans were already generic `misc` plans, so the alias fix is the larger
cause.

### 3. Benchmark correctness

The RSA builder no longer contains a literal `flag{...}` placeholder that the
scanner treated as a candidate. The earlier RSA "failure" was a benchmark
artifact, not an engine result.

### 4. GraphQL capability

The installed `ctf-mcp` already provided `web_graphql_introspection`,
`web_graphql_parse_schema`, and `web_graphql_injection`. Playwright provided the
missing execution path: `browser_navigate` + `browser_evaluate` solved the
authorized benchmark target in two calls and recovered the flag. No new MCP was
needed. A local `web.graphql` technique now covers the autonomous engine path,
and the GraphQL playbook steps carry explicit Playwright/CTF-MCP tool mappings.
The suite moved from 17/18 to 18/18 and from 69 to 56 unnecessary calls.

### 5. Execution-time dead-end avoidance

`failure_records` now carries a `conditions_hash` fingerprint of the challenge
inputs (normalized description, category, target, hints, attachment hashes).
The planner emits `dead_end_decisions` for every planned technique with
`action` (`skip`, `retry`, `none`), reason, failure ID, and evidence.
`SolveEngine.run()` applies the same decisions before Phase 1 and Phase 2,
creates a persisted `steps` row with status `skipped`, and never invokes the
technique. The run progress records `dead_end_skips` and `dead_end_retries`.

Measured on the GraphQL dead-end replay:

- Before: 3/3 recorded dead ends retried (1.0).
- After: 0/3 retried (0.0); all three were skipped with a reason.
- Solve rate stayed 18/18; unnecessary calls stayed 56/121.
- A changed description or attachment changes the fingerprint and permits a
  retry; `resume_failed_techniques=true` also forces a retry.

## Regressions and limitations

- **Dead-end avoidance is measured at 0/3 retries.** Exact same-challenge,
  same-technique matches with the same conditions fingerprint are skipped.
  Legacy records without a fingerprint use the description fallback; changed
  conditions and `resume_failed_techniques=true` retry.
- **Strict retrieval is weak.** Any-relevant hit@5 is 77.8%, but the single
  primary playbook is top-5 in only 38.9% of cases. RSA, git-history,
  web-SQLi, and OSINT have no acceptable playbook in the top 5.
- **Phase 1 MRR regression** from index growth, as isolated above. Recall is
  unchanged.
- **46.3% unnecessary technique calls** remains high. The classification and
  GraphQL fixes reduced it from 63.8%, but the engine still runs a broad
  generic plan.
- **GraphQL is closed locally, not via a new MCP.** The installed Playwright
  path was tested and works; the local technique is the autonomous-engine
  route. The playbook mapper still dedupes repeated `(server, tool)` pairs, so
  later GraphQL steps need PTAI or a mapper change.
- **System verification is 0% offline.** The suite has no platform verifier;
  `solve_rate` is the ground-truth oracle metric, not platform acceptance.
- **Timing is host-load sensitive.** The dead-end-stage runs measured mean
  3.70–3.89 s vs 2.45 s and p95 8.40–9.24 s vs 5.63 s, but retrieval latency
  rose independently from ~1.30 s to ~1.87–2.08 s. The resolver microbenchmark
  is 0.526 ms per 24-technique challenge. The solve-time regression is reported
  as measured but is not attributed solely to the dead-end change.
- **SQLite WAL bytes are not deterministic.** SQLite randomizes the WAL salt;
  the flag is present and behavior is deterministic, but the artifact hash
  changes between runs. All other file builders are byte-deterministic.
- **Specialist metrics are 0.** The suite is local and does not exercise
  external MCP routing, so specialist-call counts are not a broad measure.
- **Small synthetic suite.** 18 cases cover 8 categories but are not a
  representative sample of real CTF difficulty; OSINT and pwn are shallow.

## Reproducibility

- The manifest hash is recorded as `suite.sha256`.
- Artifacts are built with fixed timestamps, fixed git dates, deterministic
  prime selection, fixed JWT/JSON ordering, and `--build-id=none` for ELF.
- The report records Python/platform, git commit and dirty state, knowledge DB
  hash, per-case artifact hashes, budgets, and the isolated workspace path.
- Three engine-fix full runs and two GraphQL-stage full runs produced identical
  solve, retrieval, and tool metrics; timing varied as reported.
- `tests/test_benchmark_suite.py` validates the manifest and byte-determinism
  of the file builders.

## Capability-gap review

See `reports/mcp-capability-gap-2026-11-28.md` for the installed-tool
check, resource costs, GraphQL playbook mapping, and the no-new-MCP decision.

## Investigation upgrade benchmark (v0.5)

`scripts/benchmark_investigation.py` measures the persistent investigation
engine against a single-pass raw-regex baseline on locally generated fixtures:
easy plain text, nested archives with escape-encoded flags, fragmented
multi-file flags, an obfuscated flag with a planted decoy, clues shared across
artifacts (domain/email/URL-encoded flag), and a 50 MiB streaming scan. It also
measures resume skipping and failure classification, and records peak memory.

```bash
.venv/bin/python scripts/benchmark_investigation.py \
  --report benchmarks/results/investigation-benchmark.json
```

The report records per-case shallow-baseline vs investigation candidates,
false positives, artifact/edge counts, feature checks, resume/failure results,
total duration, and peak memory. Measured v0.5 run
(`benchmarks/results/investigation-benchmark.json`): **6/6** investigation
detections vs **2/6** shallow raw-regex baseline, **0** false positives vs 1
(planted decoy), **5/5** multi-stage checks, resume/failure classification
both successful, 3.806 s total, 325.9 MB peak RSS.

The fixed 18-case suite after the v0.5 upgrade is saved as
`benchmarks/results/after-investigation-upgrade.json`; compare it against
`benchmarks/baseline/challenge_suite_deadend.json`. Measured v0.5 metrics:
solve rate **1.0 (18/18)**, strong candidates **1.0 (18/18)**, planned hit
1.0, executed hit 0.7222, duplicate calls 0, repeated dead ends 0,
unnecessary calls 66/127 vs baseline 56/121. Wall-clock and retrieval latency
are not directly comparable across dates because the local retrieval database
grew to 2.3 GiB (retrieval latency 8899 ms/case vs 2079 ms in the stored
baseline).
