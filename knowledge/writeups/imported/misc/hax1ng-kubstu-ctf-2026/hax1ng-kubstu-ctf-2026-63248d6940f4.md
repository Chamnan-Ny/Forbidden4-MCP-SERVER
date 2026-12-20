# WEB-3 Casino

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F10A73C90489EB2`
> Repository: hax1ng/KubSTU-CTF-2026
> Original path: blockchain/web3-casino/README.md
> Source: https://github.com/hax1ng/KubSTU-CTF-2026/blob/2cd2db8b1a27efb11d0e8d736ea0fe704d94c76e/blockchain/web3-casino/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** KubSTU CTF 2026
**Difficulty:** 

## Description

"Sepolia is home to a confident smart contract casino. It hides a flag behind a 'guess the number' game and swears that its random number generator is fair, fresh, and practically magical. Prove to the contract that its luck is predictable and claim the flag." We're given a deployed contract address on Sepolia testnet (0xa8d58d2C110e84C5De16ce9530557a8f38137bCb) and task.txt with the Solidity source.

## Concept

Reproduce the documented solution for WEB-3 Casino and recover the flag.

## Objective

Reproduce the documented solution for WEB-3 Casino and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Core Idea
- Solving It

## Tools

python, strings

## Phases

### analysis: Initial Analysis

task.txt hands us the full source for BadRandomnessChallenge: getFlag() just requires solved[msg.sender] to be true and returns the flag — there's no other gate.

Documented artifact:
function random() public view returns (uint8) {
    return uint8(
        uint256(
            keccak256(
                abi.encodePacked(
                    blockhash(block.number - 1),
                    block.timestamp
                )
            )
        )
    );
}

function guess(uint8 answer) external {
    require(answer == random(), "Wrong guess");
    solved[msg.sender] = true;
}

**Expected:** returns the flag — there's no other gate.

### analysis: Core Idea

This is the textbook predictable on-chain randomness bug: random() derives its "random" output purely from blockhash(block.number - 1) and block.timestamp, both of which are plain public values visible to *any* contract executing within the same transaction (or even the same block). There's no commit-reveal, no oracle, no VRF — just a hash of fully public chain state computed deterministically ahead of time. The intended exploit path is to deploy a tiny helper contract that calls random() and fe

Documented artifact:
function solve(BadRandomnessChallenge target) external {
    target.guess(target.random());
}

**Expected:** output purely from blockhash(block.

### analysis: Solving It

Digging further, since Solidity contract bytecode is public on-chain, there was actually no need to broadcast anything to recover *this instance's* flag — the compiler bakes constant return strings directly into runtime bytecode as PUSH32 literals. getFlag()'s body is empty in the source handout (// returns flag), but the real deployed contract has a literal flag string compiled in. solve.py: 1. Confirms the configured RPC endpoint is actually Sepolia via eth_chainId (expects 11155111) — a safet

```bash
python3 solve.py
```

**Expected:** return strings directly into runtime bytecode as PUSH32 literals.

## Lessons Learned

- blockhash() and block.timestamp are never safe sources of randomness — any contract (including an attacker's own helper contract) can read them in the exact same transaction and precompute the "random" result before committing to a guess.
- Smart contract bytecode is always public once deployed, regardless of whether the source is verified. Constant strings (like a hardcoded flag returned by a gated function) can often be recovered directly from eth_getCode without ever satisfying the function's access check.
- Read-only JSON-RPC calls (eth_chainId, eth_getCode) are a safe, fee-free, state-free way to probe a contract before deciding whether an on-chain transaction is even necessary.
- Always verify you're pointed at the expected chain (eth_chainId) before trusting any RPC response in a multi-chain CTF setup.

## Source

- Repository: `hax1ng/KubSTU-CTF-2026`
- Path: `blockchain/web3-casino/README.md`
- Commit: `2cd2db8b1a27efb11d0e8d736ea0fe704d94c76e`
- URL: https://github.com/hax1ng/KubSTU-CTF-2026/blob/2cd2db8b1a27efb11d0e8d736ea0fe704d94c76e/blockchain/web3-casino/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
