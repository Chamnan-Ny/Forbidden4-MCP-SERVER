# spaceraider

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-992B3CFCB685E047`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: forensics/spaceraider/solve/solution.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/forensics/spaceraider/solve/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

1. This challenge consist of 2 parts, first part is RAID 6 recovery. 3 disks images are provided, the first step is for the player to identify this is a RAID 6 config. 2. Once the player has identified the config, he/she needs to be able to look for the superblock, both sda1.img and sdb1.img magic bytes has been wiped, sdc1.img has half of the magic bytes wiped. The player just needs to recover 2 disks. The superblock can be found at 0x00001000, it needs to be repopulated with fc 4e 2b a9. 3. Once the player has completed that, he/she can then reassemble the disks with mdadm --assemble, completing part 1. 4. Part 2 will require the player to understand the "Falloni" CVE. There is a docx file

## Concept

1. This challenge consist of 2 parts, first part is RAID 6 recovery. 3 disks images are provided, the first step is for the player to identify this is a RAID 6 config. 2. Once the player has identified the config, he/she needs to be able to look for the superblock, both sda1.img and sdb1.img magic bytes has been wiped, sdc1.img has half of the magic bytes wiped. The player just needs to recover 2 disks. The superblock can be found at 0x00001000, it needs to be repopulated with fc 4e 2b a9. 3. Once the player has completed that, he/she can then reassemble the disks with mdadm --assemble, completing part 1. 4. Part 2 will require the player to understand the "Falloni" CVE. There is a docx file

## Objective

Reproduce the documented solution for spaceraider and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:

## Tools

file

## Phases

### exploitation: Solution:

1. This challenge consist of 2 parts, first part is RAID 6 recovery. 3 disks images are provided, the first step is for the player to identify this is a RAID 6 config. 2. Once the player has identified the config, he/she needs to be able to look for the superblock, both sda1.img and sdb1.img magic bytes has been wiped, sdc1.img has half of the magic bytes wiped. The player just needs to recover 2 disks. The superblock can be found at 0x00001000, it needs to be repopulated with fc 4e 2b a9. 3. On

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `forensics/spaceraider/solve/solution.md`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/forensics/spaceraider/solve/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
