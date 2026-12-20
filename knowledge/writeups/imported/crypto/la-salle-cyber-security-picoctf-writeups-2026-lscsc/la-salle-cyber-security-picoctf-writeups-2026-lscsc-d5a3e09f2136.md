# Shared Secrets

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86FA546F4C86D236`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: Cryptography/shared_secrets.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Cryptography/shared_secrets.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

A message was encrypted using a shared secret... but it looks like one side of the exchange leaked something. Can you piece together the secret and get the flag?

## Concept

The provided encryption.py script shows a simplified Diffie-Hellman key exchange being used to generate a shared secret. The public parameters are: The server generates a secret: The client generates a secret: <REDACTED_SECRET> in Diffie-Hellman: Client sends B Server sends A Both compute: However, the challenge leaks b, the client’s private key. This allows us to compute the shared secret directly.

## Objective

Reproduce the documented solution for Shared Secrets and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Initial Analysis (command 3)
- Recovering the Shared Secret

## Tools

python

## Phases

### analysis: Initial Analysis

The provided encryption.py script shows a simplified Diffie-Hellman key exchange being used to generate a shared secret. The public parameters are: The server generates a secret: The client generates a secret: <REDACTED_SECRET> in Diffie-Hellman: Client sends B Server sends A Both compute: However, the challenge leaks b, the client’s private key. This allows us to compute the shared secret directly.

Documented artifact:
g = 2
p = large prime

**Expected:** shows a simplified Diffie-Hellman key exchange being used to generate a shared secret.

### analysis: Initial Analysis (command 2)

The provided encryption.py script shows a simplified Diffie-Hellman key exchange being used to generate a shared secret. The public parameters are: The server generates a secret: The client generates a secret: <REDACTED_SECRET> in Diffie-Hellman: Client sends B Server sends A Both compute: However, the challenge leaks b, the client’s private key. This allows us to compute the shared secret directly.

Documented artifact:
a = random integer
A = g^a mod p

**Expected:** shows a simplified Diffie-Hellman key exchange being used to generate a shared secret.

### analysis: Initial Analysis (command 3)

The provided encryption.py script shows a simplified Diffie-Hellman key exchange being used to generate a shared secret. The public parameters are: The server generates a secret: The client generates a secret: <REDACTED_SECRET> in Diffie-Hellman: Client sends B Server sends A Both compute: However, the challenge leaks b, the client’s private key. This allows us to compute the shared secret directly.

Documented artifact:
b = (provided in the script)
B = g^b mod p

**Expected:** shows a simplified Diffie-Hellman key exchange being used to generate a shared secret.

### exploitation: Recovering the Shared Secret

The shared key is computed as: Once we compute this value, it is used to encrypt the flag. The encryption method in the script is a simple XOR: This means every byte of the flag is XORed with the same key byte. The key byte is:

Documented artifact:
shared = A^b mod p

**Expected:** shared % 256

### exploitation: Recovering the Shared Secret (command 2)

The shared key is computed as: Once we compute this value, it is used to encrypt the flag. The encryption method in the script is a simple XOR: This means every byte of the flag is XORed with the same key byte. The key byte is:

Documented artifact:
enc = bytes([x ^ (shared % 256) for x in flag])

**Expected:** shared % 256

## Lessons Learned

- Diffie-Hellman relies on keeping private keys secret
- If one private key leaks, the shared secret can be computed
- Even strong cryptography fails if secrets are exposed

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `Cryptography/shared_secrets.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Cryptography/shared_secrets.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
