# pwn0win The simplest kernel pwn here

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1F98A7597577B661`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/R3CTF/2024/pwn/pwn0win_The_simplest_kernel_pwn_here/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/R3CTF/2024/pwn/pwn0win_The_simplest_kernel_pwn_here/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

This must be the simplest kernel pwn challenge here, I promise you. Please pack your exploit into a regular and installable IPA file. And open a ticket to start challenge. You will have 10 minutes to pwn the challenge. During the attempt, you can request any form of restart or environment reset. Note: Flag is in /var/jb/var/root/flag with -r-------- 1 root wheel. We use an iPhone 8 with iOS 16.0 for this challenge. Several well-known 1-days have been patched. We highly recommend you test your exploitation on jailbroken devices or Corellium or any emulators like t8030-qemu / D22-QEMU first. Feel free to ask admin for debug device in case you want to test your proof-of-concept.

## Concept

This must be the simplest kernel pwn challenge here, I promise you. Please pack your exploit into a regular and installable IPA file. And open a ticket to start challenge. You will have 10 minutes to pwn the challenge. During the attempt, you can request any form of restart or environment reset. Note: Flag is in /var/jb/var/root/flag with -r-------- 1 root wheel. We use an iPhone 8 with iOS 16.0 for this challenge. Several well-known 1-days have been patched. We highly recommend you test your exploitation on jailbroken devices or Corellium or any emulators like t8030-qemu / D22-QEMU first. Feel free to ask admin for debug device in case you want to test your proof-of-concept.

## Objective

Reproduce the documented solution for pwn0win The simplest kernel pwn here and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** pzb -g kernelcache.release.iphone10 https://updates.cdn-apple.com/2022FallFCS/fullrestores/012-65931/BD2515B7-7802-4EB4-9377-98E3238EA5A8/iPhone_4.7_P3_16.0_20A362_Restore.ipsw

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ipsw kernel dec kernelcache.release.iphone10

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Vulnerabilities: 
    IOSurfaceRootUserClient::lookup_surface_from_port()
        0xFFFFFFF005B27844: 0xF90002B4
        0xFFFFFFF005B27848: 0xD2800013
    IOSurface::setIndexedTimestamp()
        0xFFFFFFF005B1B83C: 0xF9000022
        0xFFFFFFF005B1B840: 0x52800000

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/R3CTF/2024/pwn/pwn0win_The_simplest_kernel_pwn_here/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/R3CTF/2024/pwn/pwn0win_The_simplest_kernel_pwn_here/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
