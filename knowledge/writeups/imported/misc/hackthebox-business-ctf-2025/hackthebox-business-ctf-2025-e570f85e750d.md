# Spectral

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A618093D35F3C4B7`
> Repository: hackthebox/business-ctf-2025
> Original path: blockchain/Spectral/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/blockchain/Spectral/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

A new nuclear power plant called "VCNK" has been built in Volnaya, and the dominance of the energy lobby is now stronger than ever. You have been assigned to Operation "Blockout" and your mission is to find a way to disrupt the power plant to slow them down. See you in the dark!

## Concept

A new nuclear power plant called "VCNK" has been built in Volnaya, and the dominance of the energy lobby is now stronger than ever. You have been assigned to Operation "Blockout" and your mission is to find a way to disrupt the power plant to slow them down. See you in the dark!

## Objective

Reproduce the documented solution for Spectral and recover the flag.

## Prerequisites

- The Setup.sol contract, as common for blockchain challenges, simply instantiates a fresh VCNK contract and implements the isSolved function used by the server to check if the challenge's solve criteria are met. The requirements are that the ControlUnit status of the VCNK contract is set to CU_STATUS_EMERGENCY.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic understanding of Solidity and smart contracts
- Interaction with smart contracts
- Basic understanding of reentrancy attacks

## Tools

file

## Phases

### analysis: `Setup.sol`

The Setup.sol contract, as common for blockchain challenges, simply instantiates a fresh VCNK contract and implements the isSolved function used by the server to check if the challenge's solve criteria are met. The requirements are that the ControlUnit status of the VCNK contract is set to CU_STATUS_EMERGENCY.

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.29;

import { VCNK } from "./VCNK.sol";

contract Setup {
    VCNK public TARGET;

    event DeployedTarget(address at);

    constructor() {
        TARGET = new VCNK();
        emit DeployedTarget(address(TARGET));
    }

    function isSolved() public view returns (bool) {
        uint8 CU_STATUS_EMERGENCY = 3;
        (uint8 status, , , ) = TARGET.controlUnit();
        return status == CU_STATUS_EMERGENCY;
    }
}
```

### analysis: Prague/Electra (Pectra) hardfork

First of all, an important detail is that in the foundry.toml file, the VCNK contract is set to be deployed with the "Prague" hardfork. "Prague" and "Electra" were supposed to be two different upgrades for Ethereum, but they were merged into one upgrade called "Pectra". The Pectra upgrade includes updates to both the execution layer and the consensus layer of the Ethereum network. One of the most relevant changes in this upgrade is the implementation of EIP-7702, which allows user accounts (EOA)

**Expected:** [profile.default]
src = "src"
out = "out"
libs = ["lib"]
evm_version = "prague"

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `blockchain/Spectral/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/blockchain/Spectral/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
