# Eldorion

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6DC854E885131BE1`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: blockchain/Eldorion [Very Easy]/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/blockchain/Eldorion%20[Very%20Easy]/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Welcome to the realms of Eldoria, adventurer. You’ve found yourself trapped in this mysterious digital domain, and the only way to escape is by overcoming the trials laid before you. But your journey has barely begun, and already an overwhelming obstacle stands in your path. Before you can even reach the nearest city, seeking allies and information, you must face Eldorion, a colossal beast with terrifying regenerative powers. This creature, known for its "eternal resilience" guards the only passage forward. It's clear: you *must* defeat Eldorion to continue your quest.

## Concept

Welcome to the realms of Eldoria, adventurer. You’ve found yourself trapped in this mysterious digital domain, and the only way to escape is by overcoming the trials laid before you. But your journey has barely begun, and already an overwhelming obstacle stands in your path. Before you can even reach the nearest city, seeking allies and information, you must face Eldorion, a colossal beast with terrifying regenerative powers. This creature, known for its "eternal resilience" guards the only passage forward. It's clear: you *must* defeat Eldorion to continue your quest.

## Objective

Reproduce the documented solution for Eldorion and recover the flag.

## Prerequisites

- In the attachments we do have in fact a contract named Setup.sol that just deploys the target contract (Eldorion.sol) and defines a isSolved() function that will be called by the flag checker to assert that some conditions are satisfied in order to give the flag to the player. In particular, these condition just needs the isDefeated() of the target contract to return true.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic understanding of Solidity and smart contracts
- Interaction with smart contracts

## Tools

netcat

## Phases

### analysis: `Setup.sol`

In the attachments we do have in fact a contract named Setup.sol that just deploys the target contract (Eldorion.sol) and defines a isSolved() function that will be called by the flag checker to assert that some conditions are satisfied in order to give the flag to the player. In particular, these condition just needs the isDefeated() of the target contract to return true.

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import { Eldorion } from "./Eldorion.sol";

contract Setup {
    Eldorion public immutable TARGET;
    
    event DeployedTarget(address at);

    constructor() payable {
        TARGET = new Eldorion();
        emit DeployedTarget(address(TARGET));
    }

    function isSolved() public view returns (bool) {
        return TARGET.isDefeated();
    }
}
```

**Expected:** return true.

### analysis: `Eldorion.sol`

In the Eldorion contract we understand that isDefeated() in order to return true, the health of the "monster" (Eldorion) should be zero. We see that attack() function allows us to decrease the health of the monster by a maximum of 100 health for each function call. The eternalResilience() modifier is also applied to the attack() function, that is just a block of code that runs before executing the code inside the wrapped function. The _ symbol it's in fact just a placeholder to tell the compiler

Documented artifact:
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

contract Eldorion {
    uint256 public health = 300;
    uint256 public lastAttackTimestamp;
    uint256 private constant MAX_HEALTH = 300;
    
    event EldorionDefeated(address slayer);
    
    modifier eternalResilience() {
        if (block.timestamp > lastAttackTimestamp) {
            health = MAX_HEALTH;
            lastAttackTimestamp = block.timestamp;
        }
        _;
    }
    
    function attack(uint256 damage) external eternalResilience {
        require(damage = damage, "Overkill is wasteful");
        health -= damage;
        
        if (health == 0) {
            emit EldorionDefeated(msg.sender);
        }
    }

    function isDefeated() external view returns (bool) {
        return health == 0;
    }
}

**Expected:** return true, the health of the "monster" (Eldorion) should be zero.

### analysis: `Eldorion.sol` (command 2)

In the Eldorion contract we understand that isDefeated() in order to return true, the health of the "monster" (Eldorion) should be zero. We see that attack() function allows us to decrease the health of the monster by a maximum of 100 health for each function call. The eternalResilience() modifier is also applied to the attack() function, that is just a block of code that runs before executing the code inside the wrapped function. The _ symbol it's in fact just a placeholder to tell the compiler

Documented artifact:
if (block.timestamp > lastAttackTimestamp) {
            health = MAX_HEALTH;
            lastAttackTimestamp = block.timestamp;
}

**Expected:** return true, the health of the "monster" (Eldorion) should be zero.

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `blockchain/Eldorion [Very Easy]/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/blockchain/Eldorion%20[Very%20Easy]/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
