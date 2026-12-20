---
id: misc-engagement-state-ledger
name: Engagement state ledger and credential provenance
description: "Maintain a durable multi-stage task ledger with scope, authorization, credential provenance, access inventory, artifacts, hypotheses, decisions, and verified transitions."
category: misc
triggers: ["engagement state", "task memory", "checkpoint", "credential provenance", "resume", "state ledger", "multi-stage", "stage state", "handoff"]
tools: ["python3"]
optional_tools: ["python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 96
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, challenge-dirty-pipe-ac196e]
references: [skill:misc-category-overview, skill:challenge-dirty-pipe-ac196e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# Engagement state ledger and credential provenance

Use for long or interrupted multi-stage tasks where chat history alone is not a
reliable source of truth.

## Workflow

1. **Track six records** with `record_stage_state`:
   - `scope`: allowed targets, boundaries, authorization source, forbidden actions
   - `credential`/`key`/`token`: value stored with source and confidence; verify
     before use; never paste secrets into reports
   - `artifact`/`path`/`session`: file path, hash, or live session id needed later
   - `capability`: what code execution, file read, identity, or network reach
     was actually proven
   - `hypothesis`: open alternatives and what observation would refute them
   - `decision`/`proof`: why a branch was chosen and the evidence attesting it
2. **Gate transitions**: mark an item `verified` only with a concrete proof
   (authenticated response, known-plaintext, command output, hash match).
   Use `status=refuted` for disproven assumptions and `superseded` for stale
   values; do not delete them.
3. **Resume explicitly**: call `list_stage_state` and
   `investigation_resume_state` before continuing; reuse existing sessions and
   credentials instead of re-deriving them. Update values by key when refreshed.
4. **Handoff cleanly**: before context compaction or branch switching, record
   one concise note per active item and reference artifacts by path/id. Keep
   secrets in the state store, not in narrative text.

## Ledger discipline

```text
scope: target + boundaries (verified)
credential admin-pw: source=db dump, status=unverified
key vault-key: source=stage-1 XOR, status=verified, proof=known plaintext
session web-admin: http session id, verified by GET /me 200
capability: local file read in stage-1 container
```

If a stage cannot be verified, record it as unverified with the missing check
and continue only on branches that do not depend on it.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3"]
print("stage_workflow_ready:", hashlib.sha256(b"misc-engagement-state-ledger").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
