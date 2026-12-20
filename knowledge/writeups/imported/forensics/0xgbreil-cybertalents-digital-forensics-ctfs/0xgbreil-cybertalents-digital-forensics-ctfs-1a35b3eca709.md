# deleted Challenge Description

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37110818C5DA12F6`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/deleted/deleted.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/deleted/deleted.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

hi john i need your assistance to recover my drive

## Concept

The provided file is an .E01 forensic image. I used the file command to identify its format: The output shows that it is an EnCase image file format, a forensic disk image format commonly used to store and analyze digital evidence.

## Objective

Reproduce the documented solution for deleted Challenge Description and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- File Analysis

## Tools

file, john

## Phases

### analysis: File Analysis

The provided file is an .E01 forensic image. I used the file command to identify its format: The output shows that it is an EnCase image file format, a forensic disk image format commonly used to store and analyze digital evidence.

```bash
file deleted.E01
```

**Expected:** output shows that it is an EnCase image file format, a forensic disk image format commonly used to store and analyze digital evidence.

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/deleted/deleted.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/deleted/deleted.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
