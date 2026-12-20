---
id: challenge-reset-forgotten-password-bypass-fd5104
name: Reset/Forgotten Password Bypass
description: The HTTP referer header may leak the password reset token if it's included in the URL. This can occur when a user clicks on a third-party website link after requesting a password reset. Impact: Potential account takeover via Cross-Site Request Forgery (CSRF) attacks. Exploitation: To check if a password reset token is leaking in the referer header, request a password reset to your email address and click the reset link provided. Do not change your password immediately. Instead, navigate to a third-party website (like Facebook or Twitter) while intercepting the requests using Burp Suite. Inspec
category: web
triggers: [reset forgotten password bypass, path_traversal, unknown, reset, forgotten, password, bypass]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-b33356803394
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reset/Forgotten Password Bypass

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-b33356803394.json` (`TECH-917CB6695C04A10D`)
**Source validation:** `imported`

## When to use

- Reset/Forgotten Password Bypass
- path_traversal
- Unknown

## Steps

### 1. **Password Reset By Manipulating Email Parameter**

Attackers can manipulate the password reset request by adding additional email parameters to divert the reset link. Add attacker email as second parameter using & Add attacker email as second parameter using %20 Add attacker email as second parameter using | Add attacker email as second parameter using cc Add attacker email as second parameter using bcc Add attacker email as second parameter using , Add attacker email as second parameter in json array Mitigation Steps: Properly parse and validat

**Expected:** POST /resetPassword [...] email=victim@email.com&email=attacker@email.com ... POST /resetPassword [...] email=victim@email.com%20email=attacker@email.com ... POST /resetPassword [...] email=victim@email.com|email=attacker@email.com ... POST /resetPassword [...] email="victim@mail.tld%0a%0dcc:attacker@mail.tld" ... POST /resetPassword [...] email="victim@mail.tld%0a%0dbcc:attacker@mail.tld" ... POST /resetPassword [...] email="victim@mail.tld",email="attacker@mail.tld" ... POST /resetPassword [..

### 2. **Changing Email And Password of any User through API Parameters**

Attackers can modify email and password parameters in API requests to change account credentials. Mitigation Steps: Ensure strict parameter validation and authentication checks. Implement robust logging and monitoring to detect and respond to suspicious activities. Reference: Full Account Takeover via API Parameter Manipulation

**Expected:** POST /api/changepass [...] ("form": {"email":"victim@email.tld","password":"12345678"})

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
