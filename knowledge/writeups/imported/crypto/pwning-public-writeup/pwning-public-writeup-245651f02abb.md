# bytes away

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A19B7BF661910BAF`
> Repository: pwning/public-writeup
> Original path: hackasat2020/bytes_away/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/bytes_away/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Hackasat 2020
**Difficulty:** 

## Description

We have an encrypted telemetry link from one of our satellites but we seem to have lost the encryption key. Thankfully we can still send unencrypted commands using our Cosmos interface (included). I've also included the last version of kit_to.so that was updated to the satellite. Can you help us restore communication with the satellite so we can see what error "flag" is being transmitted? We are given kit_to.so and a cosmos installation.

## Concept

We have an encrypted telemetry link from one of our satellites but we seem to have lost the encryption key. Thankfully we can still send unencrypted commands using our Cosmos interface (included). I've also included the last version of kit_to.so that was updated to the satellite. Can you help us restore communication with the satellite so we can see what error "flag" is being transmitted? We are given kit_to.so and a cosmos installation.

## Objective

Reproduce the documented solution for bytes away and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

We see that kit_to.so encrypts telemetry packets in PKTMGR_OutputTelemetry() with AES256 (PKTMGR_encrypt()) using an unknown key and IV from external functions get_key() and get_iv(). Interestingly enough, KIT_TO_AppMain() mprotects the page containing PKTMGR_OutputTelemetry as RWX. We also have the ability to modify memory with the MM POKE_MEM command, so perhaps we can modify the telemetry packet sending to not encrypt the packets? We can patch the instruction at 0x2615 (offset 350 from PKTMGR

**Expected:** 8d9524aaffff    lea edx, [ebp-0x55dc]
...
8b9514aaffff    mov edx, DWORD PTR [ebp-0x55ec]

## Source

- Repository: `pwning/public-writeup`
- Path: `hackasat2020/bytes_away/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/bytes_away/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
