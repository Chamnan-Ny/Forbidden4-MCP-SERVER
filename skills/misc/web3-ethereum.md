---
id: misc-web3-ethereum
name: Ethereum JSON-RPC and contract triage
description: Query chain/block/account state, inspect contract code/storage, and decode calldata for blockchain challenges.
category: misc
triggers: [ethereum, web3, blockchain, solidity, rpc, contract, calldata, storage, foundry, anvil]
tools: []
requires: [target]
auto: true
trusted: true
priority: 90
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-spectra-69db68]
references: [skill:misc-category-overview, skill:challenge-spectra-69db68]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [web3_rpc, web3_info, web3_contract, web3_decode_calldata, run_solver]
---
# Ethereum JSON-RPC and contract triage

Use the JSON-RPC endpoint the challenge provides. Only query the authorized
instance.

## 1. Identify the chain

```text
web3_info(url="http://target:8545")
```

Returns chain ID, block number, client, gas price, and unlocked accounts. An
unlocked account or a low difficulty chain often means the challenge expects a
transaction, not a key recovery.

## 2. Inspect the contract

```text
web3_contract(url="http://target:8545", address="0x...", slots="0,1,2")
```

This returns bytecode, balance, optional `eth_call` output, and storage slots.
Storage slot 0 often holds an owner/boolean; compare slots across blocks if the
challenge updates state.

```text
web3_decode_calldata(data="0x...")
```

Splits the selector and 32-byte words. Match the selector against the provided
ABI/source; without an ABI, look for obvious addresses, integers, and lengths.

## 3. Common challenge shapes

- `eth_getStorageAt` leaks a private variable; read every slot, not just 0.
- A contract's `isSolved()`/`locked()` call is the success condition; call it
  with `eth_call` and the selector from the ABI.
- If the RPC exposes `eth_sendTransaction` with an unlocked account, send the
  solving transaction directly.
- If only bytecode is provided, use `run_solver` with `solc`/Foundry to compile
  a harness or decompile with `cast`/`hevm` in the solver image.
- Pull the source/ABI from the challenge page or a verified contract; do not
  guess selectors blindly.

## 4. Verify

A returned storage value or call result is evidence, not a flag. The flag is
usually printed by the challenge after the on-chain condition is met; capture
that response.
