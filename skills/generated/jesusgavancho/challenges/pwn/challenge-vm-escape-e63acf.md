---
id: challenge-vm-escape-e63acf
name: vm escape
description: If the VM admin sets a folder containing sensitive files as Shared Folder, we can get sensitive information by getting into the folder.
category: pwn
triggers: [vm escape, general, unknown, escape]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-9d0c2533a36d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# vm escape

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-9d0c2533a36d.json` (`TECH-12A9D4FD30C03290`)
**Source validation:** `imported`

## When to use

- vm escape
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
# Linux
cd /media/sf_

# Windows
cd \\VBOXSVR\\
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
# Linux
cd /mnt/vmhgs/

# Windows
cd \\vmware-host\Shared Folder\
```

## Placeholders to review

`VBOXSVR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
