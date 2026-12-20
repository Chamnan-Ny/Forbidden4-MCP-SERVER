# m00nwalk2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-205AA11651D72003`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/m00nwalk2.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/m00nwalk2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Revisit the last transmission. We think this transmission contains a hidden message. There are also some clues clue 1, clue 2, clue 3.

## Concept

Revisit the last transmission. We think this transmission contains a hidden message. There are also some clues clue 1, clue 2, clue 3.

## Objective

Reproduce the documented solution for m00nwalk2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)

## Tools

file, steghide

## Phases

### exploitation: Solution:

This is a follow-up challenge to m00nwalk. We receive the same transmission as before, and three clues: The decode process is the same as before, with the single difference of having to chose "Auto" as the mode, instead of "Scottie 1". We get three clues: Searching for "Alan Eliasen the Future Boy" brings us to this page, which talks about Steganography Tools. These pages use the steghide program to perform steganography, and the files generated are fully compatible with steghide. So, let's use

```bash
root@kali:/media/sf_CTFs/pico/m00nwalk2# ls *.wav
clue1.wav  clue2.wav  clue3.wav  message.wav
root@kali:/media/sf_CTFs/pico/m00nwalk2# diff message.wav ../m00nwalk/message.wav
root@kali:/media/sf_CTFs/pico/m00nwalk2#
```

### exploitation: Solution: (command 2)

This is a follow-up challenge to m00nwalk. We receive the same transmission as before, and three clues: The decode process is the same as before, with the single difference of having to chose "Auto" as the mode, instead of "Scottie 1". We get three clues: Searching for "Alan Eliasen the Future Boy" brings us to this page, which talks about Steganography Tools. These pages use the steghide program to perform steganography, and the files generated are fully compatible with steghide. So, let's use

```bash
root@kali:/media/sf_CTFs/pico/m00nwalk2# steghide extract -sf message.wav -p hidden_stegosaurus
wrote extracted data to "steganopayload12154.txt".
root@kali:/media/sf_CTFs/pico/m00nwalk2# cat steganopayload12154.txt
<REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/m00nwalk2.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/m00nwalk2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
