# SCAN2026 — Challenge #10: TokenLock over-credit via LegitToken snapshot bug (750 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D90B0CAA30D29DD9`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/SCAN-2026/Web3/scan2026_ch10_tokenlock_overcredit.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/SCAN-2026/Web3/scan2026_ch10_tokenlock_overcredit.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Archive
**Difficulty:** 

## Description

TokenLock 0xcabDd74e14d86F5fbd4c81c92841EdfB6e5A2aF5 — verified "TokenLock", solc 0.8.26. Functions: lock(token,amount), unlock(token,sharesToBurn), shares, totalShares, SHARE_PRECISION = 1e18. LegitToken 0x571FD783Ab37629e947920560b277927048204A9 — ERC-1967 proxy → implementation 0x8696d80b1bf1ddf29d5555826da69ea7b0fe6fb3 (verified "LegitTokenV5"). ERC-20 + freeze/freezer/minter/admin and a first-touch balance-snapshot bug.

## Concept

TokenLock 0xcabDd74e14d86F5fbd4c81c92841EdfB6e5A2aF5 — verified "TokenLock", solc 0.8.26. Functions: lock(token,amount), unlock(token,sharesToBurn), shares, totalShares, SHARE_PRECISION = 1e18. LegitToken 0x571FD783Ab37629e947920560b277927048204A9 — ERC-1967 proxy → implementation 0x8696d80b1bf1ddf29d5555826da69ea7b0fe6fb3 (verified "LegitTokenV5"). ERC-20 + freeze/freezer/minter/admin and a first-touch balance-snapshot bug.

## Objective

Reproduce the documented solution for SCAN2026 — Challenge #10: TokenLock over-credit via LegitToken snapshot bug (750 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag
- The accounting flaw

## Phases

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

### analysis: The accounting flaw

TokenLock share math (exact, from bytecode): that: _beforeTokenTransfer(account) snapshots slot8[account] = slot0[account] on an account's first touch and flips touched (slot7); balanceOf returns slot8 once touched, and transfers keep moving the *other* storage value. Result: after the lock contract is first touched, its balanceOf reads a stale balance. On-chain evidence (reconstructed from the shares math — the shares are stored and authoritative): balanceBefore for locks #1..#3: 0, 1e11, 2.1e1

Documented artifact:
lock():   balanceBefore = token.balanceOf(this)
          transferFrom(user, this, amount)
          shares = totalShares==0 || balanceBefore==0 ? 1e18*amount : amount*totalShares/balanceBefore
unlock(): amount = sharesToBurn * token.balanceOf(this) / totalShares

**Expected:** returns slot8 once touched, and transfers keep moving the *other* storage value.

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/SCAN-2026/Web3/scan2026_ch10_tokenlock_overcredit.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/SCAN-2026/Web3/scan2026_ch10_tokenlock_overcredit.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
