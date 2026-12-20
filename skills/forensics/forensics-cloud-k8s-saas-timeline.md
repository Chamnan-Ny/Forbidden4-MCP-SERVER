---
id: forensics-cloud-k8s-saas-timeline
name: Cloud, Kubernetes, and SaaS incident timeline fusion
description: "Normalize CloudTrail/Activity/GCP logs, Kubernetes audit events, and O365/GWS/SaaS telemetry into an evidence-linked incident timeline."
category: forensics
triggers: ["cloudtrail", "cloud forensics", "kubernetes audit", "azure activity", "gcp audit", "office365", "saas logs", "k8s audit", "incident timeline", "iam logs"]
tools: ["python3"]
optional_tools: ["python3", "jq", "zeek", "kubectl", "aws", "az", "gcloud"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, gap-forensics-cloud-iam]
references: [skill:forensics-category-overview, skill:gap-forensics-cloud-iam]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/mukul975/Anthropic-Cybersecurity-Skills"
source_license: "Apache-2.0"
---
# Cloud, Kubernetes, and SaaS incident timeline fusion

Use for exported cloud audit logs, Kubernetes audit logs, O365/GWS/Okta/Slack
exports, or mixed incident bundles. Build a timeline with principal/resource
context, not just a substring search.

## Workflow

1. **Normalize schema**: extract timestamp (UTC), source, actor/principal,
   source IP/UA, action, resource, target namespace/account, result/status, and
   raw reference. Keep source-specific fields in metadata.
2. **Cloud control-plane**: identify initial access (access key/role/session),
   privilege escalation (`CreatePolicyVersion`, `AttachRolePolicy`, `PassRole`,
   role chaining), resource creation/persistence, credential access/secret
   reads, and exfiltration flows. Correlate identity with host/container logs.
3. **Kubernetes audit**: map verbs/resources (privileged pods, hostPath,
   daemonset, token/secret reads, exec, port-forward, impersonation, RBAC
   changes) and process context; reconstruct pod/node/namespace lineage.
4. **SaaS/identity**: OAuth consent/token replay, mailbox rule/forwarding,
   file-sharing changes, MFA changes, SaaS admin actions; cross-link with IdP
   sign-in logs and device/user agents.
5. **Timeline reasoning**: sort UTC, handle clock skew explicitly, identify
   attack stages and causal edges, and highlight evidence gaps. Recover related
   deleted/changed records from exports or backups where possible.
6. **Produce**: an incident timeline + entity graph + verification hashes; cite
   raw event indices/IDs.

## Guardrails

Redact live credentials/tokens. Do not confuse a management action with
malicious activity without baseline/role context; mark uncertainty explicitly.

## Research basis

- Source lead: https://github.com/mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["cloudtrail", "eventname", "activity", "audit", "kubernetes", "verb", "principal", "useridentity", "operationname", "json"]
optional = ["python3", "jq", "zeek", "kubectl", "aws", "az", "gcloud"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
