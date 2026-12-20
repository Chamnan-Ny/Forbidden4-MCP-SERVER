---
id: challenge-overlayfs-fbe84f
name: OverlayFS
description: It's often used by live USBs, or some other specialist applications. One use is having a read only root file system, and another partition "overlayed" with that to allow applications to write to a temporary file system. This vulnerability is particularly serious, as overlayfs is a kernel module that is installed by default on Ubuntu 1804 Server. If the system is vulnerable, you can very easily escalate from any user to root, as long as you can run a binary. If there isn't a C compiler installed on the machine, you can compile the binary statically elsewhere and copy just the binary over.
category: misc
triggers: [overlayfs, general, unknown]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-c637f35d6235
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OverlayFS

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-c637f35d6235.json` (`TECH-17538FF86B517ABC`)
**Source validation:** `imported`

## When to use

- OverlayFS
- general
- Unknown

## Steps

### 1. ssh

==overlya:tryhackme123== SSD-Disclosure nano exploit.c

**Expected:** uname -a

### 2. ssh (command 2)

==overlya:tryhackme123== SSD-Disclosure nano exploit.c

**Expected:** uname -a

### 3. ssh (command 3)

==overlya:tryhackme123== SSD-Disclosure nano exploit.c

**Expected:** uname -a

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
