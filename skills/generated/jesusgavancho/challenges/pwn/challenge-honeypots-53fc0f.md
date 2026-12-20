---
id: challenge-honeypots-53fc0f
name: honeypots
description: When entered target system, then if we felt something is wrong. For example, Cannot execute common OS commands e.g. ls, cat, etc. There are few files under /home/ unnaturally. There are few users or uncommon users exist in /etc/passwd unnaturally. Found either cowrie-env, cowrie.cfg, tpot.yml, dionaea.cfg in system. We may be able to suspect the system is a honeypot.
category: pwn
triggers: [honeypots, general, unknown]
tools: []
artifacts: [.yml, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-6354a2fc1092
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# honeypots

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-6354a2fc1092.json` (`TECH-ED5E3A759848CF9C`)
**Source validation:** `imported`

## When to use

- honeypots
- general
- Unknown

## Steps

### 1. Directories & Files

Or we can find the associated files by the following command.

```bash
etc/cowrie.cfg
etc/userdb.txt
var/log/cowrie/
```

### 2. Directories & Files (command 2)

Or we can find the associated files by the following command.

```bash
find / -name "*cowrie*" 2>/dev/null
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
