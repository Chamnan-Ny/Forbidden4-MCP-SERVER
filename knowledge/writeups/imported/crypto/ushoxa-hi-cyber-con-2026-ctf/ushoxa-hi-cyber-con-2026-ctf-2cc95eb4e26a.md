# CTF Challenge Write-Up: Shifting Through the Bases (chall.zip)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0B45FE4CB040814`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Cryptography/Just Give Me The Flag Man/Just Give Me The Flag Man.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/Just%20Give%20Me%20The%20Flag%20Man/Just%20Give%20Me%20The%20Flag%20Man.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The challenge provides a single archive, chall.zip (SHA-256: 47250d4a65be0eb4ff5e8b4c31ae2120f95bb086f301ebb2467f7640614952c0), accompanied by a short dialogue hinting at a note containing a "strange code" and a flag format of <REDACTED_FLAG>

## Concept

The challenge provides a single archive, chall.zip (SHA-256: 47250d4a65be0eb4ff5e8b4c31ae2120f95bb086f301ebb2467f7640614952c0), accompanied by a short dialogue hinting at a note containing a "strange code" and a flag format of <REDACTED_FLAG>

## Objective

Reproduce the documented solution for CTF Challenge Write-Up: Shifting Through the Bases (chall.zip) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge Overview and Initial Reconnaissance
- Layer 1 & Layer 2: Reversing the Obfuscated Hex Dump
- Layer 3: Decoding Standard Ascii85 (Base85)
- Layer 4 & Layer 5: Undoing ROT47 and Base91

## Tools

python, file, z3

## Phases

### recon: Challenge Overview and Initial Reconnaissance

The challenge provides a single archive, chall.zip (SHA-256: 47250d4a65be0eb4ff5e8b4c31ae2120f95bb086f301ebb2467f7640614952c0), accompanied by a short dialogue hinting at a note containing a "strange code" and a flag format of <REDACTED_FLAG>

**Expected:** 53 74 u3 17 35 x3 x2 76 24 33 93 u3 16 v4 36 v4 93 32 64 22 z3 x2 42 w4 54 05 v2 v5 63 v6 26 23 26 33 86 u3 33 x3 74 x2 06 54 62 x5 22 74 44 04 45 v5 93 x2

### exfiltration: Layer 1 & Layer 2: Reversing the Obfuscated Hex Dump

Inspecting the 52 two-character tokens in chall.txt reveals two immediate structural anomalies that point to an obfuscated hexadecimal dump: 1. Reversed Nibble Positions: In Every two-character token, the second character belongs strictly to the set {2, 3, 4, 5, 6, 7}. In standard ASCII hexadecimal encoding, printable characters (0x20–0x7e) always have 2 through 7 as their *first* (upper) nibble. This indicates that the character order of the hex string was reversed. 2. Atbash-Substituted Hex Le

**Expected:** 2c 39 5e 54 40 44 47 22 5c 26 45 60 2c 47 3c 33 3f 68 33 62 32 62 6e 36 5e 2e 50 45 4d 24 2c 3a 22 46 23 39 4e 63 4e 61 3f 39 33 42 67 2c 3c 53 71 3f 47 35
...
,9^T@DG"\&E`,G<3?h3b2bn6^.PEM$,:"F#9NcNa?93Bg,<Sq?G5

### exploitation: Layer 3: Decoding Standard Ascii85 (Base85)

The 52-character intermediate string consists entirely of characters within the ASCII range 0x21 (!) to 0x75 (u), which is the exact alphabet of standard Ascii85 (Base85). Furthermore, its length of 52 characters decomposes into ten 5-character blocks plus a 2-character tail (G5), which canonically encodes 10 * 4 + 1 = 41 bytes. Decoding this string with standard Ascii85 yields a 41-byte printable ASCII string:

**Expected:** #!dvnJk6rRHc9"NB7NnI*/1##$!DLYv$^:z3#<Tjw

### analysis: Layer 4 & Layer 5: Undoing ROT47 and Base91

The 41-character output from Ascii85 contains letters, digits, and punctuation spanning 0x21 (!) to 0x7a (z), including characters above u (v, w, z) and double quotes ("). Because length 41 (41 % 5 == 1 and 41 % 4 == 1) cannot be produced by standard chunked Base85 or Base64, we look for printable-ASCII ciphers and variable-bit encodings: 1. ROT47 Rotation: Rotating all printable ASCII characters (33–126) by 47 positions (ROT47) transforms the 41-character string into: 2. Base91 Decoding: Every

**Expected:** RP5G?y<eC#w4hQ}qf}?xY^`RRSPs{*GS/iKbRk%;H
...
<REDACTED_FLAG>

### flag_recovery: Layer 6: Recovering the Flag via Atbash and ROT13

The output of Base91 (<REDACTED_FLAG>) preserves the curly braces, underscores, and leetspeak digits (1, 7, 0, 3, 4) of the flag while substituting the alphabetic characters. Comparing the prefix feKTH against the expected hiCTF prefix reveals the final cipher pair: Applying Atbash (a–z $\leftrightarrow$ z–a, A–Z $\leftrightarrow$ Z–A) transforms <REDACTED_FLAG> into <REDACTED_FLAG>. Applying ROT13 (a–z shifted by 13) transforms uvPGS{fu1sg1a

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Cryptography/Just Give Me The Flag Man/Just Give Me The Flag Man.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/Just%20Give%20Me%20The%20Flag%20Man/Just%20Give%20Me%20The%20Flag%20Man.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
