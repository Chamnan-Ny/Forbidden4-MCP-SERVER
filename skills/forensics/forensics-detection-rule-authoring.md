---
id: forensics-detection-rule-authoring
name: Detection rule authoring and regression testing
description: "Write and test Sigma, YARA, Suricata, and SIEM queries from forensic findings, with field validation, baseline testing, and false-positive analysis."
category: forensics
triggers: ["sigma rule", "yara rule", "suricata rule", "detection engineering", "kql", "spl", "detection rule", "hunting query", "false positive"]
tools: ["python3"]
optional_tools: ["sigma", "yara", "suricata", "chainsaw", "python3", "jq"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, challenge-sigma-4cab75]
references: [skill:forensics-category-overview, skill:challenge-sigma-4cab75]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# Detection rule authoring and regression testing

Use for defensive/blue-team challenges or deliverables that require turning
observed malicious behavior into a durable, tested detection.

## Workflow

1. **Anchor to evidence**: list exact process/command/file/registry/network
   fields and context observed; separate essential invariant fields from noisy
   fields (paths, timestamps, random names, encoding variants).
2. **Choose the format**: Sigma for log-detection portability, YARA for file/
   memory artifacts, Suricata/Zeek for network; write metadata (title, id,
   status, author, logsource/tactic, level, description, false positives).
3. **Write assertions**: validate syntax with the available compiler/parser;
   run against positive and negative sample fixtures/corpus; confirm the rule
   matches malicious cases and does not match normal host activity.
4. **Tune false positives** using baseline logs (developers, admin tools,
   updates, scripts); add filters only when justified by evidence and record
   coverage tradeoffs. Avoid brittle indicators that an attacker trivially
   changes.
5. **Deliver** the rule, test fixtures/results, expected log schema, and
   coverage/limitations note.

## Guardrails

Never deploy rules to live systems without explicit authorization; keep test
samples isolated and avoid including secrets/live flags in signatures.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["sigma", "yara", "suricata", "chainsaw", "python3", "jq"]
print("stage_workflow_ready:", hashlib.sha256(b"forensics-detection-rule-authoring").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
