# CTF Crypto - Exotic Algebraic Structures (Part 2) - BIP39 Partial-Mnemonic Brute Force via Checksum (SECCON 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91EC9EF9F831B011`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#bip39-partial-mnemonic-brute-force-via-checksum-seccon-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Challenge provides 23 of 24 BIP39 mnemonic words (Japanese wordlist) and the target flag = md5(entropy). Each word encodes 11 bits, so the missing word costs only 2^11 = 2048 guesses. Validate each candidate by running BIP39's built-in SHA-256 checksum over the reassembled entropy — only the correct guess passes.

## Concept

Apply the documented BIP39 Partial-Mnemonic Brute Force via Checksum (SECCON 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented BIP39 Partial-Mnemonic Brute Force via Checksum (SECCON 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Challenge provides 23 of 24 BIP39 mnemonic words (Japanese wordlist) and the target flag = md5(entropy). Each word encodes 11 bits, so the missing word costs only 2^11 = 2048 guess
- BIP39 Partial-Mnemonic Brute Force via Checksum (SECCON 2018)

## Tools

python

## Phases

### analysis: Recognize BIP39 Partial-Mnemonic Brute Force via Checksum (SECCON 2018)

Challenge provides 23 of 24 BIP39 mnemonic words (Japanese wordlist) and the target flag = md5(entropy). Each word encodes 11 bits, so the missing word costs only 2^11 = 2048 guesses. Validate each candidate by running BIP39's built-in SHA-256 checksum over the reassembled entropy — only the correct guess passes.

### exploitation: BIP39 Partial-Mnemonic Brute Force via Checksum (SECCON 2018)

Apply the documented bip39 partial-mnemonic brute force via checksum (seccon 2018) technique with challenge-specific parameters and inspect the result.

```python
from mnemonic import Mnemonic
lg = Mnemonic("japanese")
known = ["...23 words..."]
for w in lg.wordlist:
    try:
        if lg.check(" ".join(known + [w])):
            entropy = lg.to_entropy(" ".join(known + [w]))
            print(md5(entropy).hexdigest())
    except Exception: pass
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#bip39-partial-mnemonic-brute-force-via-checksum-seccon-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
