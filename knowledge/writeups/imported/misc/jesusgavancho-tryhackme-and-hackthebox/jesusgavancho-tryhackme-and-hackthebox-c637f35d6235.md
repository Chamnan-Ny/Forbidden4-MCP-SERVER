# OverlayFS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-17538FF86B517ABC`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: OverlayFS.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/OverlayFS.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

It's often used by live USBs, or some other specialist applications. One use is having a read only root file system, and another partition "overlayed" with that to allow applications to write to a temporary file system. This vulnerability is particularly serious, as overlayfs is a kernel module that is installed by default on Ubuntu 1804 Server. If the system is vulnerable, you can very easily escalate from any user to root, as long as you can run a binary. If there isn't a C compiler installed on the machine, you can compile the binary statically elsewhere and copy just the binary over.

## Concept

It's often used by live USBs, or some other specialist applications. One use is having a read only root file system, and another partition "overlayed" with that to allow applications to write to a temporary file system. This vulnerability is particularly serious, as overlayfs is a kernel module that is installed by default on Ubuntu 1804 Server. If the system is vulnerable, you can very easily escalate from any user to root, as long as you can run a binary. If there isn't a C compiler installed on the machine, you can compile the binary statically elsewhere and copy just the binary over.

## Objective

Reproduce the documented solution for OverlayFS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ssh
- ssh (command 2)
- ssh (command 3)

## Tools

file

## Phases

### analysis: ssh

==overlya:tryhackme123== SSD-Disclosure nano exploit.c

**Expected:** uname -a

### analysis: ssh (command 2)

==overlya:tryhackme123== SSD-Disclosure nano exploit.c

**Expected:** uname -a

### analysis: ssh (command 3)

==overlya:tryhackme123== SSD-Disclosure nano exploit.c

**Expected:** uname -a

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `OverlayFS.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/OverlayFS.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
