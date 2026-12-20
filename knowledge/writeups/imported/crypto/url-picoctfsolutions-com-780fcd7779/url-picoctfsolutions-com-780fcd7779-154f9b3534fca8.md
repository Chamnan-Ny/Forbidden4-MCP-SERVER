# rsa oracle picoCTF 2024 Solution - picoctf 2024 rsa oracle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09D655AB3E9987B9`
> Repository: url/picoctfsolutions-com-780fcd7779
> Original path: https://picoctfsolutions.com/picoctf-2024-rsa-oracle
> Source: https://picoctfsolutions.com/picoctf-2024-rsa-oracle
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Can you abuse the oracle? An attacker was able to intercept communications between a bank and a fintech company. They managed to get the message (ciphertext) and the password that was used to encrypt the message. After some intensive reconassainance they found out that the bank has an oracle that was used to encrypt the password and can be found here nc titan.picoctf.net . Decrypt the password and use it to decrypt the message. The oracle can decrypt anything except the password.

## Concept

Can you abuse the oracle? An attacker was able to intercept communications between a bank and a fintech company. They managed to get the message (ciphertext) and the password that was used to encrypt the message. After some intensive reconassainance they found out that the bank has an oracle that was used to encrypt the password and can be found here nc titan.picoctf.net . Decrypt the password and use it to decrypt the message. The oracle can decrypt anything except the password.

## Objective

Apply the documented picoctf 2024 rsa oracle technique when a challenge shows the same pattern.

## Prerequisites

- RSA CalculatorDecrypt RSA ciphertexts, factor n from the sum of primes, or generate key parameters. Handles arbitrarily large BigInt values.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Can you abuse the oracle? An attacker was able to intercept communications between a bank and a fintech company. They managed to get the message (ciphertext) and the password that
- picoctf 2024 rsa oracle

## Tools

wget, netcat

## Phases

### analysis: Recognize picoctf 2024 rsa oracle

Can you abuse the oracle? An attacker was able to intercept communications between a bank and a fintech company. They managed to get the message (ciphertext) and the password that was used to encrypt the message. After some intensive reconassainance they found out that the bank has an oracle that was used to encrypt the password and can be found here nc titan.picoctf.net . Decrypt the password and use it to decrypt the message. The oracle can decrypt anything except the password.

### exploitation: picoctf 2024 rsa oracle

Apply the documented picoctf 2024 rsa oracle technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c_titan/148/secret.enc
 &&
\

wget
 https://artifacts.picoctf.net/c_titan/148/password.enc
 &&
\

nc
 titan.picoctf.net
```

## Source

- Repository: `url/picoctfsolutions-com-780fcd7779`
- Path: `https://picoctfsolutions.com/picoctf-2024-rsa-oracle`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2024-rsa-oracle

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
