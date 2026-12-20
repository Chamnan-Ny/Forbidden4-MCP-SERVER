# Search in Trash Challenge Description

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2337BF2DE09946C0`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/Search in Trash/Search in Trash.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Search%20in%20Trash/Search%20in%20Trash.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

My HDD was destroyed in an accident. However, I was able to recover my recycle bin file. Can you know the flag?

## Concept

My HDD was destroyed in an accident. However, I was able to recover my recycle bin file. Can you know the flag?

## Objective

Reproduce the documented solution for Search in Trash Challenge Description and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- File Identification
- Analyzing the File
- Alternative Method
- Final Flag

## Tools

strings, file

## Phases

### analysis: File Identification

To determine the file type, the following command was used:

```bash
file search-trash
```

### analysis: Analyzing the File

The file was analyzed using the rifiuti2 tool, which is designed to parse Windows Recycle Bin metadata and extract details about deleted files such as file names, original paths, and timestamps. During the analysis, a file name was identified that appears to contain the flag.

```bash
rifiuti2 search-trash
```

### analysis: Alternative Method

Another way to retrieve the flag is by using the strings command:

```bash
strings search-trash | grep -i flag
```

### flag_recovery: Final Flag

The Flag is :

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/Search in Trash/Search in Trash.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Search%20in%20Trash/Search%20in%20Trash.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
