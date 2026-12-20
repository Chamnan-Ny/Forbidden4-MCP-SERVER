---
id: osint-infrastructure-fingerprint-correlation
name: Infrastructure fingerprints and passive DNS pivots
description: "Correlate domains, IPs, certificates, ASN/BGP, favicon/JA3/JARM, DNS history, and hosting data into an infrastructure attribution graph."
category: osint
triggers: ["passive dns", "certificate transparency", "crt.sh", "shodan", "censys", "favicon hash", "ja3", "jarm", "bgp", "asn", "rdap", "whois", "subdomain enumeration"]
tools: ["python3"]
optional_tools: ["dig", "whois", "curl", "python3", "shodan", "censys", "openssl"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 85
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [osint-category-overview, gap-osint-domain-reputation]
references: [skill:osint-category-overview, skill:gap-osint-domain-reputation]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/OSINT-Forge-Community/osint-forge-skills"
source_license: "Apache-2.0"
---
# Infrastructure fingerprints and passive DNS pivots

Use when the target is an organization/actor/domain and the flag or next clue
comes from finding related infrastructure, registrations, or historical hosts.

## Workflow

1. **Seed and expand**: start from domains/IPs/emails/certificates; query
   passive DNS, certificate transparency, RDAP/WHOIS, DNS records, ASN/BGP
   prefixes, and reverse DNS. Keep acquisition timestamps and query provenance.
2. **Fingerprint assets**: TLS certificate subject/SAN/issuer/issuance, JA3/
   JA4/JARM where capture exists, favicon hash, HTTP headers/title/favicon,
   HTML/JS bundles, Shodan/Censys metadata, open ports/services.
3. **Pivot carefully**: link by unique certificate serial/key, shared favicon/
   analytics ID/registrant email/ns/asn, infrastructure clustering; distinguish
   shared CDN/cloud hosting from actor-specific overlap.
4. **Timeline/ownership**: map domain creation/expiry changes, certificate
   issuance, IP tenure, hosting changes, and organization ownership/enrichment.
5. **Verify**: require at least two independent signals for attribution; note
   stale/decoy infrastructure and archive sources.

## Evidence

For each pivot record source, timestamp, and reply/artifact hash; export a
graph (nodes: domain/ip/cert/asn/org, edges: resolves_to/issued_by/shares_*).
Redact unrelated third-party PII.

## Research basis

- Source lead: https://github.com/OSINT-Forge-Community/osint-forge-skills (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["dig", "whois", "curl", "python3", "shodan", "censys", "openssl"]
print("stage_workflow_ready:", hashlib.sha256(b"osint-infrastructure-fingerprint-correlation").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
