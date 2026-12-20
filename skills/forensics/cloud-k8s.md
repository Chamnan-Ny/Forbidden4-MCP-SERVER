---
id: gap-forensics-cloud-k8s
name: Cloud and Kubernetes logs
description: Scan CloudTrail, Azure, Docker, and Kubernetes logs for secrets and flag access.
category: forensics
triggers: [cloudtrail, azure, kubernetes, docker, cloud logs]
tools: [strings, grep, docker]
artifacts: [.json, .log, .tar, .gz]
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-downgrade-92ba4a]
references: [skill:forensics-category-overview, skill:challenge-downgrade-92ba4a]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Cloud / Kubernetes

## Steps

### 1. Scan JSON/log artifacts

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aiE 'flag|secret|AccessKey|password|kubectl|docker|cloudtrail' | head -120
grep -aoE 'flag\{[^}]+\}' "{attachment}" 2>/dev/null | head -20
```

### 2. Inspect container images if present

```bash
docker image inspect "$(basename "{attachment}")" 2>/dev/null | head -40 || true
strings -a "{attachment}" | grep -aiE 'ENV|SECRET|TOKEN|KUBECONFIG' | head -60
```

## Expected

A cloud secret, Kubernetes token, container env var, or the flag.
