# Blockout

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-703A292BDF995EBE`
> Repository: hackthebox/business-ctf-2025
> Original path: blockchain/Blockout/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/blockchain/Blockout/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Amazing job, Agent P. Volnaya's "VNCK" power plant was shut down due to irreparable damage to their infrastructure, leaving a mark in the history books as the "GreatBl@ck0Ut attack". However, due to their wealth and the resilience of their APT group, they were able to go back online with a new, more powerful, and secure power grid called "VCNKv2". As the final act of Operation "Blockout" we need to take down the new kernel. I know you can do it.

## Concept

Amazing job, Agent P. Volnaya's "VNCK" power plant was shut down due to irreparable damage to their infrastructure, leaving a mark in the history books as the "GreatBl@ck0Ut attack". However, due to their wealth and the resilience of their APT group, they were able to go back online with a new, more powerful, and secure power grid called "VCNKv2". As the final act of Operation "Blockout" we need to take down the new kernel. I know you can do it.

## Objective

Reproduce the documented solution for Blockout and recover the flag.

## Prerequisites

- The target contract is deployed with _nGateways passed at deployment by deployer account, we can check the exact number by looking into the constructor args passed to the Setup contract deployed at the zero block (cast block 0 to inspect). To solve the challenge, as the V1 challenge required, we need to trigger the CU_STATUS_EMERGENCY status.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic understanding of Solidity and smart contracts
- Interaction with smart contracts
- Familiarity with Proxy Contract patterns (UUPS, delegatecall)

## Phases

### analysis: `Setup.sol`

The target contract is deployed with _nGateways passed at deployment by deployer account, we can check the exact number by looking into the constructor args passed to the Setup contract deployed at the zero block (cast block 0 to inspect). To solve the challenge, as the V1 challenge required, we need to trigger the CU_STATUS_EMERGENCY status.

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.29;

import { VCNKv2 } from "./VCNKv2.sol";

contract Setup {
    VCNKv2 public TARGET;

    event DeployedTarget(address at);

    constructor(uint8 _nGateways) {
        TARGET = new VCNKv2(_nGateways);
        emit DeployedTarget(address(TARGET));
    }

    function isSolved() public view returns (bool) {
        uint8 CU_STATUS_EMERGENCY = 3;
        (uint8 status, , , , ) = TARGET.controlUnit();
        return status == CU_STATUS_EMERGENCY;
    }
}
```

### analysis: `VCNKv2.sol`, `VCNKv2CompatibleProxy.sol` and `VCNKv2CompatibleReceiver.sol`

The VCNKv2 contract appears to be almost the same as the previous VNCK challenge contract, just with some more robustness and features. Again, the contract is deployed on the "prague" hardfork, and the reentrancy check modifier circuitBreaker remained the same. However, the previously vulnerable function, requestPowerDelivery, better follows the CEI pattern on critical storage variables. It's still updating controlUnit.currentCapacity after the external interaction, but critically, now the gatew

Documented artifact:
function requestPowerDelivery(uint256 _amount, uint8 _gatewayID) external circuitBreaker failSafeMonitor {
    Gateway storage gateway = controlUnit.registeredGateways[_gatewayID];
    require(controlUnit.status == CU_STATUS_IDLE, "[VCNK] Control unit is not in a valid state for power delivery.");
    require(gateway.status == GATEWAY_STATUS_IDLE, "[VCNK] Gateway is not in a valid state for power delivery.");
    require(_amount > 0, "[VCNK] Requested power must be greater than 0.");
    require(_amount <= gateway.availableQuota, "[VCNK] Insufficient quota.");
    
    emit PowerDeliveryRequest(_gatewayID, _amount);
    controlUnit.status = CU_STATUS_DELIVERING;
    controlUnit.currentCapacity -= _amount;
    gateway.status = GATEWAY_STATUS_ACTIVE;
    gateway.totalUsage += _amount;

    bool status = VCNKv2CompatibleReceiver(gateway.addr).deliverEnergy(_amount);
    require(status, "[VCNK] Power delivery failed.");

    controlUnit.currentCapacity = MAX_CAPACITY

### analysis: `VCNKv2.sol`, `VCNKv2CompatibleProxy.sol` and `VCNKv2CompatibleReceiver.sol` (command 2)

The VCNKv2 contract appears to be almost the same as the previous VNCK challenge contract, just with some more robustness and features. Again, the contract is deployed on the "prague" hardfork, and the reentrancy check modifier circuitBreaker remained the same. However, the previously vulnerable function, requestPowerDelivery, better follows the CEI pattern on critical storage variables. It's still updating controlUnit.currentCapacity after the external interaction, but critically, now the gatew

Documented artifact:
function _deployGateway(uint8 id) internal {
    VCNKv2CompatibleReceiver impl = new VCNKv2CompatibleReceiver();
    VCNKv2CompatibleProxy proxy = new VCNKv2CompatibleProxy(
        address(impl),
        ""
    );
    controlUnit.registeredGateways[id] = Gateway(
      address(proxy),
      GATEWAY_STATUS_IDLE,
      0,
      0
    );
    controlUnit.latestRegisteredGatewayID++;
    VCNKv2CompatibleReceiver(address(proxy)).initialize();
  }

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `blockchain/Blockout/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/blockchain/Blockout/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
