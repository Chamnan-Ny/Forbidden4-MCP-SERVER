# CTF Reverse - Platform & Framework-Specific Techniques - Intel SGX Enclave Reverse Engineering (Pwn2Win 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6757506A75F0C428`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-platforms.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#intel-sgx-enclave-reverse-engineering-pwn2win-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Intel SGX enclave .so files expose an ECALL dispatch table. The enclave logic (including key derivation) is fully reversible with IDA since SGX code is standard x86-64.

## Concept

Apply the documented Intel SGX Enclave Reverse Engineering (Pwn2Win 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Intel SGX Enclave Reverse Engineering (Pwn2Win 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Intel SGX enclave .so files expose an ECALL dispatch table. The enclave logic (including key derivation) is fully reversible with IDA since SGX code is standard x86-64.
- Intel SGX Enclave Reverse Engineering (Pwn2Win 2017)

## Tools

python

## Phases

### analysis: Recognize Intel SGX Enclave Reverse Engineering (Pwn2Win 2017)

Intel SGX enclave .so files expose an ECALL dispatch table. The enclave logic (including key derivation) is fully reversible with IDA since SGX code is standard x86-64.

### exploitation: Intel SGX Enclave Reverse Engineering (Pwn2Win 2017)

Apply the documented intel sgx enclave reverse engineering (pwn2win 2017) technique with challenge-specific parameters and inspect the result.

```python
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import cmac, ciphers

# ECDH: derive shared secret from server's P-256 public key
private_key = 
 = private_key.exchange(ec.ECDH(), server_pub_key)

# CMAC-AES-128 key derivation (per SGX attestation spec)
c = cmac.CMAC(ciphers.algorithms.AES(b'\x00' * 16))
c.update(shared_secret[:16])
sk = c.finalize()

# Decrypt flag with AES-128-GCM using derived SK
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-platforms.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#intel-sgx-enclave-reverse-engineering-pwn2win-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
