---
id: ad-attack-path-bloodhound-opsec
name: AD attack paths with BloodHound and OPSEC
description: "Collect AD/Entra graph data, compute shortest attack paths, validate edges, plan OPSEC-aware exploitation, and preserve evidence of each hop."
category: active-directory
triggers: ["bloodhound", "sharphound", "azurehound", "attack path", "acl abuse", "enforce path", "dcsync", "kerberoast", "ad lateral movement", "opsec", "edr evasion"]
tools: ["python3"]
optional_tools: ["bloodhound", "sharphound", "azurehound", "impacket", "rubeus", "certipy", "python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 86
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [active-directory-category-overview, gap-active-directory-acl-abuse]
references: [skill:active-directory-category-overview, skill:gap-active-directory-acl-abuse]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/mukul975/Anthropic-Cybersecurity-Skills"
source_license: "Apache-2.0"
---
# AD attack paths with BloodHound and OPSEC

Use when the domain has many users/groups/ACLs and the flag requires reaching
a tier-zero/crown-jewel target through a controlled chain.

## Workflow

1. **Collect graph data** with SharpHound/BloodHound CE (and AzureHound for
   hybrid) using the minimum collection method and authorized credentials;
   include session/local-admin/ACL/trust data.
2. **Query paths**: start from owned principals, find shortest/least-noisy
   paths to Domain Admins/tier-zero/crown-jewel servers; inspect edge types
   (GenericAll/WriteDACL/WriteOwner, ForceChangePassword, AddMember,
   AllowedToDelegate, HasSession/AdminTo, GPO, ADCS, DCSync, trusts).
3. **Validate each edge** with read-only checks/source evidence; mark
   conditional edges (session-dependent, patch-dependent) separately. Do not
   trust stale BloodHound sessions.
4. **Execute OPSEC-aware**: choose credential/ACL/ADC S/delegation primitives,
   avoid noisy account lockouts and broad spraying, respect scope and telemetry;
   for each hop capture command output, ticket/ACL state, and new access.
5. **Chain** to the crown jewel, verify access, and clean up test changes.

## Evidence

Export the path graph, edge evidence, execution transcript, and timestamps.
If a path fails, update/remove that edge and choose the next path rather than
repeating the same failed technique.

## Research basis

- Source lead: https://github.com/mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["bloodhound", "sharphound", "azurehound", "impacket", "rubeus", "certipy", "python3"]
print("stage_workflow_ready:", hashlib.sha256(b"ad-attack-path-bloodhound-opsec").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
