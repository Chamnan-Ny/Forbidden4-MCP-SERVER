# Antonia Challenge Description

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93D0999AE6A63495`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/Antonia/Antonia .md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Antonia/Antonia%20.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

We can see that the challenge file has the .ad1 extension, which is a forensic image format. We will use a tool like FTK Imager to open it. We can see three files, including the image. Since we need to calculate the hash of the image, we will extract it by double-clicking on it, then selecting Export File, and saving it to our computer.

## Concept

We can see that the challenge file has the .ad1 extension, which is a forensic image format. We will use a tool like FTK Imager to open it. We can see three files, including the image. Since we need to calculate the hash of the image, we will extract it by double-clicking on it, then selecting Export File, and saving it to our computer.

## Objective

Reproduce the documented solution for Antonia Challenge Description and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Calculating the Hash and Getting the Flag
- Final Flag

## Tools

file

## Phases

### flag_recovery: Calculating the Hash and Getting the Flag

We will calculate the hash of the image. The easiest way is to use a tool like HashCalc on Windows. We only need the MD5 and SHA1 hashes because the flag format is:

**Expected:** <REDACTED_FLAG>

### flag_recovery: Final Flag

The Flag is :

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/Antonia/Antonia .md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Antonia/Antonia%20.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
