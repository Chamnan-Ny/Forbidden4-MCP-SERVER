---
id: ad-sccm-gpo-adidns-trust-abuse
name: SCCM, GPO, ADIDNS, and trust abuse in AD
description: "Assess SCCM site-system takeover, GPO/ADIDNS abuse, trust relationships, SID history, and privilege escalation paths across AD forests."
category: active-directory
triggers: ["sccm", "gpo", "adidns", "dnsadmins", "sid history", "forest trust", "site system", "management point", "sccm takeover", "domain trust"]
tools: ["python3"]
optional_tools: ["bloodhound", "impacket", "sccmhunter", "powerview", "certipy", "python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 86
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [active-directory-category-overview, gap-active-directory-gpo-trust]
references: [skill:active-directory-category-overview, skill:gap-active-directory-gpo-trust]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# SCCM, GPO, ADIDNS, and trust abuse in AD

Use when domain enumeration shows configuration-management, DNS, or trust
permissions that bypass direct privilege hunting.

## Workflow

1. **SCCM**: find site server/management points/distribution points, relay
   permissions (Network Access Account, client push, site-system roles, PXE),
   administrative users/roles, collections/deployments, and scripts; chain
   takeover to capture credentials/deploy payload on managed hosts in lab.
2. **GPO**: enumerate GPO ownership/edit rights, links to privileged OUs,
   preference item credentials, startup/logon scripts, Restricted Groups,
   scheduled tasks, and security settings; modify only in authorized lab and
   trigger policy refresh on a scoped test host.
3. **ADIDNS**: check permissions to create/modify DNS records (including
   wildcard `*`), DNSAdmins/service rights, and DNS server config; demonstrate
   a controlled resolution hijack in lab and record evidence.
4. **Trusts/SID history**: map forest/domain/external trusts, SID filtering,
   trust keys, resource SID history, and cross-domain group/ACL paths; show
   which identities can cross and why.
5. **Verify** resulting privilege with minimal access/identity evidence; map
   each hop to exact object ACLs/roles and note cleanup steps.

## Guardrails

Limit changes to the authorized lab, snapshot before modifying SCCM/GPO/DNS,
and avoid persistence on real user endpoints.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["bloodhound", "impacket", "sccmhunter", "powerview", "certipy", "python3"]
print("stage_workflow_ready:", hashlib.sha256(b"ad-sccm-gpo-adidns-trust-abuse").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
