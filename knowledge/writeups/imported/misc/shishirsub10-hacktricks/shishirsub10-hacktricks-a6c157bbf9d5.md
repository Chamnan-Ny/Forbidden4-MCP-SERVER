# Bitcoin Privacy Atacks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D742D7E501655513`
> Repository: shishirsub10/hacktricks
> Original path: blockchain/blockchain-and-crypto-currencies/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/blockchain/blockchain-and-crypto-currencies/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Concept

Smart Contracts are defined as programs that execute on a blockchain when certain conditions are met, automating agreement executions without intermediaries. Decentralized Applications (dApps) build upon smart contracts, featuring a user-friendly front-end and a transparent, auditable back-end. Tokens & Coins differentiate where coins serve as digital money, while tokens represent value or ownership in specific contexts. Utility Tokens grant access to services, and Security Tokens signify asset ownership. DeFi stands for Decentralized Finance, offering financial services without central authorities. DEX and DAOs refer to Decentralized Exchange Platforms and Decentralized Autonomous Organizat

## Objective

Reproduce the documented solution for Bitcoin Privacy Atacks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exact Payment Amounts: Transactions without change are likely between two addresses owned by the same user.
- Round Numbers: A round number in a transaction suggests it's a payment, with the non-round output likely being the change.
- Wallet Fingerprinting: Different wallets have unique transaction creation patterns, allowing analysts to identify the software used and potentially the change address.
- Amount & Timing Correlations: Disclosing transaction times or amounts can make transactions traceable.

## Phases

### analysis: Example

If adding more inputs makes the change output larger than any single input, it can confuse the heuristic.

```bash
2 btc --> 4 btc
3 btc     1 btc
```

**Expected:** output larger than any single input, it can confuse the heuristic.

### analysis: PayJoin

A variant of CoinJoin, PayJoin (or P2EP), disguises the transaction among two parties (e.g., a customer and a merchant) as a regular transaction, without the distinctive equal outputs characteristic of CoinJoin. This makes it extremely hard to detect and could invalidate the common-input-ownership heuristic used by transaction surveillance entities. Transactions like the above could be PayJoin, enhancing privacy while remaining indistinguishable from standard bitcoin transactions. The utilizatio

Documented artifact:
2 btc --> 3 btc
5 btc     4 btc

**Expected:** outputs characteristic of CoinJoin.

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `blockchain/blockchain-and-crypto-currencies/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/blockchain/blockchain-and-crypto-currencies/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
