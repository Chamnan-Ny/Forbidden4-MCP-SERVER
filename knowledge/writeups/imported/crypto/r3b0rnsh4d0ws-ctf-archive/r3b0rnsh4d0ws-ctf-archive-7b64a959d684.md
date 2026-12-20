# Nexploit — The Birthday Exploit (Crypto, "fsociety's cipher")

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D63515DBFF03D24`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/Nexploit-Evil-Corp-2026/Crypto/nexploit_birthday_exploit.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/Nexploit-Evil-Corp-2026/Crypto/nexploit_birthday_exploit.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Archive
**Difficulty:** 

## Description

Two payloads on a themed page (ACCESS://BIRTHDAY, "fsociety transmission" style): Fragment 1: 20 4 20 1 17 14 15 14 4 15 12 4 23 18 14 3 23 15 6 15 1 5 9 26 8 23 11 7 20 15 16 Fragment 2 (hex): 70 6C 76 68 69 77 70 63 73 71 68 6C 69 73 63 77 Hints: BONUS: "delete all spaces and make all capital letter in smaller" BONUS 2: "A cipher that begins with 'Bi' and ends with 'id'" → Bifid Hint 1: "Fsociety's encoders don't rely on a single square—they break each letter down into two coordinates." → Polybius square / Bifid fractionation Hint 2: "Stop After Hex" → hex→ASCII is the FINAL layer

## Concept

Two payloads on a themed page (ACCESS://BIRTHDAY, "fsociety transmission" style): Fragment 1: 20 4 20 1 17 14 15 14 4 15 12 4 23 18 14 3 23 15 6 15 1 5 9 26 8 23 11 7 20 15 16 Fragment 2 (hex): 70 6C 76 68 69 77 70 63 73 71 68 6C 69 73 63 77 Hints: BONUS: "delete all spaces and make all capital letter in smaller" BONUS 2: "A cipher that begins with 'Bi' and ends with 'id'" → Bifid Hint 1: "Fsociety's encoders don't rely on a single square—they break each letter down into two coordinates." → Polybius square / Bifid fractionation Hint 2: "Stop After Hex" → hex→ASCII is the FINAL layer

## Objective

Reproduce the documented solution for Nexploit — The Birthday Exploit (Crypto, "fsociety's cipher") and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Layer 1 — A1Z26
- Layer 2 — Bifid decrypt (standard keyless square, period = full length 31)
- Layer 3 — Apply the instruction: subtract 1 from every hex byte

## Tools

z3

## Phases

### analysis: Layer 1 — A1Z26

Fragment 1 values are 1..26 → A=1..Z=26:

**Expected:** 20 4 20 1 17 14 15 14 4 15 12 4 23 18 14 3 23 15 6 15 1 5 9 26 8 23 11 7 20 15 16
→ TDTAQNONDOLDWRNCWOFOAEIZHWKGTOP   (31 chars)

### exploitation: Layer 2 — Bifid decrypt (standard keyless square, period = full length 31)

Bifid mechanics (verified with round-trip): keyless 5×5 square ABCDEFGHIKLMNOPQRSTUVWXYZ (I/J merged). Encrypt: per block, coordinates listed rows-then-cols, read in adjacent pairs. Decrypt: ciphertext coords interleaved (r,c,r,c,...); first half = rows, second half = cols; letter_i = sq[rows[i]*5 + cols[i]]. Gotcha: my first encrypt used the decrypt grouping → identity output; always verify encrypt(decrypt(x)) == x.

Documented artifact:
TDTAQNONDOLDWRNCWOFOAEIZHWKGTOP
→ SUBSTRA**CT**ALLPROPERNUMBERWITHONE
= "SUBTRACT ALL PROPER NUMBER WITH ONE"   (author spelling "SUBSTRA**CT**")

**Expected:** output; always verify encrypt(decrypt(x)) == x.

### analysis: Layer 3 — Apply the instruction: subtract 1 from every hex byte

Perform the documented Layer 3 — Apply the instruction: subtract 1 from every hex byte step.

**Expected:** given  70 6C 76 68 69 77 70 63 73 71 68 6C 69 73 63 77
− 1    6F 6B 75 67 68 76 6F 62 72 70 67 6B 68 72 62 76   (CORRECT arithmetic)

## Lessons Learned

- Multi-layer chain authoring pattern: encode(flag) = hex(shift_1(bytes)) where shift key is hidden inside a previous stage's classical-cipher plaintext. Stage outputs feed stage inputs (pipeline archetype).
- Bifid:
- Encrypt vs decrypt grouping differs (rows+cols/adjacent-pairs vs interleaved/halves) — verify round-trip.
- Period can be the full message length (single block).
- Hint signature: "breaks each letter into two coordinates" → Polybius/Bifid; "don't rely on a single square" → a keyed or second square for another fragment.
- Unknown-square Bifid: z3 can prove a (cipher, plaintext-hypothesis) pair impossible (UNSAT) — use for hypothesis elimination; encode as permutation of 25 Int vars (no Arrays) for speed; p / 5 on z3 Int IS integer division.
- Hint engineering: "Stop After Hex" = the hex→ASCII output is literal; don't keep decoding. "delete all spaces / lowercase" tells you flag content style.
- Writeup pitfalls: even author writeups can contain arithmetic typos (6C−1=6C) — always re-verify with your own solver and keep both variants as candidates.

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/Nexploit-Evil-Corp-2026/Crypto/nexploit_birthday_exploit.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/Nexploit-Evil-Corp-2026/Crypto/nexploit_birthday_exploit.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
