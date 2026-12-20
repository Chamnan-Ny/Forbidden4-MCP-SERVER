---
id: web-auth-chain-jwt-oauth-saml
name: Auth chains: JWT, OAuth/OIDC, SAML, and session bypass
description: "Model authentication as a state machine and test JWT confusion, OAuth redirect/device-code/PKCE flaws, SAML wrapping, session fixation, MFA bypass, and token replay."
category: web
triggers: ["jwt", "oauth", "oidc", "saml", "auth bypass", "login bypass", "mfa bypass", "session fixation", "sso", "token confusion"]
tools: ["python3"]
optional_tools: ["curl", "python3", "jwt_tool", "burp", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 90
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, gap-web-oauth-device]
references: [skill:web-category-overview, skill:gap-web-oauth-device]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/DsokeyyV/web-vuln-skills"
source_license: "MIT"
---
# Auth chains: JWT, OAuth/OIDC, SAML, and session bypass

Use for authenticated web/API challenges where the goal is identity or role
escalation across several requests.

## Workflow

1. **Map the identity pipeline**: login, OAuth authorize/token endpoints,
   redirect_uri/state/PKCE handling, JWT/JWS/JWE verification, SAML assertion
   parsing, session cookie flags, CSRF, 2FA/OTP step, and logout/refresh.
2. **JWT/JWS checks**: decode header/claims; test alg confusion (RS256->HS256
   using leaked public key, alg=none only if verifier truly accepts), `kid`
   path/SQL/JWK injection, `jku`/x5u host control, weak HMAC secret, missing
   exp/aud/iss checks, claim type juggling, nested JWTs, and key confusion.
3. **OAuth/OIDC checks**: redirect_uri parsing (open redirect, path/array
   confusion), code interception/replay, missing state/CSRF, PKCE downgrade,
   mix-up between providers, scope elevation, device-code phishing flow,
   implicit/hybrid leak, and token replay across clients.
4. **SAML checks**: XML parser differentials, signature wrapping/comment
   splitting, canonicalization, XSW attacks, certificate confusion, replay,
   and unsigned assertion paths (test only against authorized target).
5. **Session/MFA**: fixation, cookie path/domain scoping, session adoption,
   OTP brute/reuse/race (respect rate limits), reset token leakage, remember-me
   token forgery, and reset/MFA logic skipping.
6. **Build a clean exploit sequence** with a reusable session; verify with an
   authenticated response showing the elevated role/flag.

## Guardrails

Start with two test accounts when possible; avoid locking accounts. Confirm
each bypass with a fresh request sequence and captures.

## Research basis

- Source lead: https://github.com/DsokeyyV/web-vuln-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Scope check

```python
import shutil

target = "{target}"
optional = ["curl", "python3", "jwt_tool", "burp", "ffuf"]
print("target:", target)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
