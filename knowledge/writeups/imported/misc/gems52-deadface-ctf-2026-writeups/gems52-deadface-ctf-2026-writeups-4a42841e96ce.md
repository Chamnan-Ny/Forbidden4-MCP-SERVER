# After the Lock

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-38C233FC5DE291E7`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/sql/after-the-lock.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/sql/after-the-lock.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

In a clinical trial, once a study's database is "locked" at a fixed date, any edit made after that date is a serious protocol violation, clear evidence of data tampering. A live MySQL/MariaDB shell is given, and the task is to find the trial subject whose primary efficacy result was edited after the official lock date for the Veltrexa study.

## Concept

In a clinical trial, once a study's database is "locked" at a fixed date, any edit made after that date is a serious protocol violation, clear evidence of data tampering. A live MySQL/MariaDB shell is given, and the task is to find the trial subject whose primary efficacy result was edited after the official lock date for the Veltrexa study.

## Objective

Reproduce the documented solution for After the Lock and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Explore the schema before writing any query
- Step 3: Join results to subjects and studies, then compare dates
- Step 3: Join results to subjects and studies, then compare dates (command 2)
- Flag

## Phases

### analysis: Step 1: Explore the schema before writing any query

Jumping straight to a complex query without understanding the tables is a common beginner mistake. The very first thing to do in any SQL challenge is simply look around: DESCRIBE each table to see its columns. This reveals that studies stores a data_lock_date, subjects links a subject_code to a study, and results stores each measurement together with a modified_at timestamp, everything needed for the task, no extra joins required.

Documented artifact:
aurora> SHOW DATABASES;
-- aurora_trials, aurora_ehr, aurora_pharmacy, ...

aurora> USE aurora_trials;
aurora> SHOW TABLES;
-- studies, subjects, results, data_changes, ...

**Expected:** reveals that studies stores a data_lock_date, subjects links a subject_code to a study, and results stores each measurement together with a modified_at timestamp, everything needed for the task, no extra joins required.

### analysis: Step 3: Join results to subjects and studies, then compare dates

The core idea: for every result row belonging to this study whose measure is the primary efficacy endpoint, check whether its modified_at timestamp comes after the study's own data_lock_date. A single, unambiguous row came back: subject VELT-0137 had their primary efficacy result edited five days after the study was supposed to be frozen.

Documented artifact:
SELECT sub.subject_code, r.measure, r.modified_at, s.data_lock_date
FROM results r
JOIN subjects sub ON r.subject_id = sub.subject_id
JOIN studies s ON sub.study_id = s.study_id
WHERE s.study_id = 1
  AND r.measure = 'primary_efficacy_delta'
  AND r.modified_at > s.data_lock_date;

### analysis: Step 3: Join results to subjects and studies, then compare dates (command 2)

The core idea: for every result row belonging to this study whose measure is the primary efficacy endpoint, check whether its modified_at timestamp comes after the study's own data_lock_date. A single, unambiguous row came back: subject VELT-0137 had their primary efficacy result edited five days after the study was supposed to be frozen.

Documented artifact:
+--------------+-------------------------+---------------------+----------------+
| subject_code | measure                 | modified_at          | data_lock_date |
+--------------+-------------------------+---------------------+----------------+
| VELT-0137    | primary_efficacy_delta  | 2025-12-06 23:14:00  | 2025-12-01     |
+--------------+-------------------------+---------------------+----------------+

### flag_recovery: Flag

Lesson: timestamp columns are often the quiet trail of evidence in a database; comparing them against a business rule (here, a lock date) is enough to catch the tampering. ← Back to index

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/sql/after-the-lock.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/sql/after-the-lock.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
