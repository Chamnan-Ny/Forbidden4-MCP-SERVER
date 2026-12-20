---
id: ad-adcs-esc15-application-policy
name: ADCS ESC15 (EKUwu) application-policy abuse
description: "Identify and exploit schema-version-1 ADCS templates on unpatched CAs that allow requester-supplied Application Policies (ESC15/CVE-2024-49019) to obtain client-auth or enrollment-agent certificates."
category: active-directory
triggers: ["esc15", "ekuwu", "application policy", "cve-2024-49019", "schema version 1", "v1 template", "webserver template", "ms-pki-certificate-application-policy", "certificate request agent"]
tools: ["python3"]
optional_tools: ["python3", "certipy", "certify", "rubeus", "openssl", "impacket"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 90
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [active-directory-category-overview, gap-active-directory-adcs-esc]
references: [skill:active-directory-category-overview, skill:gap-active-directory-adcs-esc]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://learn.microsoft.com/en-us/defender-for-identity/prevent-certificate-enrollment-esc15"
source_license: "Reference-documentation"
---
# ADCS ESC15 (EKUwu) application-policy abuse

Use only in an authorized AD CS lab or CTF domain. Confirm CA patch level before treating ESC15 as exploitable.

## Workflow

1. **Confirm patch state.** ESC15/CVE-2024-49019 affects unpatched CAs prior to the November 2024 security update. Record CA OS/patch level if available; patched CAs do not honor requester-supplied Application Policies in this way.
2. **Find vulnerable templates.** Enumerate certificate templates with `msPKI-Template-Schema-Version = 1`, enroll rights for the controlled principal, and `CT_FLAG_ENROLLEE_SUPPLIES_SUBJECT` (supply subject in request). Default v1 templates such as WebServer are common candidates; cloning upgrades a template to v2 and removes the issue.
3. **Craft the request.** Add the Microsoft Application Policies extension (OID `1.3.6.1.4.1.311.21.10`) to the CSR with a desired policy OID such as Client Authentication (`1.3.6.1.5.5.7.3.2`) or Certificate Request Agent (`1.3.6.1.4.1.311.20.2.1`). Windows prefers Application Policy over EKU when both are present, so a template intended for Server Authentication can yield a client-auth certificate.
4. **Obtain and use the certificate.** Request via Certipy/Certify/ICertRequest or RPC, then authenticate with PKINIT/Schannel using the resulting PFX. For enrollment-agent abuse, request a certificate on behalf of a higher-privileged principal if the template/CA allows it. Verify identity with `klist`, LDAP, or target access.
5. **Evidence.** Save template attributes (schema version, enrollee-supply flag, effective EKUs/application policies), request ID, issued certificate extensions, serial/thumbprint, and the authentication proof. Recommend retiring v1 templates, disabling supply-in-request, and applying the Nov 2024 patch.

## Guardrails

Only request certificates for authorized lab principals; do not issue long-lived or persistence certificates outside scope.

## Research basis

- Primary reference: https://learn.microsoft.com/en-us/defender-for-identity/prevent-certificate-enrollment-esc15
- Secondary reference: https://trustedsec.com/blog/ekuwu-not-just-another-ad-cs-esc and https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-49019
- Original workflow synthesis; no third-party code or extended text copied.

## Safe readiness probe

```python
import shutil

print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "certipy", "certify", "rubeus", "openssl"]})
print("esc15_conditions:", ["CA unpatched before Nov 2024", "schema version == 1", "enrollee supplies subject", "enroll right", "supply Application Policies in CSR"])
print("policy_oids:", ["1.3.6.1.4.1.311.21.10 application policies", "1.3.6.1.5.5.7.3.2 client auth", "1.3.6.1.4.1.311.20.2.1 enrollment agent"])
```
