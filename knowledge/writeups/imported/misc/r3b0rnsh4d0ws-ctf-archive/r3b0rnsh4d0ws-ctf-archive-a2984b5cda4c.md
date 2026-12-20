# SCAN2026 — Challenge #4 (BSC) + #5 (Arbitrum): Blockchain contract-tracing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D28AB5FBFF79AF79`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/SCAN-2026/Web3/scan2026_ch4_ch5_contract_tracing.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/SCAN-2026/Web3/scan2026_ch4_ch5_contract_tracing.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Archive
**Difficulty:** 

## Description

Seed: 0x7cc3cfc1ac007b8c6566fd2c7419b15a75473468 (BSC Mainnet, unverified bytecode). Question: Deployer address, deployment tx hash, CREATE nonce. Answer: Create tx: 0x538c45776a80c71c255920854230935ab55038d4d11746999ac2fd5b630f92d2 Nonce: 8 Method: 1. BscScan V1 getcontractcreation API is deprecated (NOTOK); V2 (api.etherscan.io/v2/api) requires paid plan for chain 56 → scrape HTML. 2. https://bscscan.com/address/0x7cc3... (browser UA) → "Contract Creator" block: creator link + create-tx link (/tx/0x538c...). 3. Cross-check: creator address 0x3a35b409... inlined in runtime bytecode as immutable owner constant. 4. BSC public RPC eth_getTransactionByHash → to: null, nonce: 0x8 (CREATE nonce =

## Concept

Seed: 0x7cc3cfc1ac007b8c6566fd2c7419b15a75473468 (BSC Mainnet, unverified bytecode). Question: Deployer address, deployment tx hash, CREATE nonce. Answer: Create tx: 0x538c45776a80c71c255920854230935ab55038d4d11746999ac2fd5b630f92d2 Nonce: 8 Method: 1. BscScan V1 getcontractcreation API is deprecated (NOTOK); V2 (api.etherscan.io/v2/api) requires paid plan for chain 56 → scrape HTML. 2. https://bscscan.com/address/0x7cc3... (browser UA) → "Contract Creator" block: creator link + create-tx link (/tx/0x538c...). 3. Cross-check: creator address 0x3a35b409... inlined in runtime bytecode as immutable owner constant. 4. BSC public RPC eth_getTransactionByHash → to: null, nonce: 0x8 (CREATE nonce =

## Objective

Reproduce the documented solution for SCAN2026 — Challenge #4 (BSC) + #5 (Arbitrum): Blockchain contract-tracing and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge #4 — Clipboard C2 seed contract (BSC, 75 pts)
- Challenge #5 — Radiant Capital backdoor (Arbitrum, 75 pts)

## Tools

curl, file

## Phases

### analysis: Challenge #4 — Clipboard C2 seed contract (BSC, 75 pts)

Seed: 0x7cc3cfc1ac007b8c6566fd2c7419b15a75473468 (BSC Mainnet, unverified bytecode). Question: Deployer address, deployment tx hash, CREATE nonce. Answer: Create tx: 0x538c45776a80c71c255920854230935ab55038d4d11746999ac2fd5b630f92d2 Nonce: 8 Method: 1. BscScan V1 getcontractcreation API is deprecated (NOTOK); V2 (api.etherscan.io/v2/api) requires paid plan for chain 56 → scrape HTML. 2. https://bscscan.com/address/0x7cc3... (browser UA) → "Contract Creator" block: creator link + create-tx link (

Documented artifact:
<REDACTED_FLAG>

### analysis: Challenge #5 — Radiant Capital backdoor (Arbitrum, 75 pts)

Deploy tx: 0x149bd3b684cf63decffbdd1865a20fddf131fb59469d093b2b6d9aa57a0ce4c2 Question: Contract created by this tx. Answer: Method: 1. eth_getTransactionByHash (arb1.arbitrum.io/rpc) → to: null = creation. 2. eth_getTransactionReceipt → contractAddress: 0x57ba8957ed2ff2e7ae38f4935451e81ce1eefbf5 (authoritative). 3. Fallback if no receipt: keccak256(rlp([from, nonce]))[12:].

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- eth_getTransactionReceipt.contractAddress answers "what did this tx create" instantly.
- Contract Creator block on explorer pages answers "who deployed this / at which tx"; nonce = that tx's nonce field via RPC.
- Immutable variables (Solidity immutable) are inlined into bytecode — grep bytecode to confirm owner/deployer.
- PowerShell 5.1 mangles " escapes in curl -d JSON → write payload to file, use --data "@file.json".

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/SCAN-2026/Web3/scan2026_ch4_ch5_contract_tracing.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/SCAN-2026/Web3/scan2026_ch4_ch5_contract_tracing.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
