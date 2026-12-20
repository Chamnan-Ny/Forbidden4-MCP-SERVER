---
id: challenge-web-vhost-enumeration-e01ebf
name: web vhost enumeration
description: If we found a vhost, add that ip&domain to the hosts file depending on your attack machine. Linux: /etc/hosts Windows: C:\Windows\System32\drivers\etc\hosts
category: pwn
triggers: [web vhost enumeration, general, unknown, web, vhost, enumeration]
tools: [ffuf, file, openssl]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-67dd9ab146dc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# web vhost enumeration

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-67dd9ab146dc.json` (`TECH-F246D05A971F4DE7`)
**Source validation:** `imported`

## When to use

- web vhost enumeration
- general
- Unknown

## Steps

### 1. Related Domains

If we find the vhosts, we can try to search moreover with keywords. For instance, assume we found “sub” domain.

```bash
sub-api.example.com
sub-dev.example.com
sub-prod.example.com
sub-mail.example.com
sub-email.example.com

api-sub.example.com
dev-sub.example.com
prod-sub.example.com
mail-sub.example.com
email-sub.example.com
```

### 2. SAN (Subject Alternative Name) in the Certificate

SAN is an extension to X.509 that allows various values to be associated with a security certificate using a subjectAltName field. We can also check it for finding subdomains. Replace "example.com" with your target domain.

```bash
openssl s_client -connect example.com:443 < /dev/null | openssl x509 -noout -text | grep -C3 -i dns
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
