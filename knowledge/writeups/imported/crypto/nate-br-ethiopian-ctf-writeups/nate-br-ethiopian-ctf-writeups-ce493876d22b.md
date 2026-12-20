# Brain Rot — Base64 + ROT13

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFDA5CFCCFC6882E`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/crypto/Brain Rot — Base64 + ROT13.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/crypto/Brain%20Rot%20—%20Base64%20+%20ROT13.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** BunaByte
**Difficulty:** 

## Description

The challenge provides a single encoded string — a cipher text styled as an "ancient stela cipher" from Addis Ababa. Two layers hide the flag: base64 encoding over a ROT13-shifted plaintext.

## Concept

The challenge provides a single encoded string — a cipher text styled as an "ancient stela cipher" from Addis Ababa. Two layers hide the flag: base64 encoding over a ROT13-shifted plaintext.

## Objective

Reproduce the documented solution for Brain Rot — Base64 + ROT13 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

1. Base64 decode Result: This looks like a flag format (oo{}) but the inner text is garbled, suggesting a Caesar cipher was applied to the original plaintext before base64 encoding. 2. Apply ROT13 ROT13 is a Caesar cipher with shift 13. Applying it to [REDACTED]: Result: The restored flag reads "[REDACTED]".

```bash
echo "[REDACTED]" | base64 -d
```

**Expected:** [REDACTED]
...
o → b    o → b    p → c    e → r    l → y
c → p    g → t    0 → 0    _ → _    v → i
5 → 5    _ → _    s → f    h → u    a → n
...
[REDACTED]

## Lessons Learned

- Base64 and ROT13 are often combined in CTF challenges.
- Always try ROT13 on decoded text that looks like it should be a flag but has garbled alphabetic characters.
- ROT13 on base64-encoded data doesn't work well because base64 uses both letters and numbers — decode first, then apply ROT13.
- ROT13 is only one member of the Caesar family; other challenges in this vault (e.g. [[The Ransom — Ransomware Note]]) use different ROT shifts, so brute-forcing all 26 is a good habit.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/crypto/Brain Rot — Base64 + ROT13.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/crypto/Brain%20Rot%20—%20Base64%20+%20ROT13.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
