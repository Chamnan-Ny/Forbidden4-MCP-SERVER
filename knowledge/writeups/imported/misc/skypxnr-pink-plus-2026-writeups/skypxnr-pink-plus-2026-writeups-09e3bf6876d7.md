# sanity check 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EF49585A0FCDDC4D`
> Repository: skypxnr/pink-plus-2026-writeups
> Original path: misc/sanity-check-2.md
> Source: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/misc/sanity-check-2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A sanity check hidden in plain sight within the official PINK+ CTF Discord server.

## Concept

A sanity check hidden in plain sight within the official PINK+ CTF Discord server.

## Objective

Reproduce the documented solution for sanity check 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Methodology & Solution

## Phases

### exploitation: Methodology & Solution

When checking the #rules / #announcements channel on Discord, the list of competition guidelines had a curious formatting choice with oddly capitalized first words and punctuation: Please do not brute force flags... {Flag} is NOT the flag format... Sharing flags is strictly forbidden... m... 4... r... t... _... B... 0... y... !... }... Reading the first character of each rule bullet vertically reveals a classic acrostic cipher: This reconstructs the flag:

**Expected:** P + { + S + m + 4 + r + t + _ + B + 0 + y + ! + }
...
<REDACTED_FLAG>

## Source

- Repository: `skypxnr/pink-plus-2026-writeups`
- Path: `misc/sanity-check-2.md`
- Commit: `a458e02e203cd2520c62096ad61750a10c2abf16`
- URL: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/misc/sanity-check-2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
