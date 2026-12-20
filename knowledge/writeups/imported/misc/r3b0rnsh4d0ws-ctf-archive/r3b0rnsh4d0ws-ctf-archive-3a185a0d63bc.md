# SCAN2026 — Challenge #2 Flag 1: Which service funded the Solana C2 seed?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1CE5852F9195D752`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/SCAN-2026/Web3/scan2026_ch2_flag1_funding_service.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/SCAN-2026/Web3/scan2026_ch2_flag1_funding_service.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Archive
**Difficulty:** 

## Description

A malware campaign uses Solana transactions as a covert C2 channel (operator encodes C2 server locations in tx memos; infected machines read via standard Solana RPC). Threat intel identified the C2 wallet seed address: Flag 1 (75 pts): determine which SERVICE funded this seed address. Submission <REDACTED_FLAG> (no space). Scenario window Oct 2025 – Jun 2026. Explorer: solscan.io.

## Concept

A malware campaign uses Solana transactions as a covert C2 channel (operator encodes C2 server locations in tx memos; infected machines read via standard Solana RPC). Threat intel identified the C2 wallet seed address: Flag 1 (75 pts): determine which SERVICE funded this seed address. Submission <REDACTED_FLAG> (no space). Scenario window Oct 2025 – Jun 2026. Explorer: solscan.io.

## Objective

Reproduce the documented solution for SCAN2026 — Challenge #2 Flag 1: Which service funded the Solana C2 seed? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag
- Step 1 — Find the earliest transaction on the seed

## Phases

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

### analysis: Step 1 — Find the earliest transaction on the seed

Used Solana RPC (https://api.mainnet-beta.solana.com), POST JSON-RPC: Result: 45 signatures, listed newest → oldest; the LAST entry is the OLDEST:

Documented artifact:
POST {"jsonrpc":"2.0","id":1,"method":"getSignaturesForAddress",
      "params":["28PKnu7RzizxBzFPoLp69HLXp9bJL3JFtT2s5QzHsEA2",{"limit":1000}]}

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/SCAN-2026/Web3/scan2026_ch2_flag1_funding_service.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/SCAN-2026/Web3/scan2026_ch2_flag1_funding_service.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
