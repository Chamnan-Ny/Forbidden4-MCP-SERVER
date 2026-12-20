---
id: web-password-reset-mfa-bypass
name: Password reset, remember-me, and MFA bypass logic
description: "Test authentication flows for reset-token weakness, host-header poisoning, step skipping, response tampering, remember-me flaws, and bounded OTP brute-force in an authorized target."
category: web
triggers: ["password reset", "forgot password", "reset token", "mfa bypass", "2fa bypass", "two-factor bypass", "otp brute force", "remember me cookie", "authentication bypass", "account takeover"]
tools: ["python3"]
optional_tools: ["python3", "curl", "burp", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 90
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, challenge-reset-forgotten-password-bypass-fd5104]
references: [skill:web-category-overview, skill:challenge-reset-forgotten-password-bypass-fd5104]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://portswigger.net/web-security/authentication/other-mechanisms"
source_license: "Reference-documentation"
---
# Password reset, remember-me, and MFA bypass logic

Use on an authorized target with a test account. Keep brute-force and lockout tests bounded.

## Workflow

1. **Map the auth state machine.** Enumerate login, forgot-password, reset, verify-code, remember-me, change-password, SSO callback, and logout endpoints. Record session cookies and tokens before/after each step and check whether step 2 can be skipped by directly requesting a post-login page.
2. **Reset-token flaws.** Check token entropy and predictability (user/timestamp/hash-derived), expiry, single-use enforcement, whether changing the email/user parameter resets another account, token leakage in Referer or logs, and whether the token is revalidated on submit. Test password-reset poisoning through `Host`, `X-Forwarded-Host`, `X-Forwarded-For`, and middleware URL generation with a controlled callback.
3. **MFA logic.** Test whether the second step is enforced server-side, whether the account is identified by the first-step session or attacker-controlled username, response tampering, code reuse/expiry, rate limiting/lockout, code in URL/hidden fields, and weak OTP generation. Keep any brute-force to a small bounded proof in the lab.
4. **Remember-me and sessions.** Decode persistent cookies, test permanent session fixation, password-change invalidation, concurrent sessions, and weak HMAC/encryption or guessable token structure. Also check password-reset link reuse after password change.
5. **Prove takeover.** Log in as the controlled victim account and capture the exact request sequence proving the bypass. Save redacted requests, token structure hints, and the minimal remediation (server-side state binding, high-entropy single-use tokens, rate limits, canonical host allowlist).

## Guardrails

Do not run unbounded credential brute force or lock out real accounts. Use lab users and stop at proof.

## Research basis

- Primary reference: https://portswigger.net/web-security/authentication and https://portswigger.net/web-security/host-header/exploiting/password-reset-poisoning
- Secondary reference: https://owasp.org/www-project-web-security-testing-guide/ (Authentication testing)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe target readiness probe

```python
import shutil
from urllib.parse import urlparse

target = "{target}".strip()
parsed = urlparse(target if "://" in target else "http://" + target)
print("target:", parsed.scheme, parsed.netloc)
print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl", "ffuf"]})
print("auth_probe_paths:", ["/login", "/forgot-password", "/reset-password", "/mfa", "/verify", "/account", "/logout"])
print("headers_to_try:", ["Host", "X-Forwarded-Host", "X-Forwarded-For", "Forwarded"])
```
