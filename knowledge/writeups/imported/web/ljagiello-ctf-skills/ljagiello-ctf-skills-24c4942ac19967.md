# CTF Web - Web3 / Blockchain Challenges - Signature and Randomness Weaknesses

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D02A7956746BFBB3`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/web3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/web3.md#eip-1967-proxy-pattern-exploitation
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Two exploit directions: 1. Transient delete uses sstore: Overwrites persistent storage (slot 0 = owner/access control variables). Transient variable remains set, breaking reentrancy locks 2. Persistent delete uses tstore: Approvals/mappings cannot be revoked. The tstore write is discarded at transaction end

## Concept

Two exploit directions: 1. Transient delete uses sstore: Overwrites persistent storage (slot 0 = owner/access control variables). Transient variable remains set, breaking reentrancy locks 2. Persistent delete uses tstore: Approvals/mappings cannot be revoked. The tstore write is discarded at transaction end

## Objective

Apply the documented Solidity Transient Storage Clearing Helper Collision (Solidity 0.8.28-0.8.33) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Storage slots: Key insight: Proxy delegates calls to implementation, but storage lives on the proxy. address(this) in delegatecall = proxy address.
- EIP-1967 Proxy Pattern Exploitation
- Overlapping calldata: When contract enforces msg.data.length == 100 but has (address, bytes) params:
- Non-Standard ABI Calldata Encoding
- (Heist v1): Vault contract with execute() that does delegatecall to a governance contract. setGovernance() has no access control.
- Delegatecall Storage Context Abuse (EHAX 2026)
- (Housing Crisis): DAO governance protected by Groth16 ZK proofs. Two ZK-specific vulnerabilities:
- Groth16 Proof Forgery for Blockchain Governance (DiceCTF 2026)
- (Housing Crisis): Prediction market with DAO governance. Three combined vulnerabilities drain the market.
- Phantom Market Unresolve + Force-Funding (DiceCTF 2026)
- Two exploit directions: 1. Transient delete uses sstore: Overwrites persistent storage (slot 0 = owner/access control variables). Transient variable remains set, breaking reentranc
- Solidity Transient Storage Clearing Helper Collision (Solidity 0.8.28-0.8.33)
- A withdraw() function sends ETH via msg.sender.call.value(amount)() before updating the sender's balance. A malicious contract's fallback function re-calls withdraw() recursively,
- Reentrancy Attack - DAO Pattern (DefCamp 2017)
- Solidity contracts often verify signatures with ecrecover and derive randomness from on-chain state. Common CTF pitfalls:
- Signature and Randomness Weaknesses

## Tools

python

## Phases

### analysis: Recognize Signature and Randomness Weaknesses

Solidity contracts often verify signatures with ecrecover and derive randomness from on-chain state. Common CTF pitfalls:

### exploitation: Signature and Randomness Weaknesses

Apply the documented signature and randomness weaknesses technique with challenge-specific parameters and inspect the result.

Documented artifact:
bytes32 digest = keccak256(abi.encodePacked(nonce, msg.sender, amount));
address signer = ecrecover(digest, v, r, s);
require(signer == owner, "bad sig");
require(!used[nonce], "replay");
used[nonce] = true;

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/web3.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/web3.md#eip-1967-proxy-pattern-exploitation
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/web3.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/web3.md#non-standard-abi-calldata-encoding
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/web3.md#delegatecall-storage-context-abuse-ehax-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/web3.md#groth16-proof-forgery-for-blockchain-governance-dicectf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/web3.md#phantom-market-unresolve-force-funding-dicectf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/web3.md#solidity-transient-storage-clearing-helper-collision-solidity-0828-0833
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/web3.md#reentrancy-attack---dao-pattern-defcamp-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/web3.md#signature-and-randomness-weaknesses

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
