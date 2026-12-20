---
id: web-saml-xsw-assertion-confusion
name: SAML XML signature wrapping and assertion confusion
description: "Decode SAMLResponse assertions, inspect XML signature references, and test signature wrapping, namespace confusion, and encrypted assertion handling in an authorized lab."
category: web
triggers: ['saml xsw', 'xml signature wrapping', 'saml assertion', 'saml response', 'saml signature bypass', 'sso bypass', 'xml canonicalization']
tools: ["python3", "curl"]
optional_tools: ["python3", "curl", "burp", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 91
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, web-auth-chain-jwt-oauth-saml]
references: [skill:web-category-overview, skill:web-auth-chain-jwt-oauth-saml]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://portswigger.net/web-security/authentication/single-sign-on"
source_license: "Reference-documentation"
---
# SAML XML signature wrapping and assertion confusion

Use against an authorized SAML service provider in a lab.

## Workflow

1. **Decode and map.** Capture the base64 `SAMLResponse`, decode the XML, and identify `Response`, `Assertion`, `Subject`, `NameID`, `Conditions`, `Audience`, and every `ds:Signature` element. Note which element a signature reference points to via `Reference URI` and transforms.
2. **Inspect validation assumptions.** Check whether signatures are required on the assertion, whether the signed assertion is the same one consumed by the application, whether duplicate IDs are rejected, and whether canonicalization or namespace handling differs between XML parsers.
3. **Test wrapping variants.** In the lab, create signed assertion plus unsigned shadow assertion variants (signed assertion moved into extensions/object, cloned ID, comment/namespace prefix tricks). Verify whether the SP reads the unsigned assertion while validating the signed one.
4. **Check XML parser edges.** Test signature verification with XML comments, XSLT/XXE pre-processing, encrypted assertions, `RelayState` tampering, audience mismatch, and clock-skew condition handling.
5. **Evidence.** Record decoded request/response pairs, XML diff, signature verification outcome, and the authenticated lab session proving impact.

## Guardrails

Never test against a third-party identity provider without written scope. Use your own local SP/IdP and test identities.

## Research basis

- Primary reference: https://portswigger.net/web-security/authentication/single-sign-on
- Standard: https://docs.oasis-open.org/security/saml/v2.0/saml-core-2.0-os.pdf
- OWASP guidance: https://cheatsheetseries.owasp.org/cheatsheets/SAML_Security_Cheat_Sheet.html
- Original workflow synthesis; no third-party code or extended text copied.

## Safe target readiness probe

```python
import shutil
from urllib.parse import urlparse

target = "{target}".strip()
parsed = urlparse(target if "://" in target else "http://" + target)
print("target:", parsed.scheme, parsed.netloc, parsed.path)
print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl"]})
print("scope_check:", "authorized target only; use lab accounts and controlled callbacks")
```
