---
id: challenge-disk-disk-sleuth-aae51f
name: Disk,disk,sleuth!
description: After downloading the image, I used gunzip to unzip it and then ran srch_strings just as recommended. NOTE: srch_strings is part of the sleuthkit, which you can downloade here*
category: forensics
triggers: [disk disk sleuth, disk_forensics, unknown, disk, sleuth]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-9894675a2f2e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [sleuthkit]
---
# Disk,disk,sleuth!

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-9894675a2f2e.json` (`TECH-C1920B52FCC475C9`)
**Source validation:** `imported`

## When to use

- Disk,disk,sleuth!
- disk_forensics
- Unknown

## Steps

### 1. The image

After downloading the image, I used gunzip to unzip it and then ran srch_strings just as recommended. NOTE: srch_strings is part of the sleuthkit, which you can downloade here* Documented artifact: srch_strings dds1-alpine.flag.img ... mouse mousedev.ko serio psmouse.ko @1,`@1,`@1,` @1,`@1,`@1,` @1,`@1,`@1,` @1,`@1,`@1,` @1,`@1,`@1,` @1,`@1,`@1,` @1,`@1,`@1,` @1,`@1,`@1,` hyperv-keyboard.ko pcips2.ko bcache dm-bio-prison.koHp dm-bufio.ko dm-cache-smq.ko dm-cache.ko dm-crypt.ko dm-delay.ko dm-flakey.koNp dm-log-userspace.ko dm-log-writes.koPp dm-log.ko dm-mirror.koRp dm-mod.ko dm-multipath.ko dm-queue-length.ko dm-raid.ko dm-region-hash.ko dm-round-robin.ko dm-service-time.ko dm-snapshot.ko dm-switch.ko[p dm-thin-pool.ko dm-unstripe.ko ...

### 2. The image (command 2)

After downloading the image, I used gunzip to unzip it and then ran srch_strings just as recommended. NOTE: srch_strings is part of the sleuthkit, which you can downloade here* Documented artifact: srch_strings dds1-alpine.flag.img | grep pico ffffffff81399ccf t pirq_pico_get ffffffff81399cee t pirq_pico_set ffffffff820adb46 t pico_router_probe SAY <REDACTED_FLAG>

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
