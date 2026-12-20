# Enigma

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-321E88AACB6E36F5`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/GoogleCTF/2022/crypto/Enigma/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/GoogleCTF/2022/crypto/Enigma/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

The Enigma was a collection of cryptographic ciphering machines used by Germany and its allies prior to and during WWII. This directory contains C++ code that emulates one particular Enigma machine: a 1939 M3 Enigma machine, with 3 rotor slots, rotor choices I - VIII (including the 3 Naval rotors), reflector B, and 10 plugboard pairs.

## Concept

The Enigma was a collection of cryptographic ciphering machines used by Germany and its allies prior to and during WWII. This directory contains C++ code that emulates one particular Enigma machine: a 1939 M3 Enigma machine, with 3 rotor slots, rotor choices I - VIII (including the 3 Naval rotors), reflector B, and 10 plugboard pairs.

## Objective

Reproduce the documented solution for Enigma and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Fernet files
- encrypt_modern.py

## Tools

file, sage

## Phases

### analysis: Fernet files

We understand that trying to parse ICHS AGEH IERM ITJE INZI TATJ X into ICH SAGE HIERMIT "EIN ZITAT". is a task that depends greatly on whether your team has a member who speaks German. Without one, it would be difficult even after your team has broken the Enigma. Our goal with this challenge is not to test your command of German - Bletchley Park would have simply employed German speakers for that purpose. Therefore, we have provided the original messages encrypted with the modern Fernet cipher

```bash
./encrypt_modern.py decrypt $(cat messages/may_09_2022/settings)  may_09_original
```

### analysis: `encrypt_modern.py`

Encrypts or decrypts a message using Fernet. The key is passed as a series of space-separated command-line arguments. Usage is:

```bash
./encrypt_modern.py [encrypt|decrypt] {key pieces}  output
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/GoogleCTF/2022/crypto/Enigma/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/GoogleCTF/2022/crypto/Enigma/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
