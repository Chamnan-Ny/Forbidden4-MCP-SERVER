---
id: challenge-interact-with-ethereum-using-foundry-e9f822
name: interact with ethereum using foundry
description: Please refer to the Foundry's repository for details. To install foundryup, run the following command to install foundry toolchain. We can set the environment variable for Ethereum RPC URL to interact the Ethereum blockchain so that we don’t need to set the RPC url flag when running each command.
category: pwn
triggers: [interact with ethereum using foundry, general, unknown, interact, ethereum, foundry]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-071c6c169ab2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# interact with ethereum using foundry

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-071c6c169ab2.json` (`TECH-6B5F30B970CB9AE5`)
**Source validation:** `imported`

## When to use

- interact with ethereum using foundry
- general
- Unknown

## Steps

### 1. Setup Foundry

Please refer to the Foundry's repository for details. To install foundryup, run the following command to install foundry toolchain. We can set the environment variable for Ethereum RPC URL to interact the Ethereum blockchain so that we don’t need to set the RPC url flag when running each command.

```bash
curl -L https://foundry.paradigm.xyz | bash
foundryup
```

### 2. Setup Foundry (command 2)

Please refer to the Foundry's repository for details. To install foundryup, run the following command to install foundry toolchain. We can set the environment variable for Ethereum RPC URL to interact the Ethereum blockchain so that we don’t need to set the RPC url flag when running each command.

```bash
export ETH_RPC_URL="http://{target_ip}:12345/path/to/rpc"
```

### 3. Investigating a Chain

cast command of Foundry performs Ethereum RPC calls.

```bash
# Get the Ethereum chain id
cast chain-id
# Get the symbolic name of the current chain
cast chain
# Get the current client version
cast client

# Get the current gas price
cast gas-price

# Get the latest block number
cast block-number
# Get information about a block
cast block
```

### 4. Send Transactions

We can interact with the contract that is already deployed in Ethereum chain if we have the private key of the account and the contract address.

```bash
# Call the function of the contract
cast send --private-key   "exampleFunc(uint256)" 
cast send --private-key 0x123... 0xabc... "deposit(uint256)" 10

# Trigger the fallback function
# Call the nonexisting function e.g. "dummy"
cast send --private-key   "dummy()"
cast send --private-key 0x123... 0xabc... "dummy()"

# Trigger the receive function
# Send Ether to call the receive function
cast send --private-key   --value 10gwei
cast send --private-key 0x123... 0xabc... --value 10gwei
```

## Placeholders to review

`ETH_RPC_URL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
