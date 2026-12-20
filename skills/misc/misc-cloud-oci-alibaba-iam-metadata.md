---
id: misc-cloud-oci-alibaba-iam-metadata
name: Oracle Cloud (OCI) and Alibaba Cloud IAM/metadata attacks
description: "Enumerate Oracle Cloud OCI and Alibaba Cloud RAM/ECS identities, instance metadata, policies, STS tokens, and object storage permissions; test privilege escalation, SSRF metadata theft, and cross-tenant exposure in authorized labs."
category: misc
triggers: ["oracle cloud", "oci", "alibaba cloud", "aliyun", "ram policy", "ecs metadata", "instance principal", "sts token", "oss bucket"]
tools: ["python3"]
optional_tools: ["python3", "oci", "aliyun", "curl", "jq"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, misc-cloud-aws-iam-sts-enumeration]
references: [skill:misc-category-overview, skill:misc-cloud-aws-iam-sts-enumeration]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://docs.oracle.com/en-us/iaas/Content/home.htm"
source_license: "Reference-documentation"
---
# Oracle Cloud (OCI) and Alibaba Cloud IAM/metadata attacks

Use only against authorized OCI/Alibaba lab tenancy/instances or exported artifacts.

## Workflow

1. **Discover credentials and identity.** Check for OCI config/API key (`~/.oci/config`), instance principal metadata (`http://169.254.169.254/opc/v2/instance/`, `identity`, `instancePrincipal`), Alibaba ECS metadata (`http://100.100.100.200/latest/meta-data/`, RAM role credentials), environment variables, CI secrets, and Terraform state. Query current user/role/account/region.
2. **Enumerate policies and resources.** OCI: compartments, IAM policies/statements (`allow group ... to manage ... in compartment`), dynamic groups, instance/object/block storage, Vault, Functions, and API keys. Alibaba: RAM users/roles/policies/STS, ECS instances, OSS buckets/ACLs, Function Compute, KMS, and Resource Access Management boundaries.
3. **Map escalation paths.** Look for `manage all-resources`, `use instance-principals`, `Allow anyone to ...`, overly broad OSS bucket ACLs/policies, `sts:AssumeRole` trust, `ram:PassRole`, serverless roles, and metadata endpoints reachable via SSRF/container/workload. Test `AssumeRole`/credential vending only with controlled accounts.
4. **Use metadata/SSRF in lab.** From a compromised compute resource, fetch instance principal/RAM role credentials and call the target API to read a controlled object/secret. Compare semantics: OCI instance principals use signed requests (`opc-request-id`/region); Alibaba metadata role returns STS token with expiration.
5. **Verify.** Prove unauthorized read/action on a lab resource and record account/tenancy, principal/policy statement, metadata URL/headers, token scope, and API response. Redact credentials; do not query real third-party metadata endpoints.

## Research basis

- Primary reference: https://docs.oracle.com/en-us/iaas/Content/home.htm (OCI IAM/instance principal docs)
- Secondary reference: https://www.alibabacloud.com/help/en/ram and https://www.alibabacloud.com/help/en/ecs/user-guide/instance-metadata
- Original workflow synthesis; no third-party code or extended text copied.

## Safe readiness probe

```python
import shutil

print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "oci", "aliyun", "curl", "jq"]})
print("oci_metadata_endpoints:", ["/opc/v2/instance/", "/opc/v2/identity/cert.pem", "/opc/v2/identity/key.pem"])
print("alibaba_metadata_endpoints:", ["/latest/meta-data/", "/latest/meta-data/ram/security-credentials/"])
print("evidence: tenancy/account, principal, policy statement, metadata response, API action result")
```
