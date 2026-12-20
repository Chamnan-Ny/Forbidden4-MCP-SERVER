---
id: misc-serverless-ci-oidc-trust-abuse
name: Serverless and CI/CD OIDC trust abuse
description: "Test Lambda/Functions/Workers event injection and execution-role abuse, plus GitHub Actions/GitLab/Jenkins OIDC federation and pipeline supply-chain risks."
category: misc
triggers: ["serverless", "lambda", "cloud functions", "workers", "github actions oidc", "ci/cd oidc", "workflow injection", "build pipeline", "trust policy"]
tools: ["python3"]
optional_tools: ["aws", "gh", "python3", "jq", "git"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 85
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, challenge-walkthrough-e45c42]
references: [skill:misc-category-overview, skill:challenge-walkthrough-e45c42]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# Serverless and CI/CD OIDC trust abuse

Use for authorized cloud/CI pipelines where attacker-controlled events or repo
code cross into a privileged execution role.

## Workflow

1. **Map trigger -> execution role**: event source/body/headers, IAM/service
   account attached to function/worker, env/secrets, VPC/network access, and
   downstream resources.
2. **Serverless event injection**: crafted API Gateway/HTTP/S3/SQS/SNS/EventBridge
   event fields reaching command/shell/query/template sinks; event schema
   confusion; env/logging secrets; function URL auth; layer/dependency hijack.
3. **CI/CD OIDC**: inspect workflow triggers (`pull_request_target`,
   `workflow_run`, branch filters), `permissions`, checkout of untrusted ref,
   expression interpolation into run scripts, artifact/cache sharing, and
   trust policy conditions (repo/branch/audience/subject claim wildcards).
4. **Pipeline chain**: obtain OIDC token from an allowed job -> assume cloud role
   -> read/modify artifact/secret/resource; or poison artifact consumed by a
   privileged workflow. Prove with minimal identity call/action.
5. **Report** exact trigger, payload/event, token claims, trust policy mismatch,
   and fix; distinguish assumptions from demonstrated access.

## Guardrails

Only test repositories/cloud accounts in scope; avoid real secret exfil,
destructive pipeline changes, or modifying others' workflows.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["aws", "gh", "python3", "jq", "git"]
print("stage_workflow_ready:", hashlib.sha256(b"misc-serverless-ci-oidc-trust-abuse").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
