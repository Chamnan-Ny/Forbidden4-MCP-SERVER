---
id: challenge-sudo-screen-privilege-escalation-e73b2e
name: sudo screen privilege escalation
description: If we can execute "screen" command as root, we can spawn a root shell from the screen session.
category: pwn
triggers: [sudo screen privilege escalation, general, unknown, sudo, screen, privilege, escalation]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-ccc0dacd5911
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# sudo screen privilege escalation

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-ccc0dacd5911.json` (`TECH-E4B9ED4ED1AAC308`)
**Source validation:** `imported`

## When to use

- sudo screen privilege escalation
- general
- Unknown

## Steps

### 1. Investigation

If we can execute "screen" command as root, we can spawn a root shell from the screen session.

```bash
sudo -l

(root) /usr/bin/screen -r testsession
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
