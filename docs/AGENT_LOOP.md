# Agent Loop: Planner, Executor, Verifier

## Goal

Maximize verified flags per challenge and turn every solve into a tested,
reusable skill.

## Loop

```
challenge
  → Planner: decompose into steps and choose category path
  → Executor: run tools/skills in the sandbox
  → Observer: capture stdout/stderr/files/flags
  → Verifier: check evidence; reject unsupported candidates
  → Advisor: intervene after 3/6/9 failures or repeated identical actions
  → Promote: extract technique → dedupe → draft skill → test → activate
```

## Components

### Planner
- Reads description, files, target, category.
- Retrieves top technique playbooks/skills (RAG).
- Produces an ordered task queue with success criteria.
- Re-plans after every observation.

### Executor
- Category-specialized: web, pwn, crypto, reverse, forensics, stego, OSINT, misc.
- Uses the full toolchain, not one wrapper per tool.
- Runs commands with timeouts and records every call.

### Verifier
- Requires evidence: file+offset, HTTP response, packet, decompiled function,
  command output, or platform acceptance.
- Rejects flag-shaped strings without a source.
- Marks `verified` only on platform acceptance.

### Advisor
- Triggered on repeated failures, identical outputs, or no progress.
- Suggests an alternative technique or asks for missing context.
- Prevents long-context hallucination and rabbit holes.

## Promotion pipeline

`scripts/promote_attempt.py`

1. Input: attempt JSON with `name`, `category`, `commands`, `evidence`.
2. Dedupe by slug against `skills/generated`.
3. Write a draft skill (`auto: false`, `trusted: false`).
4. Record it in `technique_candidates`.
5. `--test` runs each command with a timeout.
6. `--activate` sets `auto/trusted: true` only if all commands pass.

## Benchmark

`scripts/benchmark.py --manifest benchmarks/hacklido.json --agent-cmd ...`

- Fixed task set, repeated trials.
- Records solved, time, exit code, output hash.
- Computes solve rate overall and per category.
- Output: `reports/benchmarks/benchmark-<timestamp>.json`.

Use the same harness before/after every agent change.

## Success metric

**Verified flags per 10 benchmark challenges**, plus time and cost.
A change that does not improve this metric is not an improvement.
