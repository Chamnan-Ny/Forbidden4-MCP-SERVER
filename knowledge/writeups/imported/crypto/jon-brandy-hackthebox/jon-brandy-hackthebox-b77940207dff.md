# Weak RSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B9B1A6D76C9E86FE`
> Repository: jon-brandy/hackthebox
> Original path: Categories/Cryptography/Weak RSA/README.md
> Source: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Cryptography/Weak%20RSA/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Can you decrypt the message and get the flag?

## Concept

Can you decrypt the message and get the flag?

## Objective

Reproduce the documented solution for Weak RSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- STEPS:
- STEPS: (command 2)
- STEPS: (command 3)
- FLAG

## Tools

file, openssl

## Phases

### analysis: STEPS:

1. First, unzip the .zip file given. RESULT 2. For this solution i used RsaCtfTool. RESULT 3. Dunno why we didn't get any output, let's try another way by get the private key first and save it to a file named key.pri. GET THE PRIVATE KEY FIRST. 4. To get the flag run this payload: RESULT 5. Got the flag!

```bash
./RsaCtfTool.py --publickey ./key.pub --uncipherfile ./flag.enc
```

**Expected:** output, let's try another way by get the private key first and save it to a file named key.

### analysis: STEPS: (command 2)

1. First, unzip the .zip file given. RESULT 2. For this solution i used RsaCtfTool. RESULT 3. Dunno why we didn't get any output, let's try another way by get the private key first and save it to a file named key.pri. GET THE PRIVATE KEY FIRST. 4. To get the flag run this payload: RESULT 5. Got the flag!

```bash
./RsaCtfTool.py --publickey ./key.pub --private
```

**Expected:** output, let's try another way by get the private key first and save it to a file named key.

### analysis: STEPS: (command 3)

1. First, unzip the .zip file given. RESULT 2. For this solution i used RsaCtfTool. RESULT 3. Dunno why we didn't get any output, let's try another way by get the private key first and save it to a file named key.pri. GET THE PRIVATE KEY FIRST. 4. To get the flag run this payload: RESULT 5. Got the flag!

```bash
openssl pkeyutl -in flag.enc -out flag.txt -decrypt -inkey key.pri
```

**Expected:** output, let's try another way by get the private key first and save it to a file named key.

### flag_recovery: FLAG

Perform the documented FLAG step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `jon-brandy/hackthebox`
- Path: `Categories/Cryptography/Weak RSA/README.md`
- Commit: `cb653705b9b2151d2446632c9c22f19e97d2ae29`
- URL: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Cryptography/Weak%20RSA/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
