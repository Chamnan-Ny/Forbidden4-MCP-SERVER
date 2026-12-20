---
id: web-webauthn-fido2-passkeys
name: WebAuthn, FIDO2, and passkey authentication testing
description: "Analyze WebAuthn registration/authentication ceremonies, challenge binding, origin/RP ID checks, attestation and CTAP2 behavior; test passkey flows for logic, session, and credential-handling flaws in authorized targets."
category: web
triggers: ["webauthn", "fido", "fido2", "passkey", "ctap2", "authenticator", "attestation", "rp id", "publickeycredential"]
tools: ["python3"]
optional_tools: ["python3", "curl", "playwright", "chromium", "fido2", "openssl"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 89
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
source_url: "https://www.w3.org/TR/webauthn-3/"
source_license: "Reference-documentation"
---
# WebAuthn, FIDO2, and passkey authentication testing

Use against authorized targets implementing passkeys/WebAuthn.

## Workflow

1. **Map the ceremonies.** Capture `/webauthn/register/options`, `/register/verify`, `/login/options`, `/login/verify` (or library equivalents). Inspect `PublicKeyCredentialCreationOptions` and `RequestOptions`: challenge length/randomness, `rp.id`, `allowedCredentials`, `user.id/name`, `pubKeyCredParams`, `authenticatorSelection`, `attestation`, timeout, and `excludeCredentials`.
2. **Test challenge and binding checks.** Verify the server generates/consumes challenges per session with expiry and rejects replayed or missing challenges. Test origin/RP ID validation, cross-origin iframe/top-level origin confusion, credential ID/user handle binding, signature counter handling, and whether the client passes `userVerification`/`authenticatorAttachment` requirements to verification.
3. **Test registration/login logic.** Try registering a second credential, overwriting a credential ID, using a userHandle for another account, login without user verification when required, mixed HTTP/HTTPS origins, and session fixation before/after WebAuthn login. Inspect cookie/session rotation and account recovery fallbacks.
4. **Analyze attestation and CTAP2.** Decode CBOR attestation objects (`fmt`, `attStmt`, authData, AAGUID, credential public key COSE), check whether attestation trust is actually verified, and test CTAP2 `makeCredential`/`getAssertion` parameter validation (PIN/UV, `rk`, `up`, `uv`, extensions) with a software authenticator/browser.
5. **Verify.** Use Playwright/CDP virtual authenticator or a controlled test key to prove an auth bypass/account takeover in the lab; record exact options/verify requests, CBOR/signature evidence, and the resulting session.

## Research basis

- Primary reference: https://www.w3.org/TR/webauthn-3/
- Secondary reference: https://fidoalliance.org/specs/fido-v2.2-rd-20241002/fido-client-to-authenticator-protocol-v2.2-rd-20241002.html
- Original workflow synthesis; no third-party code or extended text copied.

## Safe target readiness probe

```python
import shutil
from urllib.parse import urlparse

target = "{target}".strip()
parsed = urlparse(target if "://" in target else "https://" + target)
print("target:", parsed.scheme, parsed.netloc)
print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl", "chromium", "openssl"]})
print("ceremony_endpoints_to_find: options, verify, register, login; inspect challenge/rpId/origin/userHandle")
```
