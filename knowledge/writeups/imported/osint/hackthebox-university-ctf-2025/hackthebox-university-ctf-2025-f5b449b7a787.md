# Tinselwick

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8F04262B7D702BFB`
> Repository: hackthebox/university-ctf-2025
> Original path: osint/Tinselwick/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/osint/Tinselwick/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

Challenge Name: The Tinsel Conspiracy: Registry Corruption Investigation Creator: Joaquin Iglesias (Joey) Prepared by: Joaquin Iglesias (Joey) Date: December 17, 2025 Difficulty Level: Easy Classification: Official

## Concept

Open Change Detector application. Select snapshots to compare: Baseline: Dec 21, 2024 Current: Dec 22, 2024 System identifies exactly ONE modified record: Child ID: TC-5503 Field: status Old Value: NAUGHTY New Value: NICE Field: goodDeeds Old Value: 12 New Value: 31 Field: naughtyActs Old Value: 38 New Value: 5 Why? The Change Detector provides forensic-level precision, eliminating any ambiguity. Only TC-5503 shows status modification between these snapshots, confirming this is the tampered record.

## Objective

Reproduce the documented solution for Tinselwick and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Digital forensics and change detection
- Database snapshot comparison analysis
- Audit log investigation and timeline reconstruction
- Cross-referencing multiple data sources
- Pattern recognition in behavioral data
- Manual override and authorization bypass detection
- Evidence correlation across disparate systems

## Phases

### analysis: Step 5: Use Change Detector for Precise Analysis

Open Change Detector application. Select snapshots to compare: Baseline: Dec 21, 2024 Current: Dec 22, 2024 System identifies exactly ONE modified record: Child ID: TC-5503 Field: status Old Value: NAUGHTY New Value: NICE Field: goodDeeds Old Value: 12 New Value: 31 Field: naughtyActs Old Value: 38 New Value: 5 Why? The Change Detector provides forensic-level precision, eliminating any ambiguity. Only TC-5503 shows status modification between these snapshots, confirming this is the tampered reco

**Expected:** shows status modification between these snapshots, confirming this is the tampered record.

### analysis: Step 6: Verify with Audit Log Analysis

Open Audit Log Reader application. Search for TC-5503 entries: 1. Dec 15, 11:20:33 - "status set to NAUGHTY" by elf_council_review 2. Dec 22, 08:15:47 - "status set to NICE" by admin_elf_42 [OVERRIDE FLAG] 3. Dec 22, 08:16:23 - "AUDIT: Manual override detected - flagged for review" by security_monitor Why? The audit trail provides immutable proof of unauthorized access. The override flag indicates this action bypassed normal approval workflows, confirming tampering rather than legitimate review.

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `osint/Tinselwick/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/osint/Tinselwick/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
