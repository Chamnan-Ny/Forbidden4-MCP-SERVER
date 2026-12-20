---
id: challenge-photon-lockdown-c7aea4
name: Photon Lockdown
description: Public ctf 11 write-up for Photon Lockdown.
category: misc
triggers: [photon lockdown, general, ctf 11, photon, lockdown]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-10096c139003
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Photon Lockdown

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-10096c139003.json` (`TECH-DB3C0D27BA8962CF`)
**Source validation:** `imported`

## When to use

- Photon Lockdown
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: D:. └─ONT fwu_ver hw_ver rootfs

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: Mode LastWriteTime Length Name ---- ------------- ------ ---- d---- 2022/8/10 10:53 bin d---- 2022/8/10 10:50 dev d---- 2023/10/1 14:48 etc d---- 2023/10/1 14:51 home d---- 2023/10/1 14:53 image d---- 2022/8/10 10:53 lib d---- 2022/8/10 10:50 overlay d---- 2022/8/10 10:50 proc d---- 2022/8/10 10:50 run d---- 2022/8/10 10:50 sys d---- 2022/8/10 10:50 usr d---- 2022/8/10 10:50 var -a--- 2022/8/10 10:53 0 .lstripped -a--- 2024/3/9 11:49 0 config

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact:

### 4. Documented command 4

Run the documented command 4 and inspect its output.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
