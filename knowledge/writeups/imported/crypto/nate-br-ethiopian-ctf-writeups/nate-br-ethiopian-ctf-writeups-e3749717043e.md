# The Ransom — Ransomware Note

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3A5EA10037AFEB08`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/crypto/The Ransom — Ransomware Note.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/crypto/The%20Ransom%20—%20Ransomware%20Note.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** —
**Difficulty:** 

## Description

A ZIP archive contains a typical ransomware note. Among the threat-actor drama, the "unique decryption key" is a Caesar-shifted flag. Brute-forcing the shift reveals it.

## Concept

A ZIP archive contains a typical ransomware note. Among the threat-actor drama, the "unique decryption key" is a Caesar-shifted flag. Brute-forcing the shift reveals it.

## Objective

Reproduce the documented solution for The Ransom — Ransomware Note and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Solution

## Tools

file

## Phases

### recon: Reconnaissance

1. Extract the ZIP This yields a single file: RANSOM_NOTE.txt (5975 bytes). 2. Examine the ransom note Reading the file reveals a typical ransomware message. The note includes: ASCII art banner reading "Ph4nt0mCrypt" and "CRYPT" Bitcoin wallet address: bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh Contact email: ph4nt0mcrypt@pr0t0nmail.ch A "Decryption Key" used for payment verification

```bash
unzip RANSOM_NOTE.zip
```

**Expected:** reveals a typical ransomware message.

### exploitation: Solution

1. Locate the obfuscated key. On line 55 of the note, the "unique decryption key" is displayed: The prefix [REDACTED] does not match any standard flag format, suggesting the text has been obfuscated with a substitution cipher. 2. Apply the Caesar cipher (ROT-8). Brute-forcing all 26 ROT shifts on the key reveals a readable result at ROT-8 (shift backwards by 8 positions): ROT-8 cleanly decodes to: Which reads as "[REDACTED]" in leetspeak. 3. Verify. No hidden data, trailing spaces, or steganogra

**Expected:** [REDACTED]
...
[REDACTED]

## Lessons Learned

- Ransomware notes are a rich source of CTF content — wallets, emails, and "decryption keys" are all fair game for hiding data.
- When a flag-like string doesn't match the expected format, brute-force all 26 Caesar shifts (ROT-1 through ROT-25) instead of guessing one.
- The BB{...}/bb{...} prefix is a reliable anchor: shift until the prefix itself decodes to a known flag format.
- Caesar ciphers appear throughout this vault — compare with [[Addis Ababa Stela — Base64 + ROT13]] (ROT13 over base64).

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/crypto/The Ransom — Ransomware Note.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/crypto/The%20Ransom%20—%20Ransomware%20Note.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
