---
id: challenge-index-476abb
name: index (76fc01)
description: First of all, search location of doas.conf. Next check the configuration. Execute doas as below. Please also refer to GTFOBins to PrivEsc.
category: pwn
triggers: [index, general, unknown]
tools: []
artifacts: [.conf]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-f0f4407ddad1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# index

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-f0f4407ddad1.json` (`TECH-B563D3A3447574D2`)
**Source validation:** `imported`

## When to use

- index
- general
- Unknown

## Steps

### 1. Investigation

First of all, search location of doas.conf. Next check the configuration. Execute doas as below. Please also refer to GTFOBins to PrivEsc.

```bash
find / -type f -name "doas.conf" 2>/dev/null
```

### 2. Investigation (command 2)

First of all, search location of doas.conf. Next check the configuration. Execute doas as below. Please also refer to GTFOBins to PrivEsc.

```bash
doas -C /path/to/doas.conf
doas -C /etc/doas.conf
# or
cat /etc/doas.conf
```

### 3. Investigation (command 3)

First of all, search location of doas.conf. Next check the configuration. Execute doas as below. Please also refer to GTFOBins to PrivEsc.

```bash
doas -u root
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
