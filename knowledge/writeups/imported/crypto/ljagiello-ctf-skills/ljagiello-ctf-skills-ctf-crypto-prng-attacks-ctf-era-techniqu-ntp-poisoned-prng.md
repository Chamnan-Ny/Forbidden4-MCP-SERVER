# CTF Crypto - PRNG Attacks (CTF-Era Techniques) - NTP-Poisoned PRNG State Leak via UUID XOR (RuCTFe 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EBD4EC1E5A6FD4E8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#ntp-poisoned-prng-state-leak-via-uuid-xor-ructfe-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server derives UUIDs as uuid = time ^ hash_state. Register a user with a custom NTP endpoint returning 0x00; the returned UUID now equals hash_state directly. Future UUIDs are predictable: target_uuid ^ hash_state = required_timestamp.

## Concept

Apply the documented NTP-Poisoned PRNG State Leak via UUID XOR (RuCTFe 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented NTP-Poisoned PRNG State Leak via UUID XOR (RuCTFe 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Server derives UUIDs as uuid = time ^ hash_state. Register a user with a custom NTP endpoint returning 0x00; the returned UUID now equals hash_state directly. Future UUIDs are pred
- NTP-Poisoned PRNG State Leak via UUID XOR (RuCTFe 2018)

## Tools

python

## Phases

### analysis: Recognize NTP-Poisoned PRNG State Leak via UUID XOR (RuCTFe 2018)

Server derives UUIDs as uuid = time ^ hash_state. Register a user with a custom NTP endpoint returning 0x00; the returned UUID now equals hash_state directly. Future UUIDs are predictable: target_uuid ^ hash_state = required_timestamp.

### exploitation: NTP-Poisoned PRNG State Leak via UUID XOR (RuCTFe 2018)

Apply the documented ntp-poisoned prng state leak via uuid xor (ructfe 2018) technique with challenge-specific parameters and inspect the result.

```python
# 1. Point the server at attacker-controlled NTP that returns 0
# 2. Register; received UUID == internal state
# 3. For desired uuid, compute needed timestamp = uuid ^ state
# 4. Send the crafted timestamp and read the message
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#ntp-poisoned-prng-state-leak-via-uuid-xor-ructfe-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
