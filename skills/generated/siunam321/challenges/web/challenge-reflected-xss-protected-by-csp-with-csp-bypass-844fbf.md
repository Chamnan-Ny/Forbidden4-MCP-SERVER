---
id: challenge-reflected-xss-protected-by-csp-with-csp-bypass-844fbf
name: Reflected XSS protected by CSP, with CSP bypass
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS protected by CSP, with CSP bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆
category: web
triggers: [reflected xss protected by csp with csp bypass, xss, unknown, reflected, protected, csp, bypass]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-3d0dd198cca3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reflected XSS protected by CSP, with CSP bypass

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-3d0dd198cca3.json` (`TECH-1221A04A4F437708`)
**Source validation:** `imported`

## When to use

- Reflected XSS protected by CSP, with CSP bypass
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. Burp Suite HTTP history: We can see that the CSP (Content Security Policy) is enabled: Notice that the script-src is set to self, which means only allow JavaScript to be loaded from the same origin as the page itself. However, we also can see there is a report-uri directive, which reflects input into the actual policy. If the site reflects a parameter that we can Documented artifact: Content-Security-Policy: default-src 'self'; object-src 'none';script-src 'self'; style-src 'self'; report-uri /csp-report?token=

### 2. Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. Burp Suite HTTP history: We can see that the CSP (Content Security Policy) is enabled: Notice that the script-src is set to self, which means only allow JavaScript to be loaded from the same origin as the page itself. However, we also can see there is a report-uri directive, which reflects input into the actual policy. If the site reflects a parameter that we can Documented artifact: /?token=<REDACTED_SECRET> 'unsafe-inline'&search=alert(document.domain)

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
