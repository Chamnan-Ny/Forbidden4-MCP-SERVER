---
id: challenge-base32-base64-e79e71
name: base32 base64
description: PowerShell Encoded Command If we found the PowerShell command contained -encodedcommand when malware analysis, we can decode it with CyberChef. 1. Paste the PowerShell command. 2. Add the "From Base64" operation to Recipe. 3. Add the "Decode Text" operation to Recipe and choose the "UTF-16LE" Encoding.
category: pwn
triggers: [base32 base64, general, unknown, base32, base64]
tools: [openssl, cyberchef]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-ea30e6cf3188
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# base32 base64

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-ea30e6cf3188.json` (`TECH-D1640ADB09CFF552`)
**Source validation:** `imported`

## When to use

- base32 base64
- general
- Unknown

## Steps

### 1. Base64

PowerShell Encoded Command If we found the PowerShell command contained -encodedcommand when malware analysis, we can decode it with CyberChef. 1. Paste the PowerShell command. 2. Add the "From Base64" operation to Recipe. 3. Add the "Decode Text" operation to Recipe and choose the "UTF-16LE" Encoding.

```bash
base64 -d encoded.txt
echo -n 'aGVsbG8=' | base64 -d
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
