---
id: ad-entra-id-prt-graph-token-abuse
name: Entra ID PRT, token acquisition, and Graph API abuse
description: "Analyze Entra ID device registration, Primary Refresh Tokens, refresh-token/PRT cookie flows, Graph API permissions, and service-principal/consent abuse in authorized hybrid-cloud labs."
category: active-directory
triggers: ["entra id", "entra", "primary refresh token", "prt", "graph api", "device join", "azure ad token", "conditional access", "service principal", "oauth token"]
tools: ["python3"]
optional_tools: ["python3", "curl", "roadtools", "roadrecon", "aadinternals", "graph", "msal"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 90
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [active-directory-category-overview, gap-active-directory-entra]
references: [skill:active-directory-category-overview, skill:gap-active-directory-entra]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://learn.microsoft.com/en-us/entra/identity/devices/concept-primary-refresh-token"
source_license: "Reference-documentation"
---
# Entra ID PRT, token acquisition, and Graph API abuse

Use only against an authorized Entra ID lab tenant or exported artifacts from a challenge.

## Workflow

1. **Map tenant and device state.** Enumerate tenant ID, verified domains, users/groups, devices (join type, compliance, MDM/Intune), service principals/app registrations, and Conditional Access policies. Check whether the target device is Entra joined or hybrid joined and which users have PRTs.
2. **Understand token types and flows.** Entra issues access tokens (audience-scoped), refresh tokens, ID tokens, and a Primary Refresh Token (PRT) for joined devices. PRT is protected by device key/TPM and used with an ARP (aggregated refresh token) or PRT cookie (`x-ms-RefreshTokenCredential`) at `/common/oauth2/v2.0/token` to obtain tokens for Graph/other resources. Device certificate/key material and user context are required.
3. **Analyze/extract tokens from artifacts.** Decode JWT claims (`aud`, `tid`, `oid`, `scp`, `roles`, `amr`, `deviceid`, `azp`, `wids`) and inspect refresh/PRT material from memory, browser cookies, WAM/DPAPI-protected stores, or lab exports. Use RoadTools/AADInternals/msal only in the lab to request tokens and enumerate Graph.
4. **Abuse Graph permissions and consent.** Enumerate directory roles, app role assignments, delegated/application Graph permissions, OAuth2 grants, and service-principal credentials. Look for `Application.ReadWrite.All`, `RoleManagement.ReadWrite.Directory`, `Mail.ReadWrite`, `Directory.ReadWrite.All`, or user-consentable scopes; use acquired tokens to read/modify authorized lab objects and prove impact.
5. **Verify and document.** Call `https://graph.microsoft.com/v1.0/me` or the relevant resource, prove access to the challenge target, and record tenant/object IDs, token audience/scopes, device join state, and request/response evidence. Redact tokens in reports.

## Guardrails

Do not use real-user tokens or third-party tenants. Keep Graph writes minimal and reversible inside the lab.

## Research basis

- Primary reference: https://learn.microsoft.com/en-us/entra/identity/devices/concept-primary-refresh-token
- Secondary reference: https://learn.microsoft.com/en-us/graph/auth/ and https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-auth-code-flow
- Original workflow synthesis; no third-party code or extended text copied.

## Safe readiness probe

```python
import base64, json, shutil

print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl", "roadrecon", "roadtx"]})
print("graph_endpoints:", ["https://graph.microsoft.com/v1.0/me", "https://graph.microsoft.com/v1.0/applications", "https://graph.microsoft.com/v1.0/servicePrincipals", "https://graph.microsoft.com/v1.0/deviceLocalCredentials"])
print("jwt_claims_to_inspect:", ["aud", "tid", "oid", "scp", "roles", "amr", "deviceid", "azp"])
print("evidence: tenant, device join, token audience/scopes, graph response")
```
