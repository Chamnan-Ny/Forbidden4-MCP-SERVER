---
id: reverse-code-audit-taint-false-positive
name: Source code security audit with taint and false-positive gates
description: "Threat-model-driven source audit that traces attacker-controlled inputs to dangerous sinks and rigorously rejects false positives before reporting."
category: reverse
triggers: ["source code audit", "code review", "taint analysis", "sink", "cwe", "sast", "false positive", "vulnerability audit", "input validation"]
tools: ["python3"]
optional_tools: ["semgrep", "codeql", "python3", "rg", "bandit"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, challenge-source-code-review-sast-tools-f1c0c7]
references: [skill:reverse-category-overview, skill:challenge-source-code-review-sast-tools-f1c0c7]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# Source code security audit with taint and false-positive gates

Use when source code is available and the flag/path depends on an exploitable
logic, injection, authz, crypto, or file-handling flaw.

## Workflow

1. **Understand before searching**: read routing/entry points, trust
   boundaries, auth/session flow, data stores, configuration, and dependency
   versions. List attacker-controlled inputs and privileged sinks.
2. **Trace data flow** from source to sink including transformations,
   validation, encoding, ORM/parameterization, and framework guards. Check both
   the direct path and alternate callers/secondary entry points.
3. **Check exploitability conditions**: authentication/role required, feature
   flag, input type/length, reachable route, server config, and whether output
   is observable/reflected. A scary sink behind an unreachable branch is not a
   finding.
4. **Attempt refutation** for every candidate: identify the exact guard that
   blocks it, or build a concrete request/input that bypasses each guard.
   Prefer reproducing in a local copy/harness; keep evidence for both success
   and refutation.
5. **Rank and report** confirmed paths by impact and prerequisites; include the
   vulnerable lines, data-flow chain, proof request/response or PoC, and a
   minimal fix suggestion. Do not report style issues or unproven SAST matches
   as exploitable.

## Guardrails

Do not execute untrusted scripts to prove a bug; use static reasoning or an
isolated sandbox. Keep secrets found in source referenced by location/hash, not
copied into public reports.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["http", "request", "input", "exec", "system", "eval", "sql", "query", "deserialize", "open(", "password", "auth"]
optional = ["semgrep", "codeql", "python3", "rg", "bandit"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
