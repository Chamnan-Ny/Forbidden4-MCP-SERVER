# IceCTF 2015: Document Troubles

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D966C3C61BC5591D`
> Repository: ctfs/write-ups-2015
> Original path: icectf-2015/forensics/document-troubles/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/icectf-2015/forensics/document-troubles/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** IceCTF 2015
**Difficulty:** 

## Description

by polym We are given a file with a .docx file extension. However, in reality, it actually is a zip file, which contains a file named flag.txt that contains our flag: The flag is this_would_be_the_flag_you_are_looking_for. PS: It could be that Window's .docx files are zip files in general - haven't looked that up.

## Concept

by polym We are given a file with a .docx file extension. However, in reality, it actually is a zip file, which contains a file named flag.txt that contains our flag: The flag is this_would_be_the_flag_you_are_looking_for. PS: It could be that Window's .docx files are zip files in general - haven't looked that up.

## Objective

Reproduce the documented solution for IceCTF 2015: Document Troubles and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

by polym We are given a file with a .docx file extension. However, in reality, it actually is a zip file, which contains a file named flag.txt that contains our flag: The flag is this_would_be_the_flag_you_are_looking_for. PS: It could be that Window's .docx files are zip files in general - haven't looked that up.

```bash
+bash-4.3$ file file.docx
file.docx: Zip archive data, at least v2.0 to extract
+bash-4.3$ 7z x file.docx -oout

7-Zip [64] 9.20  Copyright (c) 1999-2010 Igor Pavlov  2010-11-18
p7zip Version 9.20 (locale=utf8,Utf16=on,HugeFiles=on,8 CPUs)

Processing archive: file.docx

Extracting  word/numbering.xml
Extracting  word/settings.xml
Extracting  word/fontTable.xml
Extracting  word/styles.xml
Extracting  word/document.xml
Extracting  word/_rels/document.xml.rels
Extracting  _rels/.rels
Extracting  [Content_Types].xml
Extracting  flag.txt

Everything is Ok

Files: 9
Size:       13393
Compressed: 4385
+bash-4.3$ cd out/
+bash-4.3$ cat flag.txt
this_would_be_the_flag_you_are_looking_for
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `icectf-2015/forensics/document-troubles/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/icectf-2015/forensics/document-troubles/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
