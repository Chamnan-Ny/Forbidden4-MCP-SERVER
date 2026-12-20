# Enlistment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9EE50E93E134631D`
> Repository: hackthebox/business-ctf-2025
> Original path: blockchain/Enlistment/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/blockchain/Enlistment/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Task Force Phoenix is mobilizing to counter the growing cyber threat of Operation Blackout. Applications are now open for enlistment in the Blockchain Security Unit. I've heard that you are a good one Agent P. huh? I don't like to talk much but to me it looks like one of those once-in-a-lifetime opportunities...

## Concept

Task Force Phoenix is mobilizing to counter the growing cyber threat of Operation Blackout. Applications are now open for enlistment in the Blockchain Security Unit. I've heard that you are a good one Agent P. huh? I don't like to talk much but to me it looks like one of those once-in-a-lifetime opportunities...

## Objective

Reproduce the documented solution for Enlistment and recover the flag.

## Prerequisites

- Having a Setup.sol contract in blockchain challenges is a common pattern. This smart contract is usually needed for: 1) deploying the target contract (the actual challenge) 2) providing a checker as an external function to verify solve requirements are met In this case, the Setup contract deploys the Enlistment contract and provides the isSolved() function to check if the player is "enlisted". In

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic understanding of Solidity and smart contracts

## Tools

curl, netcat, python

## Phases

### analysis: `Setup.sol`

Having a Setup.sol contract in blockchain challenges is a common pattern. This smart contract is usually needed for: 1) deploying the target contract (the actual challenge) 2) providing a checker as an external function to verify solve requirements are met In this case, the Setup contract deploys the Enlistment contract and provides the isSolved() function to check if the player is "enlisted". In that case, the player address is just the same address passed earlier in the TCP connection when the

```solidity
// SPDX-License-Identifier: MIT

pragma solidity ^0.8.29;

import { Enlistment } from "./Enlistment.sol";

contract Setup {
    Enlistment public TARGET;
    address public player;

    event DeployedTarget(address at);

    constructor(address _player, bytes32 _key) {
        TARGET = new Enlistment(_key);
        player = _player;
        emit DeployedTarget(address(TARGET));
    }

    function isSolved() public view returns (bool) {
        return TARGET.enlisted(player); 
    }
}
```

### analysis: `Enlistment.sol`

The Enlistment contract is the actual challenge. Even for someone who is not familiar with Solidity, the logic should be pretty straightforward. The constructor is called once on contract initialization and takes a bytes32 key and splits it into two bytes16 variables: publicKey and privateKey. The enlist() function takes a _proofHash as input and checks if it is equal to the keccak256 hash (common hashing function for EVM contracts) of the public and private keys concatenated. If the hash is val

Documented artifact:
// SPDX-License-Identifier: MIT

pragma solidity ^0.8.29;

contract Enlistment {
    bytes16 public publicKey;
    bytes16 private privateKey;
    mapping(address => bool) public enlisted;
    
    constructor(bytes32 _key) {
        publicKey = bytes16(_key);
        privateKey = <REDACTED_SECRET> << (16*8));
    }

    function enlist(bytes32 _proofHash) public {
        bool authorized = _proofHash == keccak256(abi.encodePacked(publicKey, privateKey));
        require(authorized, "Invalid proof hash");
        enlisted[msg.sender] = true;
    }
}

### analysis: `Enlistment.sol` (command 2)

The Enlistment contract is the actual challenge. Even for someone who is not familiar with Solidity, the logic should be pretty straightforward. The constructor is called once on contract initialization and takes a bytes32 key and splits it into two bytes16 variables: publicKey and privateKey. The enlist() function takes a _proofHash as input and checks if it is equal to the keccak256 hash (common hashing function for EVM contracts) of the public and private keys concatenated. If the hash is val

```bash
➜ forge inspect Enlistment storage

╭------------+--------------------------+------+--------+-------+-------------------------------╮
| Name       | Type                     | Slot | Offset | Bytes | Contract                      |
+===============================================================================================+
| publicKey  | bytes16                  | 0    | 0      | 16    | src/Enlistment.sol:Enlistment |
|------------+--------------------------+------+--------+-------+-------------------------------|
| privateKey | bytes16                  | 0    | 16     | 16    | src/Enlistment.sol:Enlistment |
|------------+--------------------------+------+--------+-------+-------------------------------|
| enlisted   | mapping(address => bool) | 1    | 0      | 32    | src/Enlistment.sol:Enlistment |
╰------------+--------------------------+------+--------+-------+-------------------------------╯
```

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `blockchain/Enlistment/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/blockchain/Enlistment/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
