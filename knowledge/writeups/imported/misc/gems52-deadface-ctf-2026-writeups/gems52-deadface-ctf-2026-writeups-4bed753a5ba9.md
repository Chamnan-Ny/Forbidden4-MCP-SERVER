# Ghost in the Registry

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4DFED7833848A831`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/sql/ghost-in-the-registry.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/sql/ghost-in-the-registry.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Investigators suspect a fabricated patient record is being used to divert controlled substances: a "ghost" patient who receives Schedule II prescriptions but has never actually had a single clinical visit. Since the hospital's systems share one enterprise patient_id across every database, records can be joined across the pharmacy and the clinical record systems to catch the inconsistency.

## Concept

Investigators suspect a fabricated patient record is being used to divert controlled substances: a "ghost" patient who receives Schedule II prescriptions but has never actually had a single clinical visit. Since the hospital's systems share one enterprise patient_id across every database, records can be joined across the pharmacy and the clinical record systems to catch the inconsistency.

## Objective

Reproduce the documented solution for Ghost in the Registry and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Explore both databases involved
- Step 2: One query, two databases
- Step 2: One query, two databases (command 2)
- Flag

## Tools

file

## Phases

### analysis: Step 1: Explore both databases involved

DESCRIBE of each relevant table shows: drugs.dea_schedule stores the DEA controlled-substance schedule (e.g. 'II'), prescriptions links a patient_id to a drug_id, encounters records every clinical visit by patient_id, and patients stores the human-readable mrn (Medical Record Number) to report.

Documented artifact:
aurora> USE aurora_pharmacy;
aurora> SHOW TABLES;
-- prescriptions, drugs, ...

aurora> USE aurora_ehr;
aurora> SHOW TABLES;
-- patients, encounters, ...

**Expected:** shows: drugs.

### analysis: Step 2: One query, two databases

Because MySQL lets us reference tables from different databases in the same query using the database.table syntax, there is no need to export or combine anything manually; a single query joins across aurora_pharmacy and aurora_ehr directly. The logic: find every patient with at least one Schedule II prescription who does not appear anywhere in the encounters table. Exactly one patient matched both conditions: Dana Kessler, MRN AH-0090001, a patient with controlled-substance prescriptions on file

Documented artifact:
SELECT DISTINCT p.patient_id, pt.mrn, pt.first_name, pt.last_name
FROM aurora_pharmacy.prescriptions p
JOIN aurora_pharmacy.drugs d ON p.drug_id = d.drug_id
JOIN aurora_ehr.patients pt ON p.patient_id = pt.patient_id
WHERE d.dea_schedule = 'II'
  AND p.patient_id NOT IN (
    SELECT patient_id FROM aurora_ehr.encounters
    WHERE patient_id IS NOT NULL
  );

### analysis: Step 2: One query, two databases (command 2)

Because MySQL lets us reference tables from different databases in the same query using the database.table syntax, there is no need to export or combine anything manually; a single query joins across aurora_pharmacy and aurora_ehr directly. The logic: find every patient with at least one Schedule II prescription who does not appear anywhere in the encounters table. Exactly one patient matched both conditions: Dana Kessler, MRN AH-0090001, a patient with controlled-substance prescriptions on file

Documented artifact:
+------------+------------+------------+-----------+
| patient_id | mrn        | first_name | last_name |
+------------+------------+------------+-----------+
| 1060       | AH-0090001 | Dana       | Kessler   |
+------------+------------+------------+-----------+

### flag_recovery: Flag

Lesson: a NOT IN subquery across two related tables, even across two separate databases, is a simple and powerful way to find records that should logically never exist together. ← Back to index

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/sql/ghost-in-the-registry.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/sql/ghost-in-the-registry.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
