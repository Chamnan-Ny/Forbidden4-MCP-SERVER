---
id: ctf-forensics-advanced-disk-and-memory-techniques-zfs-forensics-nullcon-2026
name: CTF Forensics - Advanced Disk and Memory Techniques - ZFS Forensics (Nullcon 2026)
description: Corrupted ZFS pool image with encrypted dataset.
category: forensics
triggers: [zfs forensics nullcon 2026, general, forensics, ctf, advanced, disk, memory, techniques, zfs, nullcon]
tools: [python, strings]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-forensics-advanced-disk-and-memory-t-zfs-forensics-null
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Forensics - Advanced Disk and Memory Techniques - ZFS Forensics (Nullcon 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-forensics-advanced-disk-and-memory-t-zfs-forensics-nullcon-2026-de22517.json` (`TECH-AFAAE843C2005DA4`)
**Source validation:** `tested`

## When to use

- ZFS Forensics (Nullcon 2026)
- general
- forensics

## Steps

### 1. Recognize ZFS Forensics (Nullcon 2026)

Corrupted ZFS pool image with encrypted dataset.

### 2. ZFS Forensics (Nullcon 2026)

Apply the documented zfs forensics (nullcon 2026) technique with challenge-specific parameters and inspect the result.

```python
def fletcher4(data):
    a = b = c = d = 0
    for i in range(0, len(data), 4):
        a = (a + int.from_bytes(data[i:i+4], 'little')) & 0xffffffff
        b = (b + a) & 0xffffffff
        c = (c + b) & 0xffffffff
        d = (d + c) & 0xffffffff
    return (d << 96) | (c << 64) | (b << 32) | a
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
