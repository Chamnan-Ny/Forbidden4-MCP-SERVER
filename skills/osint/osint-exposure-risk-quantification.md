---
id: osint-exposure-risk-quantification
name: Exposure risk quantification and finding ranking
description: "Turn OSINT/recon findings into a defensible, communicated risk ranking using asset value, exposure, exploit feasibility, and evidence confidence."
category: osint
triggers: ["risk quantification", "exposure score", "prioritize findings", "fair model", "asset criticality", "risk ranking", "executive report"]
tools: ["python3"]
optional_tools: ["python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [osint-category-overview, gap-osint-breach-check]
references: [skill:osint-category-overview, skill:gap-osint-breach-check]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/elementalsouls/Claude-OSINT"
source_license: "MIT"
---
# Exposure risk quantification and finding ranking

Use after recon or multi-stage evidence collection to prioritize which exposure
matters and produce a defensible report.

## Workflow

1. **Normalize findings**: each finding has asset identity/ownership
   confidence, exposure state (internet-facing/auth/privileged), data/sensitivity
   context, exploit prerequisites, and evidence quality.
2. **Quantify transparently**: use a documented scoring model (FAIR-style or
   factor matrix) separating **loss event frequency** (threat capability,
   reachability, control strength) from **loss magnitude** (crown-jewel value,
   data sensitivity, dependency). Do not hide assumptions inside a single
   opaque CVSS number.
3. **Handle uncertainty**: record confidence intervals/ranges or low/medium/
   high bands; mark unverified ownership/exposure. Avoid double-counting
   multiple findings on the same asset.
4. **Rank and recommend**: rank by expected risk and effort-to-remediate;
   group findings into attack paths/chains where one exposure unlocks another.
   Provide owner, evidence link, and concrete validation step for each.
5. **Communicate**: executive summary (top risks, assumptions, scope), technical
   table, and evidence appendix; state what was not tested.

## Guardrails

Never inflate a hypothesis into a confirmed exposure; preserve evidence paths/
timestamps and redact sensitive values in reports.

## Research basis

- Source lead: https://github.com/elementalsouls/Claude-OSINT (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3"]
print("stage_workflow_ready:", hashlib.sha256(b"osint-exposure-risk-quantification").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
