# File Found Challenge Description

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE854E6638E4E2EF`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/File Found/File Found.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/File%20Found/File%20Found.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

We found the following file on a machine, we know it contains a secret but we do not know what this file is can you help us obtain the code?

## Concept

We found the following file on a machine, we know it contains a secret but we do not know what this file is can you help us obtain the code?

## Objective

Reproduce the documented solution for File Found Challenge Description and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Identifying the File
- Getting the Readable Text
- Using Bash
- Final Flag

## Tools

strings, file

## Phases

### analysis: Identifying the File

First, we check the file type using the file command.

```bash
file foundfile
```

### analysis: Getting the Readable Text

Next, we use the strings command to extract readable text from the file. We get the following text: This looks like a Caesar cipher.

```bash
strings foundfile
```

**Expected:** <REDACTED_FLAG>

### analysis: Using Bash

We can also decode it using a Bash script:

```bash
text="<REDACTED_FLAG>"

for I in $(seq 25); do
    echo $I $text | tr $(printf %${I}s | tr ' ' '.')\A-Z A-ZA-Z
done
```

### flag_recovery: Final Flag

The Flag is :

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/File Found/File Found.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/File%20Found/File%20Found.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
