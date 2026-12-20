# NAS coal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2FC8B0F5F22BF86F`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: NAS-coal-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/NAS-coal-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A .pptm file is an Open XML ZIP package. Its VBA project is stored at ppt/vbaProject.bin. The project contains a module named MediaCache. The module source defines an encoded string. Decoding that value as Base64 and then UTF-16LE reveals a PowerShell text block. The flag appears in the $campaign value: RefreshCache only sends its assembled text to Debug.Print. The flag can be recovered by reading the project data; the presentation does not need to run its macro.

## Concept

A .pptm file is an Open XML ZIP package. Its VBA project is stored at ppt/vbaProject.bin. The project contains a module named MediaCache. The module source defines an encoded string. Decoding that value as Base64 and then UTF-16LE reveals a PowerShell text block. The flag appears in the $campaign value: RefreshCache only sends its assembled text to Debug.Print. The flag can be recovered by reading the project data; the presentation does not need to run its macro.

## Objective

Reproduce the documented solution for NAS coal and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Finding the source
- Reproducing the result
- Result

## Tools

python, file

## Phases

### exploitation: Finding the source

A .pptm file is an Open XML ZIP package. Its VBA project is stored at ppt/vbaProject.bin. The project contains a module named MediaCache. The module source defines an encoded string. Decoding that value as Base64 and then UTF-16LE reveals a PowerShell text block. The flag appears in the $campaign value: RefreshCache only sends its assembled text to Debug.Print. The flag can be recovered by reading the project data; the presentation does not need to run its macro.

**Expected:** $campaign = '<REDACTED_FLAG>'

### analysis: Reproducing the result

Python 3.10 or newer is recommended. Expected output:

```bash
python solve.py
python solve.py challenge/gem_collection.pptm
```

**Expected:** <REDACTED_FLAG>

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `NAS-coal-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/NAS-coal-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
