---
id: misc-eks-gke-aks-managed-k8s-attack
name: Managed Kubernetes (EKS/GKE/AKS) attack paths
description: "Exploit/assess managed Kubernetes from pod foothold to cloud identity via IRSA/Workload Identity, metadata, RBAC, admission, and persistent workloads."
category: misc
triggers: ["eks", "gke", "aks", "managed kubernetes", "irsa", "workload identity", "pod identity", "serviceaccount", "rbac", "clusterrole", "admission controller"]
tools: ["python3"]
optional_tools: ["kubectl", "aws", "az", "gcloud", "python3"]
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
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# Managed Kubernetes (EKS/GKE/AKS) attack paths

Use for authorized managed-cluster labs/challenges where a pod or limited
credential must reach cluster-admin or cloud control-plane access.

## Workflow

1. **Pod identity assessment**: mounted service-account token/audience, env
   vars, cloud metadata/IMDS, IRSA/Workload Identity/Managed Identity bindings,
   projected volumes, pod security context (privileged, hostPath, hostPID,
   capabilities), and accessible namespaces/secrets.
2. **RBAC graph**: enumerate roles/clusterroles/bindings and effective verbs;
   look for escalate/bind/impersonate/persist, wildcard resources, secrets/
   configmap access, daemonsets/deployments creation, pod/exec/logs, subject
   access review, and cross-namespace paths.
3. **Cloud pivot**: use the workload identity to call cloud APIs; enumerate
   attached role permissions, trust relationships, secret/config/parameter
   reads, node role metadata, ECR/Artifact Registry/GCR image pulls, and
   cluster add-on/controller identities.
4. **Cluster/control plane**: check API server anonymous/auth, webhooks/
   admission, aggregated APIs, kubelet/read-only ports, node SSH/SSM, and
   privilege escalation through node access; avoid destructive cluster changes.
5. **Prove access**: show authenticated cloud identity or cluster-admin action
   with minimal read-only call; record pod/namespace/binding evidence.

## Guardrails

Use only the authorized cluster/account; do not modify production workloads,
steal unrelated secrets, or disable logging. Preserve evidence.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["kubectl", "aws", "az", "gcloud", "python3"]
print("stage_workflow_ready:", hashlib.sha256(b"misc-eks-gke-aks-managed-k8s-attack").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
