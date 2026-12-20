---
id: misc-gcp-iam-metadata-workload-identity
name: GCP IAM, metadata server, and Workload Identity attacks
description: "Enumerate GCP IAM bindings, service accounts, metadata tokens, workload identity federation, and permission chains; abuse metadata-SSRF, impersonation, and token creation in authorized labs."
category: misc
triggers: ["gcp", "google cloud", "gcloud", "workload identity", "service account", "iam policy", "metadata server", "cloud run", "cloud functions", "gcs bucket", "org policy"]
tools: ["python3"]
optional_tools: ["python3", "gcloud", "curl", "jq", "gsutil"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 89
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, challenge-ctfd-target-report-follow-the-identity-0a09e3]
references: [skill:misc-category-overview, skill:challenge-ctfd-target-report-follow-the-identity-0a09e3]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://cloud.google.com/iam/docs/overview"
source_license: "Reference-documentation"
---
# GCP IAM, metadata server, and Workload Identity attacks

Use only in an authorized GCP lab/CTF project or exported cloud artifacts.

## Workflow

1. **Establish identity and project scope.** Check `gcloud auth list`, active config/project, service-account metadata from `http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token` (header `Metadata-Flavor: Google`), scopes, and accessible projects/folders. In CTF artifacts, look for exported service-account JSON keys, `.boto`, gcloud credentials, Terraform state, or CI config.
2. **Enumerate IAM and resources.** List IAM policy bindings (`gcloud projects get-iam-policy <project> --format=json`), service accounts and keys, bucket ACLs/IAM, Cloud Functions/Run/App Engine, Compute instances, Artifact Registry, Secret Manager, and org policies. Look for `allUsers`/`allAuthenticatedUsers`, primitive roles (`roles/owner`, `roles/editor`), and risky predefined permissions.
3. **Map privilege escalation and lateral movement.** Check `setIamPolicy`, `iam.serviceAccounts.actAs`, `iam.serviceAccounts.getAccessToken`, `iam.serviceAccounts.signJwt`, `iam.serviceAccountKeys.create`, `iam.serviceAccounts.implicitDelegation`, Secrets access, and `resourcemanager.projectIamAdmin`. Build a shortest path from the controlled identity to a target role/secret.
4. **Use metadata/identity tokens.** In SSRF/container challenges, reach the metadata server through the web app or pod and request service-account tokens; check whether metadata concealment/headers are enforced. For Workload Identity Federation, inspect pool/provider trust, attribute mappings, and token exchange; forge only within lab constraints.
5. **Verify.** Call a Google API with the acquired token (e.g., `https://www.googleapis.com/oauth2/v3/tokeninfo` or target resource) or read the protected secret/bucket object. Record project ID, principal, role bindings, token audience/scope, and exact API evidence; redact secrets.

## Guardrails

Only access objects/projects in scope. Do not query real third-party metadata services or exfiltrate real user data.

## Research basis

- Primary reference: https://cloud.google.com/iam/docs/overview and https://cloud.google.com/compute/docs/metadata/overview
- Secondary reference: https://cloud.google.com/iam/docs/workload-identity-federation
- Original workflow synthesis; no third-party code or extended text copied.

## Safe readiness probe

```python
import shutil

print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "gcloud", "curl", "jq", "gsutil"]})
print("metadata_urls:", [
    "http://metadata.google.internal/computeMetadata/v1/project/project-id",
    "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token",
])
print("dangerous_permissions:", ["iam.serviceAccounts.getAccessToken", "iam.serviceAccounts.actAs", "iam.serviceAccountKeys.create", "iam.serviceAccounts.implicitDelegation", "resourcemanager.projectIamAdmin"])
print("evidence: project, principal, role binding, token audience/scope, resource response")
```
