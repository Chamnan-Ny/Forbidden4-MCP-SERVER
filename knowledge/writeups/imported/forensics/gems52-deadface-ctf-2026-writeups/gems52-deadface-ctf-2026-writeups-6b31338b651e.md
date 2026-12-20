# Upon the Throne

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-610EB3D020086C81`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/sql/upon-the-throne.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/sql/upon-the-throne.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Access is given to a MariaDB server hosting several DEADFACE-related databases. The challenge asks to identify a specific individual by cross-referencing records that are split across two separate databases on the same server.

## Concept

Access is given to a MariaDB server hosting several DEADFACE-related databases. The challenge asks to identify a specific individual by cross-referencing records that are split across two separate databases on the same server.

## Objective

Access is given to a MariaDB server hosting several DEADFACE-related databases. The challenge asks to identify a specific individual by cross-referencing records that are split across two separate databases on the same server.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Step 1: Mapping the databases
- Step 2: Cross-database join
- Flag

## Phases

### analysis: Step 1: Mapping the databases

Two databases stood out: aurora_audit (containing a users table) and aurora_ehr (containing a providers table). Describing both tables showed they shared a common linking column, handler_ref.

Documented artifact:
MariaDB> SHOW DATABASES;
-- aurora_audit, aurora_ehr, aurora_pharmacy, aurora_trials,
-- information_schema, performance_schema

**Expected:** showed they shared a common linking column, handler_ref.

### analysis: Step 2: Cross-database join

MariaDB allows fully-qualified database.table references, making a join across two separate schemas possible in a single query: The join resolved to a single matching record, identifying the handler's alias.

Documented artifact:
SELECT u.*, p.*
FROM aurora_audit.users AS u
JOIN aurora_ehr.providers AS p
  ON u.handler_ref = p.handler_ref;

### flag_recovery: Flag

← Back to index

Documented artifact:

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/sql/upon-the-throne.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/sql/upon-the-throne.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
