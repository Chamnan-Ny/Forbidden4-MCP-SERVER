---
id: ad-adfs-golden-saml-federation-abuse
name: ADFS, golden SAML, and federation token abuse
description: "Extract/abuse ADFS token-signing material and federation trust configuration to forge SAML tokens and access claims-protected resources in authorized labs."
category: active-directory
triggers: ["adfs", "golden saml", "saml token", "token signing", "federation", "claims", "hybrid identity", "microsoft 365", "sso"]
tools: ["python3"]
optional_tools: ["impacket", "mimikatz", "sharphound", "python3", "openssl"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 87
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [active-directory-category-overview, gap-active-directory-golden-silver]
references: [skill:active-directory-category-overview, skill:gap-active-directory-golden-silver]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/mukul975/Anthropic-Cybersecurity-Skills"
source_license: "Apache-2.0"
---
# ADFS, golden SAML, and federation token abuse

Use for authorized hybrid AD/ADFS labs where compromising federation signing
material yields identity claims across cloud/SaaS applications.

## Workflow

1. **Map federation**: ADFS servers/proxies, farm service account, token-signing
   and encryption certificates, certificate rollover/backup, relying-party
   trusts, claim rules, acceptance/transformation policies, and tenant domains.
2. **Acquire signing material** in lab: extract DKM master key + encrypted
   certificate key, DPAPI/ADFS configuration database, or CA private key if
   already compromised; verify certificate thumbprint/expiry and issuer/trust.
3. **Forge token**: build SAML assertion matching relying-party audience,
   issuer, subject/UPN/immutable ID, attributes/claims, validity window, and
   signature (RSA-SHA256, KeyInfo/cert chain exactness). Test one controlled
   token before broader access.
4. **Access proof**: use forged assertion against the scoped SaaS/ADFS endpoint,
   confirm identity/claims from response; keep token lifetime minimal and do
   not touch unrelated accounts.
5. **Document**: ADFS object path, cert thumbprint, claim mapping, request/
   response proof, and remediation (rotate signing certs, reset DKM, revoke
   sessions).

## Guardrails

Forge tokens only for authorized lab/test tenants; never access real
third-party data or persist tokens in reports. Note that token validity depends
on exact relying-party claim/audience rules.

## Research basis

- Source lead: https://github.com/mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["impacket", "mimikatz", "sharphound", "python3", "openssl"]
print("stage_workflow_ready:", hashlib.sha256(b"ad-adfs-golden-saml-federation-abuse").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
