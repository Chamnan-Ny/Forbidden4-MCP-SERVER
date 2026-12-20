---
id: ctf-web-oauth-saml-infrastructure-auth-attacks-base64-decode-leniency-and-parameter-override-for-signature-bypass-bctf-2016
name: CTF Web - OAuth, SAML & Infrastructure Auth Attacks - Base64 Decode Leniency and Parameter Override for Signature Bypass (BCTF 2016)
description: Server RSA-signs an order string, then parses &-separated parameters. Python's b64decode() silently ignores non-base64 characters. Appending &price=0 after the base64 signature exploits both behaviors:
category: web
triggers: [base64 decode leniency and parameter override for signature , general, web_exploitation, ctf, web, oauth, saml, infrastructure, auth, attacks]
tools: [python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-web-oauth-saml-infrastructure-auth-a-base64-decode-leni
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Web - OAuth, SAML & Infrastructure Auth Attacks - Base64 Decode Leniency and Parameter Override for Signature Bypass (BCTF 2016)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-web-oauth-saml-infrastructure-auth-a-base64-decode-leniency-and-parameter-override-for--158942d.json` (`TECH-DD32E07F8441DC47`)
**Source validation:** `tested`

## When to use

- Base64 Decode Leniency and Parameter Override for Signature Bypass (BCTF 2016)
- general
- web_exploitation

## Steps

### 1. Recognize Base64 Decode Leniency and Parameter Override for Signature Bypass (BCTF 2016)

Server RSA-signs an order string, then parses &-separated parameters. Python's b64decode() silently ignores non-base64 characters. Appending &price=0 after the base64 signature exploits both behaviors:

### 2. Base64 Decode Leniency and Parameter Override for Signature Bypass (BCTF 2016)

Apply the documented base64 decode leniency and parameter override for signature bypass (bctf 2016) technique with challenge-specific parameters and inspect the result.

```python
# Original signed order: "item=widget&price=100"
# Server returns: base64(RSA_sign(order)) as signature

# Attack: append &price=0 after the signature
# b64decode("VALID_SIG_BASE64&price=0") silently ignores "&price=0"
# But the parameter parser sees: item=widget&price=100&price=0
# Last value wins: price=0
```

## Placeholders to review

`VALID_SIG_BASE64`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
