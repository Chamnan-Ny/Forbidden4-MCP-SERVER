# Hash Length Extension Attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8AD533FECF7FB007`
> Repository: shishirsub10/hacktricks
> Original path: crypto-and-stego/hash-length-extension-attack.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/crypto-and-stego/hash-length-extension-attack.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Imagine a server which is signing some data by appending a secret to some known clear text data and then hashing that data. If you know: The length of the secret (this can be also bruteforced from a given length range) The clear text data The algorithm (and it's vulnerable to this attack) The padding is known Usually a default one is used, so if the other 3 requirements are met, this also is The padding vary depending on the length of the secret+data, that's why the length of the secret is needed Then, it's possible for an attacker to append data and generate a valid signature for the previous data + appended data.

## Concept

Imagine a server which is signing some data by appending a secret to some known clear text data and then hashing that data. If you know: The length of the secret (this can be also bruteforced from a given length range) The clear text data The algorithm (and it's vulnerable to this attack) The padding is known Usually a default one is used, so if the other 3 requirements are met, this also is The padding vary depending on the length of the secret+data, that's why the length of the secret is needed Then, it's possible for an attacker to append data and generate a valid signature for the previous data + appended data.

## Objective

Reproduce the documented solution for Hash Length Extension Attack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Summary of the attack

## Phases

### exploitation: Summary of the attack

Imagine a server which is signing some data by appending a secret to some known clear text data and then hashing that data. If you know: The length of the secret (this can be also bruteforced from a given length range) The clear text data The algorithm (and it's vulnerable to this attack) The padding is known Usually a default one is used, so if the other 3 requirements are met, this also is The padding vary depending on the length of the secret+data, that's why the length of the secret is neede

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `crypto-and-stego/hash-length-extension-attack.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/crypto-and-stego/hash-length-extension-attack.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
