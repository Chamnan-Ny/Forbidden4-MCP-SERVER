---
id: ad-modern-adcs-esc-certificate-abuse
name: Modern ADCS ESC chains and certificate abuse
description: "Enumerate and exploit AD CS templates/CAs (ESC1-ESC14), relay/coercion, shadow credentials, golden certificates, and strong-mapping caveats."
category: active-directory
triggers: ["adcs", "certipy", "esc1", "esc8", "certificate template", "certificate authority", "pfx", "golden certificate", "shadow credentials", "pkinit", "msPKI", "ad cs"]
tools: ["python3"]
optional_tools: ["certipy", "rubeus", "bloodhound", "openssl", "impacket", "python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [active-directory-category-overview, gap-active-directory-adcs-esc]
references: [skill:active-directory-category-overview, skill:gap-active-directory-adcs-esc]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# Modern ADCS ESC chains and certificate abuse

Use for authorized AD CS assessment or CTF domains. Certificates are identity:
prove issuance and authentication, not just template lookup.

## Workflow

1. **Enumerate PKI**: CAs, templates, enrollment rights, `pKIExtendedKeyUsage`,
   `msPKI-Certificate-Name-Flag`, `msPKI-Enrollment-Flag`, manager approval,
   authorized signatures, issuance policies, ACLs, and published templates.
2. **Map ESC classes**: ESC1 (enrollee supplies SAN), ESC2 (any purpose),
   ESC3 (enrollment agent), ESC4 (template ACL), ESC6/ESC7 (CA flags/rights),
   ESC8 (HTTP relay/coercion), ESC9/ESC10 (weak mapping), ESC11/ESC13/ESC14
   where applicable; check strong certificate mapping/patch level and KDC
   behavior.
3. **Exploit path**: request/relay a certificate (Certipy/ADCS HTTP or RPC)
   with the minimum necessary rights; convert to PFX; authenticate via PKINIT
   or Schannel/LDAP and obtain a TGT/access. For ESC8, coerce authentication
   with PetitPotam/EFSR/PrinterBug and relay to CA HTTP endpoints.
4. **Other certificate abuse**: shadow credentials (`msDS-KeyCredentialLink`),
   golden certificate from CA private key, certificate-based persistence, and
   cross-forest trust enrollment where authorized.
5. **Verify** with `klist`/LDAP/winrm access proving the target identity.
   Record template flags/ACLs, request ID, certificate serial/hash, and TGT
   evidence; remove test certificates if lab policy requires.

## Guardrails

Never issue certificates with long validity or abuse CA outside the authorized
lab. Document patch level because ESC applicability depends on KDC/CA fixes.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["certipy", "rubeus", "bloodhound", "openssl", "impacket", "python3"]
print("stage_workflow_ready:", hashlib.sha256(b"ad-modern-adcs-esc-certificate-abuse").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
