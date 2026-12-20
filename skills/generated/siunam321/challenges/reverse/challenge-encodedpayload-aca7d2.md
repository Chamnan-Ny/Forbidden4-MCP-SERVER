---
id: challenge-encodedpayload-aca7d2
name: EncodedPayload
description: Buried in your basement you've discovered an ancient tome. The pages are full of what look like warnings, but luckily you can't read the language! What will happen if you invoke the ancient spells here? Difficulty: Easy Overall difficulty for me: Easy In this challenge we can download a file: It's a ELF 32-bit LSB executable!
category: reverse
triggers: [encodedpayload, dynamic_analysis, unknown]
tools: [strings, file, ltrace, strace]
artifacts: [.zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-1e4b3aebb7c3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# EncodedPayload

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-1e4b3aebb7c3.json` (`TECH-B773B6637215CDCC`)
**Source validation:** `imported`

## When to use

- EncodedPayload
- dynamic_analysis
- Unknown

## Steps

### 1. Background

Buried in your basement you've discovered an ancient tome. The pages are full of what look like warnings, but luckily you can't read the language! What will happen if you invoke the ancient spells here? Difficulty: Easy Overall difficulty for me: Easy In this challenge we can download a file: It's a ELF 32-bit LSB executable! Documented artifact: ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/EncodedPayload] └─# unzip rev_encodedpayload.zip Archive: rev_encodedpayload.zip inflating: encodedpayload ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/EncodedPayload] └─# file encodedpayload encodedpayload: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), statically linked, no section header ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/EncodedPayload] └─# chmod +x encodedpayload

### 2. Find the flag

Let's try some low hanging fruits, like strings: How about in hexdump? Hmm... Some weird strings... ltrace? strace??? Note: strace is used to monitor system calls, like cat, ls, whoami commands. Ohh!! We found the flag! Lol flag: Documented artifact: ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/EncodedPayload] └─# hexdump -C encodedpayload 00000000 7f 45 4c 46 01 01 01 00 00 00 00 00 00 00 00 00 |.ELF............| 00000010 02 00 03 00 01 00 00 00 54 80 04 08 34 00 00 00 |........T...4...| 00000020 00 00 00 00 00 00 00 00 34 00 20 00 01 00 00 00 |........4. .....| 00000030 00 00 00 00 01 00 00 00 00 00 00 00 00 80 04 08 |................| 00000040 00 80 04 08 93 01 00 00 d2 02 00 00 07 00 00 00 |................| 00000050 00 10 00 00 d9 e8 d9 74 24 f4 5b 53 59 49 49 49 |.......t$.[SYIII| 00000060 49 49 49 49 49 49 43 43 43 43 43 43 43 37 51 5a |IIIIIICCCCCCC7QZ| 00000070 6a 41 58 50 30 41 30 41 6b 41 41 51 32 41 42 32 |jAXP0A0AkAAQ2AB2| 00000080 42 42 30 42 42 41 42 58 50 38 41 42 75 4a

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/EncodedPayload] └─# strings encodedpayload [SYIIIIIIIIICCCCCCC7QZjAXP0A0AkAAQ2AB2BB0BBABXP8ABuJI01iKzWHcScW3F3Pj6bOyHax0cVZmK0MCpYh0WO8Mk0PIbYYibHsOS0wp7qqxUReP5UfYmYhaLpCVV0PQF3LsfcOyIqZmMPF2ax0ndo1cE8e8fOvORBCYMYHcF2PSOyHaNPFkJmopRJ4KChmI3bU6e8Tme3ni8gCXFO2S1xC0U8VOsR59RNK9KSaByx4ZS0EPUPauPcphrOq0bh0Tg2cK2p0LSJso1ct43B51e31uSormFSGCTsSMgpV7rsLI9qJmmPAA ... ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/EncodedPayload] └─# ltrace ./encodedpayload Could

### 3. Find the flag (command 2)

Let's try some low hanging fruits, like strings: How about in hexdump? Hmm... Some weird strings... ltrace? strace??? Note: strace is used to monitor system calls, like cat, ls, whoami commands. Ohh!! We found the flag! Lol flag: Documented artifact: <REDACTED_FLAG>

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/EncodedPayload] └─# strings encodedpayload [SYIIIIIIIIICCCCCCC7QZjAXP0A0AkAAQ2AB2BB0BBABXP8ABuJI01iKzWHcScW3F3Pj6bOyHax0cVZmK0MCpYh0WO8Mk0PIbYYibHsOS0wp7qqxUReP5UfYmYhaLpCVV0PQF3LsfcOyIqZmMPF2ax0ndo1cE8e8fOvORBCYMYHcF2PSOyHaNPFkJmopRJ4KChmI3bU6e8Tme3ni8gCXFO2S1xC0U8VOsR59RNK9KSaByx4ZS0EPUPauPcphrOq0bh0Tg2cK2p0LSJso1ct43B51e31uSormFSGCTsSMgpV7rsLI9qJmmPAA ... ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/EncodedPayload] └─# ltrace ./encodedpayload Could

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
