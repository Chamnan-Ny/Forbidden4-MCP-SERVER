---
id: misc-multistage-attack-tree
name: Multi-stage hypothesis tree and pivot planning
description: "Plan and execute multi-hop challenges as a bounded attack tree with hypotheses, wildcard exploration, validation, dead-end tracking, and pivot decisions."
category: misc
triggers: ["multi-hop", "multi hop", "attack tree", "attack path", "pivot plan", "branching", "exploit chain", "multi-stage"]
tools: ["python3"]
optional_tools: ["python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 95
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, challenge-ctfd-target-report-freeflag-5f9ac5]
references: [skill:misc-category-overview, skill:challenge-ctfd-target-report-freeflag-5f9ac5]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/zhaoxuya520/reverse-skill"
source_license: "MIT"
---
# Multi-stage hypothesis tree and pivot planning

Use when the path from the artifact/target to the flag is not known and the
challenge likely spans several vulnerability classes. Explore alternatives
instead of tunnel-visioning on the first plausible chain.

## Workflow

1. **Inventory** source, configs, endpoints, artifacts, disclosed hints, and
   trusted tools. Read source/config before active exploitation.
2. **Write 3 candidate hypotheses** with expected observations; make at least
   one a wildcard (format/protocol bug, fallback service, anomaly in logs,
   unintended path). Persist them with `add_hypothesis`.
3. **Rank and batch**: test 1-2 highest-value hypotheses per batch. Each test
   must define the exact observable that would confirm or refute it.
4. **Integrate and validate** every candidate with a fresh check before
   advancing the tree. A stage only becomes an edge when it has evidence.
5. **Pivot rules**: after 3 failed tests against the same conceptual goal,
   re-read all artifacts/source, search the knowledge base, and reset the
   hypothesis set. Try a new input format, target surface, or decoder.
6. **Budget**: cap experiments by remaining time/technique budget; record
   failed techniques so resume can skip them. Stop immediately on a verified
   flag or a proof-complete strong candidate; otherwise report exact blockers.

## Edge evidence contract

```text
edge: asset_A --(technique)--> asset_B
prerequisites: [credential, network reach, capability]
proof: [command transcript, response hash, decrypted known value]
feasibility: confirmed | conditional | theoretical
```

Prefer confirmed edges for the final chain. Keep inferred edges separate and
never present a theoretical pivot as a completed exploit.

## Research basis

- Source lead: https://github.com/zhaoxuya520/reverse-skill (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import shutil

optional = ["python3"]
print("stage_workflow_ready:", __import__("hashlib").sha256(b"misc-multistage-attack-tree").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
