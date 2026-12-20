# Pragyan CTF 2015: Fast and Furious

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68CCD565FE318696`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/android/fast_and_furious/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/android/fast_and_furious/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by polym After decompiling the fast.apk application file, we detect a hardcoded string, 65544231587a52794d3138316458417a636c396d4e44553343673d3d, in Main.java. Converting this Hex string to an ASCII string, we get eTB1XzRyM181dXAzcl9mNDU3Cg=, which is a base64 encoded string. Base64 Decoding this string results in the flag: The flag is y0u_4r3_5up3r_f457.

## Concept

by polym After decompiling the fast.apk application file, we detect a hardcoded string, 65544231587a52794d3138316458417a636c396d4e44553343673d3d, in Main.java. Converting this Hex string to an ASCII string, we get eTB1XzRyM181dXAzcl9mNDU3Cg=, which is a base64 encoded string. Base64 Decoding this string results in the flag: The flag is y0u_4r3_5up3r_f457.

## Objective

Reproduce the documented solution for Pragyan CTF 2015: Fast and Furious and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

by polym After decompiling the fast.apk application file, we detect a hardcoded string, 65544231587a52794d3138316458417a636c396d4e44553343673d3d, in Main.java. Converting this Hex string to an ASCII string, we get eTB1XzRyM181dXAzcl9mNDU3Cg=, which is a base64 encoded string. Base64 Decoding this string results in the flag: The flag is y0u_4r3_5up3r_f457.

```bash
base64 --decode <<< 'eTB1XzRyM181dXAzcl9mNDU3Cg='
y0u_4r3_5up3r_f457
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/android/fast_and_furious/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/android/fast_and_furious/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
