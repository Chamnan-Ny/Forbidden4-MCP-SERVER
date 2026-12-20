# spellbound (dicectf2024)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5AE7E7D53A422AA2`
> Repository: dicegang/dicectf-quals-2024-challenges
> Original path: misc/spellbound/README.md
> Source: https://github.com/dicegang/dicectf-quals-2024-challenges/blob/d7f5441edb95f3a98cb49e61b1a608938dacb2a0/misc/spellbound/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2024 Challenges
**Difficulty:** 

## Description

This challenge required exploiting a behavior of Android bound services. Namely this part: You can connect multiple clients to a service simultaneously. However, the system caches the IBinder service communication channel. In other words, the system calls the service's onBind() method to generate the IBinder only when the first client binds. The system then delivers that same IBinder to all additional clients that bind to that same service, without calling onBind() again.

## Concept

This challenge required exploiting a behavior of Android bound services. Namely this part: You can connect multiple clients to a service simultaneously. However, the system caches the IBinder service communication channel. In other words, the system calls the service's onBind() method to generate the IBinder only when the first client binds. The system then delivers that same IBinder to all additional clients that bind to that same service, without calling onBind() again.

## Objective

Reproduce the documented solution for spellbound (dicectf2024) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- solution

## Phases

### exploitation: solution

The solution is to write an attacker app that 1. Launches DictionaryApp, triggering it to bind to DictionaryService 2. Tries to bind to DictionaryService after DictionaryApp has successfully binded. Since onBind is only ever called once and the same interface is returned to all clients, this bypasses the permission check. Now you can call getData on the service with the word flag to get flag, and print it out in logcat (which the solve service will give you) The easiest is just to sleep for a fe

**Expected:** returned to all clients, this bypasses the permission check.

## Source

- Repository: `dicegang/dicectf-quals-2024-challenges`
- Path: `misc/spellbound/README.md`
- Commit: `d7f5441edb95f3a98cb49e61b1a608938dacb2a0`
- URL: https://github.com/dicegang/dicectf-quals-2024-challenges/blob/d7f5441edb95f3a98cb49e61b1a608938dacb2a0/misc/spellbound/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
