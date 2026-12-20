# Trillion Ether

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37B0DAA855695A24`
> Repository: justcatthefish/ctf-writeups
> Original path: 2024-11-23-Seccon-Quals13/blockchain_trillion_ether.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/blockchain_trillion_ether.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2024 11 23 Seccon Quals 13
**Difficulty:** 

## Description

Public 2024 11 23 seccon quals 13 write-up for Trillion Ether.

## Concept

Public 2024 11 23 seccon quals 13 write-up for Trillion Ether.

## Objective

Reproduce the documented solution for Trillion Ether and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
function _newWallet(bytes32 name, uint256 balance, address owner) internal returns (Wallet storage wallet) {
        wallet = wallet;
        wallet.name = name;
        wallet.balance = balance;
        wallet.owner = owner;
    }
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
keccak256(abi.encode(0))     - name
keccak256(abi.encode(0)) + 1 - balance
keccak256(abi.encode(0)) + 2 - owner
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```py
keccak256(abi.encode(0)) + 0x5555555555555555555555555555555555555555555555555555555555555555 * 3 - name
keccak256(abi.encode(0)) + 0x5555555555555555555555555555555555555555555555555555555555555555 * 3 + 1 - balance
keccak256(abi.encode(0)) + 0x5555555555555555555555555555555555555555555555555555555555555555 * 3 + 2 - owner
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```py
keccak256(abi.encode(0)) - 1  - name
keccak256(abi.encode(0))      - balance
keccak256(abi.encode(0)) + 1  - owner
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2024-11-23-Seccon-Quals13/blockchain_trillion_ether.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/blockchain_trillion_ether.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
