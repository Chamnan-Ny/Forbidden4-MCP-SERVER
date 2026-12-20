---
id: challenge-disk-disk-sleuth-ii-813332
name: Disk,disk,sleuth! II
description: Installation (on Kali/Debian): apt-get install qemu-kvm Then I just ran qemu-system-x86_64 dds2-alpine.flag.img. The image booted up, and I searched for down-at-the-bottom.txt: <REDACTED_FLAG> Great!
category: forensics
triggers: [disk disk sleuth ii, disk_forensics, unknown, disk, sleuth]
tools: [file, autopsy]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-6dcba40a0d42
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Disk,disk,sleuth! II

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-6dcba40a0d42.json` (`TECH-3A193486EEB8BFB7`)
**Source validation:** `imported`

## When to use

- Disk,disk,sleuth! II
- disk_forensics
- Unknown

## Steps

### 1. Poking around

So just like last time, I ran srch_strings: Documented artifact: srch_strings dds2-alpine.flag.img | grep pico ffffffff81399ccf t pirq_pico_get ffffffff81399cee t pirq_pico_set ffffffff820adb46 t pico_router_probe

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
