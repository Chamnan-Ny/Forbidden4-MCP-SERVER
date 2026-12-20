# Redaction gone wrong

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6419496633719369`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Forensics/Redaction_gone_wrong.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Forensics/Redaction_gone_wrong.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/290

## Concept

Challenge link: https://learn.cylabacademy.org/library/290

## Objective

Reproduce the documented solution for Redaction gone wrong and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/290

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MUBARAK MIKAIL

Description:
Now you DON’T see me.
This report has some critical data in it, some of which have been redacted correctly, while some were not. 
 
Can you find an important key that was not redacted properly?
 
Hints:
1. How can you be sure of the redaction?

### exploitation: Solution

Open up the PDF-document in any PDF-reader that enables you to select and copy all text in the document. Why not use the keyboard shortcuts CTRL+ A to select all text and the CTRL + C to copy it? Here, I opened the document in the Firefox web browser. Then paste the text into a text editor and you will get (apart from the flag redacted here)

**Expected:** Financial Report for ABC Labs, Kigali, Rwanda for the year 2021.
Breakdown - Just painted over in MS word.
Cost Benefit Analysis
Credit Debit
This is not the flag, keep looking
Expenses from the
<REDACTED_FLAG>
Redacted document.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Forensics/Redaction_gone_wrong.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Forensics/Redaction_gone_wrong.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
