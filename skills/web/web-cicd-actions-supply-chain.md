---
id: web-cicd-actions-supply-chain
name: CI/CD, GitHub Actions, and software supply-chain attacks
description: "Audit workflows and package pipelines for script injection, pull_request_target abuse, cache poisoning, secrets leakage, dependency confusion, and self-hosted runner compromise."
category: web
triggers: ["github actions", "ci/cd", "cicd", "workflow", "pull_request_target", "cache poisoning", "dependency confusion", "supply chain", "self-hosted runner", "artifact injection"]
tools: ["python3"]
optional_tools: ["python3", "git", "gh"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, gap-web-service-worker]
references: [skill:web-category-overview, skill:gap-web-service-worker]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# CI/CD, GitHub Actions, and software supply-chain attacks

Use for repository/workflow challenges where the goal is secret access,
artifact tampering, or runner compromise within authorized scope.

## Workflow

1. **Map trust boundaries**: triggers (`pull_request`, `pull_request_target`,
   `workflow_run`, `issue_comment`), permissions, checkout ref, secret usage,
   artifacts, caches, Docker layers, package registries, and self-hosted
   runners.
2. **Find injection points**: untrusted event fields (`github.event.*.title`,
   branch names, PR body, commit messages, issue comments) interpolated into
   `run:` scripts; expression injection in actions/inputs; path traversal in
   artifact upload/download; zip/tar extraction.
3. **Privilege escalation**: `pull_request_target` checking out attacker code,
   poisoned cache keys shared with privileged branch, artifact handoff from
   untrusted workflow, `GITHUB_TOKEN` permission/write scope, OIDC role
   trust-policy confusion, runner registration or self-hosted persistence.
4. **Package supply chain**: dependency confusion/typosquatting, lockfile/
   install-script execution, registry scope confusion, publish token leakage,
   maintainer compromise simulation in lab.
5. **Prove impact** without exfiltrating real secrets: use a harmless marker or
   challenge-provided token, capture logs/artifacts showing execution or secret
   access, and record the workflow run URL/evidence.

## Guardrails

Only test repositories/workflows in scope; do not attack public third-party
runners or publish malicious packages outside authorized lab registries.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import shutil

optional = ["python3", "git", "gh"]
print("stage_workflow_ready:", __import__("hashlib").sha256(b"web-cicd-actions-supply-chain").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
