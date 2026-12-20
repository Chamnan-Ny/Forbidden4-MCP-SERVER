# G&P+lists - Digital Forensics Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D33EBDF06168BFD`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Basic/G&P List/G&P List.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Basic/G&P%20List/G&P%20List.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

Just Open the File and Capture the flag. Submission in MD5. File: G&P+lists.docx

## Concept

Since .docx files are ZIP archives, I used:

## Objective

Reproduce the documented solution for G&P+lists - Digital Forensics Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis with Binwalk
- Extracting Files
- Reading the Flag

## Tools

file, binwalk

## Phases

### analysis: Analysis with Binwalk

Since .docx files are ZIP archives, I used:

```bash
binwalk G&P+lists.docx
```

### exfiltration: Extracting Files

To extract embedded data:

```bash
binwalk -e G&P+lists.docx
```

### flag_recovery: Reading the Flag

Output:

```bash
cat Flag.txt
```

**Expected:** 877c1fa0445adaedc5365d9c139c5219

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Basic/G&P List/G&P List.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Basic/G&P%20List/G&P%20List.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
