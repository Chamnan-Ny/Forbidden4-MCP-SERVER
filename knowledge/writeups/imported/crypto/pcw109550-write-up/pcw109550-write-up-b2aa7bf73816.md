# NeutronMail Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-604A661D1C629535`
> Repository: pcw109550/write-up
> Original path: 2022/Lake/NeutronMail/README.md
> Source: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/Lake/NeutronMail/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2022
**Difficulty:** 

## Description

After getting hacked, the *organizers* of the CTF created a new and more secure account. You were able to intercept this PGP encrypted e-mail. Can you decrypt it? flag.eml

## Concept

Lets get subkey's public modulus, using https://cirw.in/gpg-decoder, and take gcds. We get a nontrivial factor! Not enough entropy was given while key generation. See factor.py to get actual numbers and get juicy p, q, d, and u.

## Objective

Reproduce the documented solution for NeutronMail Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What we have
- Patch pgpy to decrypt

## Phases

### analysis: What we have

Our goal is to decipher encrypted PGP message. Lets first store the encrypted message at msg.enc. Lots of information embedded at email header. We know that the receiver is using protonmail, and receiver's name and email address: epfl-ctf-admin2@protonmail.com. We get receiver's public key protonmail's public key GET api. Locate at epfl-ctf-admin2.asc. Lets inspect epfl-ctf-admin2.asc. Feed it to this awesome tool: https://cirw.in/gpg-decoder. It shows that public key algorithm is publicKeyAlgor

```bash
cat epfl-ctf-admin2.asc | gpg --with-colons --import-options import-show --dry-run --import
```

**Expected:** shows that public key algorithm is publicKeyAlgorithm: "RSA (Encrypt or Sign) (0x1)", with public modulus having bit len 4096, and e be 0x10001.

### exploitation: Patch pgpy to decrypt

The hardest part of this challenge. We need to use our private numbers to decrypt. Lets patch this pgpy which seems to be unmaintained. Two thing to patch: 1. Make pgpy.PGPKey.new(PubKeyAlgorithm.RSAEncryptOrSign, 4096) be created based on factored results: p, q, d, and u. 2. Match signature: 2461439C55F8627A. pgpy will complain when newly generated key's signature and encrypted message's signature mismatches. Extract signature using https://cirw.in/gpg-decoder, and patch the library. We do all

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `pcw109550/write-up`
- Path: `2022/Lake/NeutronMail/README.md`
- Commit: `a0f35e8a326e930238e72df933284fc14513e9e6`
- URL: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/Lake/NeutronMail/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
