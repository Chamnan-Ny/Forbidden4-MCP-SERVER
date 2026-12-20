---
id: osint-breaches-darkweb-corporate
name: Breach, leak-site, corporate registry, and dark-web evidence
description: "Research leaked credentials, ransomware/paste/Telegram/leak-site mentions, corporate filings, sanctions, and ownership records within legal scope."
category: osint
triggers: ["breach", "leak site", "ransomware leak", "pastebin", "telegram", "dark web", "sanctions", "corporate registry", "sec filing", "procurement", "credential exposure", "domain reputation"]
tools: ["python3"]
optional_tools: ["python3", "curl", "whois"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [osint-category-overview, gap-osint-breach-check]
references: [skill:osint-category-overview, skill:gap-osint-breach-check]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/mukul975/Anthropic-Cybersecurity-Skills"
source_license: "Apache-2.0"
---
# Breach, leak-site, corporate registry, and dark-web evidence

Use for authorized CTF/OSINT investigations involving leaked data, corporate
ownership, or public actor infrastructure. Stay legal and privacy-preserving.

## Workflow

1. **Define identifiers and scope**: company/person/domain/email/wallet/alias,
   jurisdictions, time window, and permitted sources. Never access illegal
   material or buy/use real breach data; use provided challenge corpora,
   public registries, and authorized APIs.
2. **Breach/credential exposure**: check provided or authorized breach
   indexes/paste archives for identifiers, correlate password reuse/domain
   patterns, and map timeline/severity; verify with a second source before
   asserting compromise.
3. **Leak-site/ransomware/Telegram**: parse provided leak-site artifacts,
   screenshots, onion mirrors, channel exports, and victim lists; extract
   victim names, deadlines, wallet addresses, file trees, and contact handles.
4. **Corporate/financial records**: registry filings, officers/directors,
   addresses, subsidiaries, trademarks, sanctions/PEP lists, SEC/regulatory
   disclosures, procurement/tender documents; build ownership/control graph.
5. **Correlate and report**: connect infrastructure, identities, and events
   with source timestamps; redact PII unrelated to the challenge and clearly
   label unverified claims.

## Guardrails

Do not attempt to access Tor/hidden services or purchase data; use provided
captures and public lawful sources. Report only artifacts with provenance.

## Research basis

- Source lead: https://github.com/mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3", "curl", "whois"]
print("stage_workflow_ready:", hashlib.sha256(b"osint-breaches-darkweb-corporate").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
