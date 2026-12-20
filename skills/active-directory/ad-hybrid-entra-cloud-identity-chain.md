---
id: ad-hybrid-entra-cloud-identity-chain
name: Hybrid identity: Entra ID, AD Connect, PRT, and cloud roles
description: "Assess hybrid Active Directory/Microsoft Entra identity paths: AD Connect, PHS/PTA, PRT/token theft, Conditional Access, Azure RBAC, managed identity, Exchange Online, and Intune."
category: active-directory
triggers: ["entra", "azure ad", "ad connect", "hybrid identity", "prt", "conditional access", "azure rbac", "managed identity", "exchange online", "intune", "azurehound", "aadinternals"]
tools: ["python3"]
optional_tools: ["azurehound", "roadtools", "aadinternals", "graphrunner", "certipy", "python3", "az"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [active-directory-category-overview, gap-active-directory-adfs-entra-connect]
references: [skill:active-directory-category-overview, skill:gap-active-directory-adfs-entra-connect]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# Hybrid identity: Entra ID, AD Connect, PRT, and cloud roles

Use in an authorized hybrid AD/Entra lab where on-prem identity can pivot into
Microsoft 365/Azure resources.

## Workflow

1. **Tenant and sync mapping**: tenant ID/domains, federation/SSO settings,
   AD Connect/Cloud Sync server, PHS/PTA/SSO configuration, sync accounts, and
   which on-prem objects sync to Entra roles/apps.
2. **Token paths**: Primary Refresh Token (PRT) theft/abuse, device join
   tokens, refresh/access token capture, OAuth consent/illicit app consent,
   device-code phishing, Conditional Access policy gaps (MFA/device/location),
   and token replay boundaries.
3. **Azure control plane**: enumerate subscriptions/RBAC, managed identities,
   service principals/apps, Automation/Logic Apps/Function app permissions,
   Key Vault access, VM run-command/extension abuse, Storage/Secrets, and
   role-assignment escalation (`Owner`/`User Access Administrator`).
4. **Exchange/Intune**: mailbox delegation/forwarding, Application Access
   Policy, eDiscovery, Intune scripts/device actions, and Entra Connect
   connector account abuse.
5. **Chain and verify**: each hop should yield a validated token/role/access
   (call a read-only identity/resource endpoint and show the result). Keep
   scope to the authorized lab tenant; never touch production tenants.

## Evidence

Record tenant/object IDs, token/role provenance by reference (not raw secret),
request/response proof, and timestamps. Mark unverified consent/token paths as
hypotheses rather than findings.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["azurehound", "roadtools", "aadinternals", "graphrunner", "certipy", "python3", "az"]
print("stage_workflow_ready:", hashlib.sha256(b"ad-hybrid-entra-cloud-identity-chain").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
