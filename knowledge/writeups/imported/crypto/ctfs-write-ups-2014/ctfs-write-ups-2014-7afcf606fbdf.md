# CSAW CTF 2014: xorcise

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7981CFF8E638BAE`
> Repository: ctfs/write-ups-2014
> Original path: csaw-ctf-2014/xorcise/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/xorcise/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CSAW CTF 2014
**Difficulty:** 

## Description

This is a somewhat detailed write-up by Xor0X from team HacknamStyle.

## Concept

This is a somewhat detailed write-up by Xor0X from team HacknamStyle.

## Objective

Reproduce the documented solution for CSAW CTF 2014: xorcise and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

netcat, file

## Phases

### exploitation: Exploitation

We use both length-check vulnerabilities to read the secret password. Once we have this, we can execute arbitrary system commands on the server, and exploitation becomes trivial. In the decipher(data, output) function we overwrite the return address. This is done by first overwriting the local variable loop, such that the next xor-decrypt operation will point to the return address. We prevent other variables from being overwritten by XORing with zero. Recall that we can XOR 8 bytes in total, and

**Expected:** output) function we overwrite the return address.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `csaw-ctf-2014/xorcise/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/xorcise/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
