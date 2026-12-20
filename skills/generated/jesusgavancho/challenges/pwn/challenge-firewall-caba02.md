---
id: challenge-firewall-caba02
name: firewall
description: Allow ufw allow 22 ufw allow 22/tcp ufw allow 80 ufw allow 80/tcp Allow the given ip address access to port 22 for all protocols ufw allow from to any port 22 Deny ufw deny 22 ufw deny 22/tcp ufw deny 80 ufw deny 80/tcp
category: pwn
triggers: [firewall, general, unknown]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-4d4461323f89
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# firewall

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-4d4461323f89.json` (`TECH-0223846172079F4A`)
**Source validation:** `imported`

## When to use

- firewall
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
ufw status
ufw status verbose
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
ufw enable

ufw disable
```

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
# Allow all
ufw default ALLOW

# Deny all
ufw default DENY
```

## Placeholders to review

`ALLOW`, `DENY`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
