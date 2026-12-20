# Backdoor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45409E345E757A92`
> Repository: Dvd848/CTFs
> Original path: 2024_GoogleCTF_BQ/Backdoor.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/Backdoor.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2024 GoogleCTF BQ
**Difficulty:** 

## Description

The codebase appears strangely hospitable. Some doors are open when they shouldn't be. Find the hidden passages and see who's been sneaking in. Several files were included: B2SUM build.sh chal.cc goodbye_message hello_message utils.cc utils.h test_decrypt.i test_encrypt.i flag

## Concept

The codebase appears strangely hospitable. Some doors are open when they shouldn't be. Find the hidden passages and see who's been sneaking in. Several files were included: B2SUM build.sh chal.cc goodbye_message hello_message utils.cc utils.h test_decrypt.i test_encrypt.i flag

## Objective

Reproduce the documented solution for Backdoor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, objdump, file

## Phases

### exploitation: Solution

This is a sneaky challenge, credit to zVaz for cracking it! What we have here is a simple encryption/decryption utility. To use it, we must first build it using the provided build.sh script: This first runs some tests using a debug version to test that the program input/output is as expected, the finally creates the release version of the utility available under chal. We encrypt by wrapping the payload with encrypt and EOF: Then, decrypt (well, kind-of...) by using decrypt instead: We know from

```bash
┌──(user@kali3)-[/media/sf_CTFs/google/Backdoor]
└─$ ./build.sh
=== MAKING CLEAN BUILD ===
=== BUILDING DEBUG VERSION FOR TESTING ===
=== BUILDING RELEASE VERSION ===
=== REMOVING TEMPORARY FILES ===
=== DONE: BINARY BUILT AT chal ===
```

**Expected:** encrypt
bcckdooorX4flag
EOF

### exploitation: Solution (command 2)

This is a sneaky challenge, credit to zVaz for cracking it! What we have here is a simple encryption/decryption utility. To use it, we must first build it using the provided build.sh script: This first runs some tests using a debug version to test that the program input/output is as expected, the finally creates the release version of the utility available under chal. We encrypt by wrapping the payload with encrypt and EOF: Then, decrypt (well, kind-of...) by using decrypt instead: We know from

```bash
┌──(user@kali3)-[/media/sf_CTFs/google/Backdoor]
└─$ ./chal
# ENTER COMMAND ("encrypt" TO ENCRYPT, "decrypt" TO DECRYPT; FOLLOWED BY DATA; "EOF" TO END):
encrypt
TEST
EOF
rcqr(cmd
# THANKS FOR USING OUR SERVICE!
```

**Expected:** encrypt
bcckdooorX4flag
EOF

### exploitation: Solution (command 3)

This is a sneaky challenge, credit to zVaz for cracking it! What we have here is a simple encryption/decryption utility. To use it, we must first build it using the provided build.sh script: This first runs some tests using a debug version to test that the program input/output is as expected, the finally creates the release version of the utility available under chal. We encrypt by wrapping the payload with encrypt and EOF: Then, decrypt (well, kind-of...) by using decrypt instead: We know from

```bash
┌──(user@kali3)-[/media/sf_CTFs/google/Backdoor]
└─$ ./chal
# ENTER COMMAND ("encrypt" TO ENCRYPT, "decrypt" TO DECRYPT; FOLLOWED BY DATA; "EOF" TO END):
decrypt
rcqr(cmd
EOF
TEST
EOF�'1(
# THANKS FOR USING OUR SERVICE!
```

**Expected:** encrypt
bcckdooorX4flag
EOF

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_GoogleCTF_BQ/Backdoor.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/Backdoor.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
