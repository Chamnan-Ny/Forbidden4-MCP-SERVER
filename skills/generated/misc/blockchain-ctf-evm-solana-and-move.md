---
id: blockchain-ctf-evm-solana-and-move
name: Blockchain CTF — EVM, Solana, and Move
description: Reentrancy, flash loans, oracle manipulation, signature replay, Solana account confusion, and Move resource safety.
category: misc
triggers: [blockchain, solidity, solana, move, reentrancy, ctf, evm]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-blockchain-ctf-evm-solana-and-move
source_type: technique
version: 1.0.0
level: advanced
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [Foundry, Anchor, Sui CLI]
---
# Blockchain CTF — EVM, Solana, and Move

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-blockchain-ctf-evm-solana-and-move.json` (`TECH-2F986563ACBA1BB2`)
**Source validation:** `imported`

## When to use

- blockchain
- Solidity
- Solana
- Move
- reentrancy

## Steps

### 1. Map the contracts

Identify chain, contracts, accounts, and privileged functions.

**Expected:** A contract/account map.

### 2. Find the invariant

Look for reentrancy, unchecked calls, oracle trust, replay, and account ownership bugs.

**Expected:** A broken invariant.

### 3. Build the exploit

Write a PoC contract/script and simulate locally.

```bash
forge test --match-contract Exploit -vvv
```

**Expected:** A working exploit.

### 4. Submit

Execute on the challenge network and retrieve the flag.

**Expected:** Flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
