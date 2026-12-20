---
id: challenge-dissecting-pe-headers-ab5fb2
name: Dissecting PE Headers
description: Learn about Portable Executable files and how their headers work.
category: misc
triggers: [dissecting pe headers, encoding, unknown, dissecting, headers]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-d576d35860b6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Dissecting PE Headers

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-d576d35860b6.json` (`TECH-5BC2C949ADF11760`)
**Source validation:** `imported`

## When to use

- Dissecting PE Headers
- encoding
- Unknown

## Steps

### 1. The DOS_STUB:

In the pe-tree utility, we see that the following dropdown menu after IMAGE_DOS_HEADER is the DOS STUB. Let's expand that and see what we find in there. The DOS STUB contains the message that we also see in the Hex Editor !This program cannot be run in DOS mode, as seen in the screenshot below. Please note that the size, hashes, and Entropy shown here by pe-tree are not related to the PE file; instead, it is for the particular section we are analyzing. These values are calculated based on the da

**Expected:** ubuntu@ip-10-10-131-54:~$ pe-tree Desktop/Samples/zmsuz3pinwl e_lfanew: 0x000000f8

### 2. Task 5 OPTIONAL_HEADER

The OPTIONAL_HEADER is also a part of the NT_HEADERS. It contains some of the most important information present in the PE headers. Let's see what it looks like in the pe-tree utility. In the Hex editor, the OPTIONAL_HEADER starts right after the end of the FILE_HEADER. Below you can see the start of the OPTIONAL_HEADER of the redline binary in the Hex Editor. Let's learn about some of the critical fields in the OPTIONAL_HEADER. _Magic:_ The Magic number tells whether the PE file is a 32-bit or

**Expected:** Subsystem: 0x0003 WINDOWS_CUI

### 3. From Section Headers

In the previous tasks, we learned that commonly, a PE file has a .text section, a .data section, and a .rsrc section, where only the .text section has the execute flag set because it contains the code. Now take the example of the file named zmsuz3pinwl. When we open this file in pe-tree, we find that it has unconventional section names (or no names, in this case). We might think this has something to do with the tool we use to analyze the file. Therefore, let's check it using another PE analysis

**Expected:** user@machine$ pecheck zmsuz3pinwl PE check for 'zmsuz3pinwl': Entropy: 7.978052 (Min=0.0, Max=8.0) MD5 hash: 1ebb1e268a462d56a389e8e1d06b4945 SHA-1 hash: 1ecc0b9f380896373e81ed166c34a89bded873b5 SHA-256 hash: 98c6cf0b129438ec62a628e8431e790b114ba0d82b76e625885ceedef286d6f5 SHA-512 hash: 6921532b4b5ed9514660eb408dfa5d28998f52aa206013546f9eb66e26861565f852ec7f04c85ae9be89e7721c4f1a5c31d2fae49b0e7fdfd20451191146614a entropy: 7.999788 (Min=0.0, Max=8.0) entropy: 7.961048 (Min=0.0, Max=8.0) entropy: 

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
