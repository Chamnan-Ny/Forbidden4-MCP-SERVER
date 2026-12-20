---
id: osint-external-attack-surface-mapping
name: External attack-surface mapping from legal identity
description: "Map an organization's domains, subsidiaries, cloud/SaaS tenants, identity providers, certificates, and exposure from its legal identity and authorized scope."
category: osint
triggers: ["attack surface", "external recon", "org attack surface", "asset discovery", "subsidiary", "domain mapping", "bug bounty recon", "osint autopilot"]
tools: ["python3"]
optional_tools: ["python3", "curl", "dig", "whois", "openssl", "amass", "subfinder"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [osint-category-overview, challenge-external-recon-methodology-e41f23]
references: [skill:osint-category-overview, skill:challenge-external-recon-methodology-e41f23]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/elementalsouls/Claude-OSINT"
source_license: "MIT"
---
# External attack-surface mapping from legal identity

Use at the start of an authorized external red-team/bug-bounty/OSINT engagement
or challenge where the target is an organization rather than a single URL.

## Workflow

1. **Define legal identity and scope**: legal name, aliases, subsidiaries,
   brands, countries, time window, allowed domains/cloud/SaaS, excluded assets,
   and collection constraints.
2. **Seed discovery**: domain records/RDAP, certificate transparency, legal
   registries/trademarks, app stores, social accounts, job posts, procurement
   docs, DNS/passive DNS, ASN/IP ranges, cloud/storage buckets, GitHub orgs.
3. **Expand and normalize assets**: roots/subdomains, cloud accounts, SaaS
   tenants, identity providers/federation domains, API hosts, mobile apps,
   email domains/MX/SPF/DMARC, third-party dependencies. Record source and
   timestamp for every node.
4. **Classify exposure**: internet-facing services, auth endpoints, dev/staging,
   storage, secrets/code leaks, forgotten subdomains, acquisition shadow IT.
   Avoid active exploitation at this phase.
5. **Score and monitor**: rank by value/ownership/exploitability; define a
   repeatable re-scan delta set (new/removed/changed) for continuous exposure
   monitoring.

## Evidence

Output a graph/table with asset, type, owner/subsidiary, source, first/last
seen, status, and confidence. Mark unverified associations and never scan out
of scope.

## Research basis

- Source lead: https://github.com/elementalsouls/Claude-OSINT (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3", "curl", "dig", "whois", "openssl", "amass", "subfinder"]
print("stage_workflow_ready:", hashlib.sha256(b"osint-external-attack-surface-mapping").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
