---
id: forensics-cloud-incident-response
name: Cloud incident response across AWS, Azure, and GCP
description: "Investigate compromised cloud identities and resources using native audit logs, snapshot/containment workflows, and identity-first evidence."
category: forensics
triggers: ["cloud incident response", "aws incident", "azure incident", "gcp incident", "cloudtrail", "guardduty", "entra signin", "cloud audit", "cloud compromise"]
tools: ["python3"]
optional_tools: ["aws", "az", "gcloud", "python3", "jq"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, gap-forensics-cloud-iam]
references: [skill:forensics-category-overview, skill:gap-forensics-cloud-iam]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# Cloud incident response across AWS, Azure, and GCP

Use for cloud control-plane compromises, leaked keys/tokens, or cloud forensic
exports. Establish identity and blast radius before containment.

## Workflow

1. **Triage the identity/session**: resolve access key/session/service principal
   /user to owner, creation time, policies, MFA, last use, and whether still
   active; collect source IP/user-agent/session name. Preserve logs before any
   cleanup.
2. **AWS path**: CloudTrail (`LookupEvents` and org trail), GuardDuty/Security
   Hub, VPC flow, S3 access logs, Config; look for `CreateAccessKey`,
   `AssumeRole`, policy/trust changes, role chaining, console logins, snapshot/
   bucket exposure, exfil, and persistence roles/lambdas.
3. **Azure/Entra path**: Activity Logs, Entra sign-in/audit, unified audit log,
   managed identity, service principal credential adds, OAuth consent grants,
   role assignments, conditional-access gaps; correlate with mail rules and
   device/PRT token activity.
4. **GCP path**: Admin Activity/Data Access logs, Cloud Audit, service account
   key creation, IAM policy changes, impersonation, workload identity, storage
   access; resolve caller and project boundary.
5. **Containment/recovery**: isolate identities/resources, revoke sessions/keys,
   rotate secrets, preserve forensic copies/snapshots, document evidence chain
   and validation.

## Evidence

Save normalized event IDs/timestamps, principal/resource graph, identity-to-
action mapping, and whether each indicator is confirmed by a second source.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["cloudtrail", "eventname", "accesskey", "role", "guardduty", "signin", "activitylogs", "operationname", "auditlog", "serviceaccount", "principal"]
optional = ["aws", "az", "gcloud", "python3", "jq"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
