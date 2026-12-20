---
id: challenge-britisih-scientific-9ed817
name: Britisih Scientific
description: Since I know that Charles signs his name, I checked the lenghts of the two strings:
category: crypto
triggers: [britisih scientific, xor, unknown, britisih, scientific]
tools: [strings]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-neton-writeups-2021-acce9ead973a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [dcode]
---
# Britisih Scientific

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-neton-writeups-2021-acce9ead973a.json` (`TECH-5E4675D877A79442`)
**Source validation:** `imported`

## When to use

- Britisih Scientific
- xor
- Unknown

## Steps

### 1. Ciphertext analysis

Since I know that Charles signs his name, I checked the lenghts of the two strings: Documented artifact: C -> Q h -> R a -> R r -> X l -> D e -> R s -> P -> C W -> K h -> E e -> S a -> R t -> S s -> N t -> S o -> W n -> W e -> Y

**Expected:** QRRXDRPCKESRSNSWWY Charles Wheatstone ... The Playfair is thus significantly harder to break since the frequency analysis....

### 2. Playfair cipher

The thing we need to do is generate the table used for ecnryption. And we might be able to do this with his name. First we need to remove duplicates of letters: I omitted J for I as you usually exchange one of the two. And putting it against the ciphertext QRRXDRPCKESRSNSWWY: Documented artifact: <REDACTED_FLAG>

**Expected:** Charles Wheatstone CHARLES WTON ... PLAYFAIRISTHEBESTX

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
