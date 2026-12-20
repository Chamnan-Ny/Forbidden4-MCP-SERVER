# Two Places at Once

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3DD6537060A16175`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/sql/two-places-at-once.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/sql/two-places-at-once.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

An access_log table records badge and workstation logins across a facility. The task is to find a user who was recorded logging in from more than one workstation at the exact same timestamp, a physical impossibility that points to a shared or cloned credential.

## Concept

An access_log table records badge and workstation logins across a facility. The task is to find a user who was recorded logging in from more than one workstation at the exact same timestamp, a physical impossibility that points to a shared or cloned credential.

## Objective

An access_log table records badge and workstation logins across a facility. The task is to find a user who was recorded logging in from more than one workstation at the exact same timestamp, a physical impossibility that points to a shared or cloned credential.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2: Detecting simultaneous logins
- Flag

## Phases

### analysis: Step 2: Detecting simultaneous logins

Grouping by timestamp and counting the number of distinct workstations used at that exact moment surfaces any login that happened in two places at once: One user (user_id = 16) stood out, with 8 separate occurrences of simultaneous logins from different workstations, far beyond coincidence or clock drift.

Documented artifact:
SELECT user_id, access_time, COUNT(DISTINCT workstation) AS station_count
FROM access_log
GROUP BY user_id, access_time
HAVING COUNT(DISTINCT workstation) > 1;

### flag_recovery: Flag

← Back to index

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/sql/two-places-at-once.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/sql/two-places-at-once.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
