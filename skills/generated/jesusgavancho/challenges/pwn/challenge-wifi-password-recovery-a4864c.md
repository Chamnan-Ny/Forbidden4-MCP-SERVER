---
id: challenge-wifi-password-recovery-a4864c
name: wifi password recovery
description: Open Command Prompt as Administrator and then execute the following commands:
category: pwn
triggers: [wifi password recovery, general, unknown, wifi, password, recovery]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-da99fe73618f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# wifi password recovery

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-da99fe73618f.json` (`TECH-B468266D85EAF393`)
**Source validation:** `imported`

## When to use

- wifi password recovery
- general
- Unknown

## Steps

### 1. Windows

Open Command Prompt as Administrator and then execute the following commands:

```bash
# Show all network names you've accessed and saved
netsh wlan show profile

# Show the details of the specific network including password
netsh wlan show profile name="network-name" key=clear
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
