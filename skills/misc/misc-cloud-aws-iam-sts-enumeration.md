---
id: misc-cloud-aws-iam-sts-enumeration
name: AWS IAM, STS, and service enumeration chain
description: "Enumerate AWS identities/resources (IAM, EC2, Lambda, S3, STS) and map assume-role/credential privilege-escalation paths within authorized scope."
category: misc
triggers: ["aws", "iam", "sts", "assume role", "lambda", "ec2", "s3", "cloud enumeration", "aws privesc", "credential exposure"]
tools: ["python3"]
optional_tools: ["aws", "python3", "jq"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 86
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, gap-misc-linux-privesc]
references: [skill:misc-category-overview, skill:gap-misc-linux-privesc]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/openrec0n/cloak"
source_license: "Apache-2.0"
---
# AWS IAM, STS, and service enumeration chain

Use in an authorized AWS lab/challenge with credentials or a leaked token.
Establish effective identity before escalating.

## Workflow

1. **Identity baseline**: `sts get-caller-identity`, credential type/source,
   account/partition/region, attached inline/managed policies, groups/roles,
   permission boundaries/SCPs, session tags, and expiry.
2. **Enumerate reachable resources** with minimal read-only calls: IAM
   users/roles/policies/trust, EC2 instances/SGs/ENIs/user-data, Lambda
   functions/code/env/layers, S3 buckets/policies/ACLs/objects, Secrets/SSM/
   KMS, ECS/EKS/ECR, CloudFormation stacks, and organization structure.
3. **Find escalation edges**: `iam:PassRole` + compute creation/reuse,
   `CreatePolicyVersion`/`SetDefaultPolicyVersion`, `Attach*Policy`,
   `PutRolePolicy`, `UpdateAssumeRolePolicy`, self-role trust edits, Lambda
   update/invoke, EC2 user-data/SSM, secrets access, S3 credential leaks,
   cross-account role chains; validate preconditions (trust, resource ARN).
4. **Execute minimum chain** in lab: assume role / obtain new identity, prove
   with caller-identity and target action. Record source credentials by reference,
   not raw secret.
5. **Report** principal graph, policies/trust evidence, and unmet preconditions
   for paths that remain theoretical.

## Guardrails

Use only authorized accounts; avoid destructive changes, data exfil outside the
challenge, or persistence in real environments. Respect region/scope limits.

## Research basis

- Source lead: https://github.com/openrec0n/cloak (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["aws", "python3", "jq"]
print("stage_workflow_ready:", hashlib.sha256(b"misc-cloud-aws-iam-sts-enumeration").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
