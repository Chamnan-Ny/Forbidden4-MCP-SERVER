---
id: web-bug-bounty-workflow-dedupe-report
name: Bug-bounty workflow: scope, recon-to-report, dedupe, and triage
description: "Run a disciplined bug-bounty/security assessment workflow: scope mapping, recon, testing, deduplication, severity scoring, and high-signal report writing."
category: web
triggers: ["bug bounty", "bugbounty", "report writing", "deduplication", "triage", "severity", "scope", "pentest report", "recon-to-report"]
tools: ["python3"]
optional_tools: ["python3", "curl", "ffuf", "nuclei", "burp"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 84
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, challenge-cybench-target-report-05-motp-9382eb]
references: [skill:web-category-overview, skill:challenge-cybench-target-report-05-motp-9382eb]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/NULL200OK/null200ok-bug-bounty-skill"
source_license: "MIT"
---
# Bug-bounty workflow: scope, recon-to-report, dedupe, and triage

Use for bug-bounty-style challenges/programs where the deliverable is a
validated report or the path spans broad recon.

## Workflow

1. **Scope gate**: parse program policy/scope/exclusions, asset types,
   credentials/rules of engagement, rate limits, and prohibited techniques.
   Convert scope into an explicit allowlist; stop if target is out of scope.
2. **Recon -> attack surface**: passive/active discovery folded into a graph
   of hosts/apps/APIs/identities/features; prioritize high-impact business
   functions and auth boundaries, not just technology fingerprints.
3. **Test hypotheses**: pick one vulnerability hypothesis per flow, use two
   accounts when needed, capture exact request/response, minimize harm, and
   verify impact against a control request. Record negative results.
4. **Dedupe/triage**: compare candidate against known public reports/root cause
   and prior local findings; classify as duplicate/informational/valid using
   program severity guidance. Re-test the minimal PoC from a fresh session.
5. **Report**: title, affected asset/endpoint, summary, prerequisites, exact
   reproduction steps, evidence/requests, impact, severity rationale, fix,
   and scope/timestamp. Avoid unproven speculation.

## Guardrails

Never access out-of-scope assets or other users' data; respect rate limits and
use canary accounts. Redact tokens/cookies in reports.

## Research basis

- Source lead: https://github.com/NULL200OK/null200ok-bug-bounty-skill (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3", "curl", "ffuf", "nuclei", "burp"]
print("stage_workflow_ready:", hashlib.sha256(b"web-bug-bounty-workflow-dedupe-report").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
