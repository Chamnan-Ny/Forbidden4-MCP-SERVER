---
id: challenge-bitcoin-privacy-atacks-687dee
name: Bitcoin Privacy Atacks
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.
category: stego
triggers: [bitcoin privacy atacks, general, unknown, bitcoin, privacy, atacks]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-260e4d3c7778
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Bitcoin Privacy Atacks

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-260e4d3c7778.json` (`TECH-C673F77962AC8C29`)
**Source validation:** `imported`

## When to use

- Bitcoin Privacy Atacks
- general
- Unknown

## Steps

### 1. Example

If adding more inputs makes the change output larger than any single input, it can confuse the heuristic.

```bash
2 btc --> 4 btc
3 btc     1 btc
```

**Expected:** output larger than any single input, it can confuse the heuristic.

### 2. PayJoin

A variant of CoinJoin, PayJoin (or P2EP), disguises the transaction among two parties (e.g., a customer and a merchant) as a regular transaction, without the distinctive equal outputs characteristic of CoinJoin. This makes it extremely hard to detect and could invalidate the common-input-ownership heuristic used by transaction surveillance entities. Transactions like the above could be PayJoin, enhancing privacy while remaining indistinguishable from standard bitcoin transactions. The utilizatio Documented artifact: 2 btc --> 3 btc 5 btc 4 btc

**Expected:** outputs characteristic of CoinJoin.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
