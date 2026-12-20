---
id: osint-cloud-saas-identity-provider-recon
name: Cloud/SaaS exposure and identity-provider recon
description: "Discover cloud storage, SaaS tenants, and federation/IdP metadata (Entra/Okta/Google) for an authorized organization and identify pre-auth exposure."
category: osint
triggers: ["cloud exposure", "saas exposure", "bucket exposure", "s3 bucket", "gcs", "azure blob", "identity provider", "tenant recon", "okta", "entra tenant", "federation"]
tools: ["python3"]
optional_tools: ["python3", "curl", "dig", "openssl"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 86
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [osint-category-overview, osint-reverse-image-visual]
references: [skill:osint-category-overview, skill:osint-reverse-image-visual]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/elementalsouls/Claude-OSINT"
source_license: "MIT"
---
# Cloud/SaaS exposure and identity-provider recon

Use for authorized external recon of organization-owned cloud storage, SaaS
footprints, and identity-provider/federation endpoints. Passive observation only.

## Workflow

1. **Cloud/storage exposure**: enumerate candidate bucket/container names from
   domains, brands, subsidiaries, and code/config leaks; verify ownership and
   public access permissions with minimal read-only requests. Distinguish
   public read/list/write, authenticated-only, and third-party-hosted assets.
2. **SaaS footprint**: identify tenant domains/subdomains, login portals,
   public app directories, OAuth app metadata, help-center/status pages, and
   exposed integrations; map vendor/tenant ownership without login attacks.
3. **Identity-provider metadata**: query public OIDC discovery, SAML metadata,
   federation DNS/tenant endpoints; fingerprint IdP (Entra/Okta/Google/Auth0),
   tenant IDs, custom domains, MFA/conditional-access indicators visible
   pre-auth, and legacy auth surfaces. Do not attempt credential attacks.
4. **Email/DNS posture**: SPF/DKIM/DMARC, MTA-STS, DNSSEC, dangling CNAMEs/
   subdomain takeover candidates; check spoofability claims against records.
5. **Correlate and rank**: connect tenant/domain/cert/ASN/cloud assets; assign
   ownership confidence and exposure severity; list evidence and safe next
   verification steps.

## Guardrails

Only use public/authorized metadata and non-invasive requests. Never attempt
credential stuffing, password spraying, or bypassing tenant authentication.

## Research basis

- Source lead: https://github.com/elementalsouls/Claude-OSINT (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3", "curl", "dig", "openssl"]
print("stage_workflow_ready:", hashlib.sha256(b"osint-cloud-saas-identity-provider-recon").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
