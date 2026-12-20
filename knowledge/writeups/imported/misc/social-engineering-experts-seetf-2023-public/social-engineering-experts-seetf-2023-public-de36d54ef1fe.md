# Murky SEE Pass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF2468790A7D9B38`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/seetf-evm-infra/murky-seepass/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/seetf-evm-infra/murky-seepass/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

The SEE team has a list of special NFTs that are only allowed to be minted. Find out which one its allowed!

## Concept

The SEE team has a list of special NFTs that are only allowed to be minted. Find out which one its allowed!

## Objective

Reproduce the documented solution for Murky SEE Pass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Misconfiguration and mistake by the Developers. A basic use of finding the private merkleRoot variable in the contract. Since we are using a custom MerkleRoot library, there might be a mistake. The MerkleRoot does not hash the leaf node correctly and thus we can find the merkleRoot and make sure that the leaf == merkleRoot. The user then can just claim the NFT.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/seetf-evm-infra/murky-seepass/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/seetf-evm-infra/murky-seepass/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
