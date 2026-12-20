# SANS Holiday Hack Challenge '25

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F5171FFD25ABF70A`
> Repository: JoeLipinski/CTF-Writeups
> Original path: markdown/SANS Holiday Hack Challenge '25/Going in Reverse.md
> Source: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/SANS%20Holiday%20Hack%20Challenge%20'25/Going%20in%20Reverse.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Introduction 2. Setup 3. Enumeration 4. Exploitation 5. Post-Exploitation/Flag 6. Lessons Learned 7. References

## Concept

1. Introduction 2. Setup 3. Enumeration 4. Exploitation 5. Post-Exploitation/Flag 6. Lessons Learned 7. References

## Objective

Reproduce the documented solution for SANS Holiday Hack Challenge '25 and recover the flag.

## Prerequisites

- Operating System: Kali Tools Used: #CyberChef

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analyzing the BASIC Script
- Decoding with CyberChef
- Capturing the Flag

## Tools

cyberchef

## Phases

### analysis: Analyzing the BASIC Script

The relevant lines from the program: Key observations: The password check XORs each input character with 7 and compares it to ENC_PASS$ The flag decryption loop (line 85) iterates over ENC_FLAG$, XORs each character's ASCII value with 7, and prints the result The encryption/decryption are symmetric — XOR with 7 again to decrypt

Documented artifact:
20 ENC_PASS$ = "D13URKBT"
30 ENC_FLAG$ = "DSA|auhts*wkfi=dhjwubtthut+dhhkfis+hnkz"
70 IF CHR$(ASC(MID$(PASS$,I,1)) XOR 7) <> MID$(ENC_PASS$,I,1) THEN GOTO 90
85 FLAG$ = "" : FOR I = 1 TO LEN(ENC_FLAG$) : FLAG$ = FLAG$ + CHR$(ASC(MID$(ENC_FLAG$,I,1)) XOR 7) : NEXT I : PRINT FLAG$

### exploitation: Decoding with CyberChef

The decryption logic restructured: In CyberChef: 1. Input: DSA|auhts*wkfi=dhjwubtthut+dhhkfis+hnkz 2. Operation: XOR with key 7, scheme: Decimal The output reveals two potential flags — the comment in the source shows an older encrypted string, and the current ENC_FLAG$ decodes to the active flag.

Documented artifact:
For each character in ENC_FLAG$:
    output_char = ASCII(char) XOR 7

**Expected:** output reveals two potential flags — the comment in the source shows an older encrypted string, and the current ENC_FLAG$ decodes to the active flag.

### flag_recovery: Capturing the Flag

CyberChef XOR decode produces: [!success] Flag <REDACTED_FLAG>

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- XOR is a symmetric cipher: XORing with the same key twice returns the original value. Any single-key XOR cipher is trivially reversible once the key is known.
- Reading BASIC for reverse engineering: Classic BASIC programs expose their logic completely — there's no compilation or obfuscation. Line numbers, FOR/NEXT loops, and CHR$/ASC functions map directly to character-level operations.
- CyberChef for quick crypto operations: The XOR recipe in CyberChef handles character-level XOR decoding without writing any code, making it the fastest tool for simple cipher reversals.
- Comments in source reveal old values: The ' old "DSA|qnisf..." comment preserved the previous flag string — a good reminder that comments and version history can leak information.

## Source

- Repository: `JoeLipinski/CTF-Writeups`
- Path: `markdown/SANS Holiday Hack Challenge '25/Going in Reverse.md`
- Commit: `5252d88d73c4d69499573bae113eeee6ccca2699`
- URL: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/SANS%20Holiday%20Hack%20Challenge%20'25/Going%20in%20Reverse.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
