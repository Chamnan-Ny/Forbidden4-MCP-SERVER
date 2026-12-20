---
id: web-oauth-pkce-mixup-redirect
name: OAuth 2.0 redirect, PKCE downgrade, and mix-up chains
description: "Map OAuth/OIDC flows, test redirect_uri normalization and PKCE downgrade, then probe authorization-code mix-up and account-linking flaws on an authorized target."
category: web
triggers: ['oauth redirect', 'oauth pkce downgrade', 'oidc mix-up', 'redirect_uri bypass', 'account linking', 'authorization code replay', 'state parameter missing']
tools: ["python3", "curl"]
optional_tools: ["python3", "curl", "burp", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 92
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
source_url: "https://portswigger.net/web-security/oauth"
source_license: "Reference-documentation"
---
# OAuth 2.0 redirect, PKCE downgrade, and mix-up chains

Use against an authorized OAuth/OIDC client or lab identity provider.

## Workflow

1. **Record the flow.** Capture `/authorize`, callback, token, refresh, and logout requests for authorization-code, implicit, hybrid, device, and PKCE flows. Record `client_id`, `redirect_uri`, `scope`, `state`, `nonce`, `code_challenge`, and every cookie involved.
2. **Audit redirect_uri parsing.** Test exact-match bypasses with path traversal, userinfo, fragment, default ports, duplicate parameters, extra path segments, backslash normalization, and open redirectors on an allow-listed callback. Use a controlled test account and callback you own.
3. **Test PKCE and state handling.** Check whether `code_challenge_method=plain` is accepted, whether PKCE can be omitted or downgraded, whether `state`/`nonce` are verified, and whether authorization codes can be replayed, bound to another client, or exchanged from a different redirect_uri.
4. **Probe mix-up and account linking.** With two lab issuers/clients, check whether the client chooses the token endpoint by request parameter rather than configuration, whether unverified email/issuer claims link to an existing local account, and whether access tokens can be swapped between audiences.
5. **Prove impact safely.** Demonstrate a single controlled callback or account takeover in the lab, then document requests, response differences, issuer/audience checks, and exact remediation.

## Guardrails

Only use test accounts and callbacks you control. Never replay live user tokens or target third-party identity providers.

## Research basis

- Primary reference: https://portswigger.net/web-security/oauth
- Standards reference: https://datatracker.ietf.org/doc/html/rfc9700
- OWASP guidance: https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html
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
