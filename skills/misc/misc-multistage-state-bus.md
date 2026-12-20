---
id: misc-multistage-state-bus
name: Multi-stage state bus and proof gates
description: "Maintain typed cross-stage state (scope, credentials, keys, artifacts, sessions, capabilities, hypotheses, proofs) and gate every stage advance on fresh evidence."
category: misc
triggers: ["multi-stage", "multi stage", "state bus", "proof gate", "intermediate secret", "attack chain", "evidence gate", "stage handoff"]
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
depends_on: [misc-category-overview, misc-web3-ethereum]
references: [skill:misc-category-overview, skill:misc-web3-ethereum]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/transilienceai/communitytools"
source_license: "MIT"
---
# Multi-stage state bus and proof gates

Use this when a challenge needs more than one exploit or decode step, or when an
intermediate key, cookie, shell, coordinate, hash, or partial flag unlocks a
later stage. The goal is to stop silent stage drift and unverified guesses.

## Workflow

1. **Create a typed state ledger** in the investigation workspace. Keep one
   record per item: `id`, `kind` (scope/credential/key/token/artifact/path/
   session/capability/hypothesis/proof), `value_ref` (path, secret id, or hash,
   never raw secrets in reports), `source`, `confidence`, and `verified_by`.
2. **Record discoveries immediately** with `record_intermediate_secret`,
   `record_finding`, `add_hypothesis`, and `attach_evidence`. Do not wait until
   the end of the run to persist a credential or recovered key.
3. **Gate every transition on a proof**: known-plaintext decrypt, valid MAC/tag,
   authenticated HTTP 200 with expected identity, command output proving code
   execution, offset verified against a local crash, or hash equality. A
   plausible-looking value without a gate stays a hypothesis.
4. **Pass state explicitly**: when a later step needs a credential or file,
   reference the state record and the concrete artifact path. Use
   `list_intermediate_secrets`, `investigation_correlate`, and session tools
   (`http_session_*`, `pwn_*`, `sandbox_session_*`, `service_session_*`) to keep
   live state alive instead of re-running earlier work.
5. **Keep failed branches**: mark refuted hypotheses and dead ends with
   `record_failure` / `update_hypothesis`; preserve artifacts so a later branch
   can reuse them. Re-run `investigation_failure_analysis` after two failures on
   the same goal.
6. **Close the loop**: promote only proof-backed candidates; record stage
   summaries (what changed, what is verified, what is still assumed).

## State record template

```text
stage_id: S2
goal: derive AES key for VAULT.BIN
inputs: [artifact:extracted/keywrap.bin, artifact:photo/gps_hint.txt]
produced: {kind: key, value_ref: intermediate:<id>, verified_by: known_plaintext_check}
hypotheses: [H1 supported, H2 refuted by padding tag]
next_allowed: [decrypt vault, verify flag format]
blocked_by: none
```

## Failure branches

- If a stage cannot be verified, split it into smaller observable checks and
  test the assumption behind the stage (wrong libc, wrong crypto mode, wrong
  identity, wrong time zone, stale token).
- If two stages contradict, record both evidence items and run correlation or
  projection before choosing one.

## Research basis

- Source lead: https://github.com/transilienceai/communitytools (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import shutil

optional = ["python3"]
print("stage_workflow_ready:", __import__("hashlib").sha256(b"misc-multistage-state-bus").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
