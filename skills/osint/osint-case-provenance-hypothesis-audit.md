---
id: osint-case-provenance-hypothesis-audit
name: OSINT case provenance and hypothesis audit
description: "Run OSINT/DFIR investigations with scoped evidence, source-independence checks, competing hypotheses, contradiction tracking, and confidence-separated reporting."
category: osint
triggers: ["osint investigation", "provenance", "hypothesis audit", "contradiction", "source independence", "corroboration", "investigation report", "case file", "uncertainty"]
tools: ["python3"]
optional_tools: ["python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [osint-category-overview, gap-osint-github-dork]
references: [skill:osint-category-overview, skill:gap-osint-github-dork]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/OSINT-Forge-Community/osint-forge-skills"
source_license: "Apache-2.0"
---
# OSINT case provenance and hypothesis audit

Use at the start and end of any OSINT/DFIR case to keep evidence traceable and
separate confirmed facts from inferences. Pair with ordinary collection skills.

## Workflow

1. **Scope and capture**: define the question, authorized sources, boundaries,
   and collection timestamps. For each evidence item store source URL/file
   hash, acquisition time, author/publisher, and raw excerpt/artifact path.
2. **Build evidence records**: observations (verifiable facts) vs inferences
   (interpretations) vs unknowns. Mark source independence—mirrored articles
   or copied databases are not independent corroboration.
3. **Hypothesis audit**: list competing explanations (including innocent/
   alternative ones), what evidence supports/refutes each, and what would
   disambiguate. Prefer one decisive source over many weak correlated ones.
4. **Correlate**: use shared identifiers (username, email, domain, wallet,
   image hash, timestamp, location) with confidence; flag contradictions and
   temporal impossibilities rather than hiding them.
5. **Report**: include an evidence-linked timeline, uncertainty labels, gaps,
   and reproducible search trail. Do not state an inference as fact.

## Evidence ledger template

```text
E1 | <source url/path> | <sha256> | <UTC acquired> | OBSERVATION: ...
H1 | Hypothesis ... | supportive: E1,E4 | contradictory: E2 | status: open/supported/refuted
```

If a claim cannot be verified from the collected evidence, report it as an
unknown or lead instead of a finding.

## Research basis

- Source lead: https://github.com/OSINT-Forge-Community/osint-forge-skills (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3"]
print("stage_workflow_ready:", hashlib.sha256(b"osint-case-provenance-hypothesis-audit").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
