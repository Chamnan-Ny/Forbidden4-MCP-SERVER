# Android Zoo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA85DF412CCAC595`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/misc/android-zoo/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/android-zoo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

1. First device Android 6.0, gesture/pattern-protected Hash: scrypt(16384 rounds, block size (n) of 1, parallelism factor (p) of 8) gatekeeper.pattern.key format Meta Information - First 17 bytes Salt - Next 8 bytes Signature - Last 32 bytes Pattern length: 5 (can be extracted from device_policies.xml) 2. Second device Android 5.1, password-protected Hash: SHA1 and MD5 hashes of salted password, concatenated together Salt is located in sqlite3 locksettings.db, can be extracted using the following SQL query: SELECT "value" FROM "locksettings" WHERE "name" = 'lockscreen.password_salt'; Password length: 11 (can be extracted from device_policies.xml) Possible open-source tool: Android-Cracker :)

## Concept

1. First device Android 6.0, gesture/pattern-protected Hash: scrypt(16384 rounds, block size (n) of 1, parallelism factor (p) of 8) gatekeeper.pattern.key format Meta Information - First 17 bytes Salt - Next 8 bytes Signature - Last 32 bytes Pattern length: 5 (can be extracted from device_policies.xml) 2. Second device Android 5.1, password-protected Hash: SHA1 and MD5 hashes of salted password, concatenated together Salt is located in sqlite3 locksettings.db, can be extracted using the following SQL query: SELECT "value" FROM "locksettings" WHERE "name" = 'lockscreen.password_salt'; Password length: 11 (can be extracted from device_policies.xml) Possible open-source tool: Android-Cracker :)

## Objective

Reproduce the documented solution for Android Zoo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

1. First device Android 6.0, gesture/pattern-protected Hash: scrypt(16384 rounds, block size (n) of 1, parallelism factor (p) of 8) gatekeeper.pattern.key format Meta Information - First 17 bytes Salt - Next 8 bytes Signature - Last 32 bytes Pattern length: 5 (can be extracted from device_policies.xml) 2. Second device Android 5.1, password-protected Hash: SHA1 and MD5 hashes of salted password, concatenated together Salt is located in sqlite3 locksettings.db, can be extracted using the followin

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/misc/android-zoo/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/android-zoo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
