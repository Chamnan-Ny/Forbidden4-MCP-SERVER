# Deferred Receipt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84FDD9E1540383C6`
> Repository: AymenBoukadida/wolvctf-2026-pwn
> Original path: 04-deferred-receipt/README.md
> Source: https://github.com/AymenBoukadida/wolvctf-2026-pwn/blob/2de6d96e78af4891940332612d4f21b1dd64ed49/04-deferred-receipt/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Wolvctf 2026 Pwn
**Difficulty:** 

## Description

An amendment stores a pointer into a public receipt slot. Cancelling the receipt frees the slot. A new sealed receipt reuses that slot. Processing the queue writes through the old pointer and sets the approval magic on the new receipt.

## Concept

An amendment stores a pointer into a public receipt slot. Cancelling the receipt frees the slot. A new sealed receipt reuses that slot. Processing the queue writes through the old pointer and sets the approval magic on the new receipt.

## Objective

Reproduce the documented solution for Deferred Receipt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit

## Tools

netcat

## Phases

### exploitation: Exploit

Create public receipt 1001 and queue amendment 4c414553. Cancel 1001. Create sealed receipt 1002 so it reuses slot 0. Process the queue, then export 1002. The stale write approves it and the export prints the flag.

## Source

- Repository: `AymenBoukadida/wolvctf-2026-pwn`
- Path: `04-deferred-receipt/README.md`
- Commit: `2de6d96e78af4891940332612d4f21b1dd64ed49`
- URL: https://github.com/AymenBoukadida/wolvctf-2026-pwn/blob/2de6d96e78af4891940332612d4f21b1dd64ed49/04-deferred-receipt/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
