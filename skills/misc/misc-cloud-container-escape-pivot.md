---
id: misc-cloud-container-escape-pivot
name: Cloud IAM and container/Kubernetes escape pivot
description: "Chain cloud identity/metadata access, IAM privilege escalation, container runtime misconfigurations, and Kubernetes RBAC/escape primitives in an authorized environment."
category: misc
triggers: ["cloud security", "iam privesc", "kubernetes escape", "container escape", "docker socket", "metadata service", "eks", "gke", "aks", "privileged pod", "hostpath", "service account"]
tools: ["python3"]
optional_tools: ["python3", "curl", "aws", "az", "gcloud", "kubectl", "docker"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 86
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, challenge-ctfd-target-report-follow-the-identity-0a09e3]
references: [skill:misc-category-overview, skill:challenge-ctfd-target-report-follow-the-identity-0a09e3]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# Cloud IAM and container/Kubernetes escape pivot

Use for authorized cloud/container/Kubernetes labs or challenge environments.
Map identity first, then permissions, then runtime escape.

## Workflow

1. **Identity and metadata**: whoami/current role, env vars, mounted tokens,
   instance metadata (IMDS/Azure IMDS/GCP metadata), cloud config/CLI profiles,
   service account tokens, and attached volumes. Establish read-only identity
   with the provider's caller-identity API where possible.
2. **IAM privilege escalation**: enumerate policies/roles/groups/service
   accounts and look for `iam:PassRole` + compute creation, policy version
   creation/attachment, role trust edits, lambda/code execution, secrets
   manager/SSM/KeyVault/S3/blob reads, and cross-account role chaining.
3. **Kubernetes**: enumerate namespaces, pods, serviceaccounts, RBAC verbs,
   secrets/configmaps, admission policies, and node access. Look for
   privileged pods, hostPath, hostPID/hostNetwork, dangerous capabilities,
   writable serviceaccount tokens, pod creation/exec/patch, and escape through
   runtime sockets or volume mounts.
4. **Container runtime**: check `/proc/1/cgroup`, mounts, capabilities,
   seccomp/apparmor, Docker/containerd sockets, kernel version and exposed
   devices, host filesystem mounts, and privilege escalation paths.
5. **Chain and verify**: each hop must produce a concrete new capability
   (new role/session, file read, pod exec, node shell) with a minimal proof.
   Clean up reversible resources; record scope and timestamps.

## Guardrails

Only test authorized cloud accounts/clusters; do not touch unrelated tenants
or production data. Proof should use read-only or reversible operations.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3", "curl", "aws", "az", "gcloud", "kubectl", "docker"]
print("stage_workflow_ready:", hashlib.sha256(b"misc-cloud-container-escape-pivot").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
