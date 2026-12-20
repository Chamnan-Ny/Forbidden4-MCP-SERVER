---
id: challenge-background-23b897
name: Background
description: Public nahamcon ctf 2022 write-up for Background.
category: crypto
triggers: [background, general, nahamcon ctf 2022]
tools: [cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-a5b04401d81d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Background

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-a5b04401d81d.json` (`TECH-73B0B0BFF3C5F26C`)
**Source validation:** `imported`

## When to use

- Background
- general
- NahamCon CTF 2022

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** First Question: What is the ASCII plaintext corresponding to this binary string? 010110100110010101110010011011110111001100100000001001100010000001001111011011100110010101110011

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Second Question: What is the ASCII plaintext corresponding to this hex string? 4f6820776f77777721204261736520313020697320636f6f6c20616e6420616c6c2062757420486578787878

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** Third Question: What is the ASCII plaintext corresponding to this octal string? (HINT: octal -> int -> hex -> chars) 535451006154133420162312701623127154533472040334725553046256234620151334201413347444030460563312201673122016730267164

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Fourth Question: What is the ACII representation of this integer? (HINT: int -> hex -> chars) 8889185069805239596091046045687553579520816794635237831028832039457

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: Fifth Question: What is the ASCII plaintext of this Base64 string? QmFzZXMgb24gYmFzZXMgb24gYmFzZXMgb24gYmFzZXMgOik=

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: Bonus Challenge: What is the ASCII plaintext of this encoded string? QmFzZTY0X0hhc19BX1BhZGRpbmchCg==

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
