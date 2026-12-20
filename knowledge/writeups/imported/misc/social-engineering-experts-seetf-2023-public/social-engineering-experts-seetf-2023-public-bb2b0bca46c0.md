# PigeonVault

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57DCE27E2A5B77E5`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/seetf-evm-infra/pigeon-vault/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/seetf-evm-infra/pigeon-vault/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

rainbowpigeon has just received a massive payout from his secret business, and he now wants to create a secure vault to store his cryptocurrency assets. To achieve this, he developed PigeonVault, and being a smart guy, he made provisions for upgrading the contract in case he detects any vulnerability in the system. Find out a way to steal his funds before he discovers any flaws in his implementation. https://github.com/aavegotchi/aavegotchi-contracts Implement a VaultFactory -> Deploy Vaults (Diamond Proxy) Using Diamond Pattern Have a DAOFacet where users can push proposals for the ecosystem -> flashLoan(?) to get huge gov token -> potentially malicious proposal where func sig will collide with another, potentially call the malicious func sig that matches a non-malicious function that was already deployed -> then call to change owner to solve or sth

## Concept

rainbowpigeon has just received a massive payout from his secret business, and he now wants to create a secure vault to store his cryptocurrency assets. To achieve this, he developed PigeonVault, and being a smart guy, he made provisions for upgrading the contract in case he detects any vulnerability in the system. Find out a way to steal his funds before he discovers any flaws in his implementation. https://github.com/aavegotchi/aavegotchi-contracts Implement a VaultFactory -> Deploy Vaults (Diamond Proxy) Using Diamond Pattern Have a DAOFacet where users can push proposals for the ecosystem -> flashLoan(?) to get huge gov token -> potentially malicious proposal where func sig will collide with another, potentially call the malicious func sig that matches a non-malicious function that was already deployed -> then call to change owner to solve or sth

## Objective

Reproduce the documented solution for PigeonVault and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
struct DiamondStorage {
        // function selector => facet address and selector position in selectors array
        mapping(bytes4 => FacetAddressAndSelectorPosition) facetAddressAndSelectorPosition;
        bytes4[] selectors;
        mapping(bytes4 => bool) supportedInterfaces;
        // owner of the contract
        address contractOwner;
    }

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/seetf-evm-infra/pigeon-vault/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/seetf-evm-infra/pigeon-vault/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
