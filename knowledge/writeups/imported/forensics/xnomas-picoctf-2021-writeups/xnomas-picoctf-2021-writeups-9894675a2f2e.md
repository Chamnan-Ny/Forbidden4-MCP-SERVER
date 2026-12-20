# Disk,disk,sleuth!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1920B52FCC475C9`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: Disk_disk_sleuth/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Disk_disk_sleuth/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

After downloading the image, I used gunzip to unzip it and then ran srch_strings just as recommended. NOTE: srch_strings is part of the sleuthkit, which you can downloade here*

## Concept

After downloading the image, I used gunzip to unzip it and then ran srch_strings just as recommended. NOTE: srch_strings is part of the sleuthkit, which you can downloade here*

## Objective

Reproduce the documented solution for Disk,disk,sleuth! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The image
- The image (command 2)

## Tools

sleuthkit

## Phases

### analysis: The image

After downloading the image, I used gunzip to unzip it and then ran srch_strings just as recommended. NOTE: srch_strings is part of the sleuthkit, which you can downloade here*

Documented artifact:
srch_strings dds1-alpine.flag.img
...
mouse
mousedev.ko
serio
psmouse.ko
@1,`@1,`@1,`
@1,`@1,`@1,`
@1,`@1,`@1,`
@1,`@1,`@1,`
@1,`@1,`@1,`
@1,`@1,`@1,`
@1,`@1,`@1,`
@1,`@1,`@1,`
hyperv-keyboard.ko
pcips2.ko
bcache
dm-bio-prison.koHp
dm-bufio.ko
dm-cache-smq.ko
dm-cache.ko
dm-crypt.ko
dm-delay.ko
dm-flakey.koNp
dm-log-userspace.ko
dm-log-writes.koPp
dm-log.ko
dm-mirror.koRp
dm-mod.ko
dm-multipath.ko
dm-queue-length.ko
dm-raid.ko
dm-region-hash.ko
dm-round-robin.ko
dm-service-time.ko
dm-snapshot.ko
dm-switch.ko[p
dm-thin-pool.ko
dm-unstripe.ko
...

### analysis: The image (command 2)

After downloading the image, I used gunzip to unzip it and then ran srch_strings just as recommended. NOTE: srch_strings is part of the sleuthkit, which you can downloade here*

Documented artifact:
srch_strings dds1-alpine.flag.img | grep pico
ffffffff81399ccf t pirq_pico_get
ffffffff81399cee t pirq_pico_set
ffffffff820adb46 t pico_router_probe
  SAY <REDACTED_FLAG>

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `Disk_disk_sleuth/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Disk_disk_sleuth/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
