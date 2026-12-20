# Too Good to be True

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7959D801C7A3C00B`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/sql/too-good-to-be-true.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/sql/too-good-to-be-true.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The aurora_trials database holds clinical-trial data for a drug called Veltrexa. Somewhere in the results, one subject's recorded value looks artificially inflated compared to everyone else. The challenge is to find that outlier record.

## Concept

The aurora_trials database holds clinical-trial data for a drug called Veltrexa. Somewhere in the results, one subject's recorded value looks artificially inflated compared to everyone else. The challenge is to find that outlier record.

## Objective

The aurora_trials database holds clinical-trial data for a drug called Veltrexa. Somewhere in the results, one subject's recorded value looks artificially inflated compared to everyone else. The challenge is to find that outlier record.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2: Establishing a statistical baseline
- Step 3: Flagging the outlier
- Flag

## Phases

### analysis: Step 2: Establishing a statistical baseline

With a single measure and visit to compare, the natural baseline is the sample mean and standard deviation of that measure across all subjects:

Documented artifact:
SELECT AVG(value) AS mean_val, STDDEV(value) AS std_val
FROM results
WHERE measure = 'primary_efficacy_delta' AND visit = 'Week 24';
-- mean_val = 2.965, std_val = 2.8067

### flag_recovery: Step 3: Flagging the outlier

A value more than 3 standard deviations above the mean is a standard statistical threshold for an outlier (mean + 3σ ≈ 11.39): Exactly one record cleared the threshold, with a value of 22.00 against a mean of ~3, the falsified result.

Documented artifact:
SELECT subject_id, value
FROM results
WHERE measure = 'primary_efficacy_delta'
  AND visit = 'Week 24'
  AND value > (
    SELECT AVG(value) + 3 * STDDEV(value)
    FROM results
    WHERE measure = 'primary_efficacy_delta' AND visit = 'Week 24'
  );

### flag_recovery: Flag

← Back to index

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/sql/too-good-to-be-true.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/sql/too-good-to-be-true.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
