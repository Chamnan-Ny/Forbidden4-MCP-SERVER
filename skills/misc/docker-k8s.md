---
id: gap-misc-docker-k8s
name: Docker and Kubernetes escape
description: Inspect container configuration, mounts, and service-account tokens for escape paths.
category: misc
triggers: [docker, kubernetes, container, escape, service account]
tools: [docker, strings, grep]
artifacts: [.tar, .json, .yaml, .yml]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-machine-devvortex-8f1a1d]
references: [skill:misc-category-overview, skill:challenge-machine-devvortex-8f1a1d]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Docker / Kubernetes

## Steps

### 1. Inspect container metadata

```bash
strings -a "{attachment}" | grep -aiE 'docker|kubernetes|serviceaccount|token|hostPath|privileged' | head -100
grep -aoE 'flag\{[^}]+\}' "{attachment}" 2>/dev/null | head -20
```

### 2. Inspect an image if present

```bash
docker image inspect "$(basename "{attachment}")" 2>/dev/null | head -60 || true
```

## Expected

A privileged container, mounted host path, service-account token, or flag.
