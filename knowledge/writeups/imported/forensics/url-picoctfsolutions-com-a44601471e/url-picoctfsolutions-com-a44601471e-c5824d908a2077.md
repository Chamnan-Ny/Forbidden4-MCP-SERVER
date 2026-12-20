# Redaction gone wrong picoCTF 2022 Solution - picoctf 2022 redaction gone wrong

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A647F5CED40E6B13`
> Repository: url/picoctfsolutions-com-a44601471e
> Original path: https://picoctfsolutions.com/picoctf-2022-redaction-gone-wrong
> Source: https://picoctfsolutions.com/picoctf-2022-redaction-gone-wrong
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Sensitive text in a PDF was only visually redacted. Convert the PDF to text (or copy/paste) to reveal the hidden flag.

## Concept

Sensitive text in a PDF was only visually redacted. Convert the PDF to text (or copy/paste) to reveal the hidden flag.

## Objective

Apply the documented picoctf 2022 redaction gone wrong technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Sensitive text in a PDF was only visually redacted. Convert the PDF to text (or copy/paste) to reveal the hidden flag.
- picoctf 2022 redaction gone wrong

## Phases

### analysis: Recognize picoctf 2022 redaction gone wrong

Sensitive text in a PDF was only visually redacted. Convert the PDF to text (or copy/paste) to reveal the hidden flag.

### exploitation: picoctf 2022 redaction gone wrong

Apply the documented picoctf 2022 redaction gone wrong technique with challenge-specific parameters and inspect the result.

```bash
sudo
 apt
 install
 poppler-utils
  # or brew install poppler on macOS
```

### analysis: picoctf 2022 redaction gone wrong (implementation 2)

Apply the documented picoctf 2022 redaction gone wrong technique with challenge-specific parameters and inspect the result.

**Expected:** pdftotext
 Financial_Report_for_ABC_Labs.pdf

### analysis: picoctf 2022 redaction gone wrong (implementation 3)

Apply the documented picoctf 2022 redaction gone wrong technique with challenge-specific parameters and inspect the result.

**Expected:** grep
 -oE
 "picoCTF\{.*\}"
 Financial_Report_for_ABC_Labs.txt

## Source

- Repository: `url/picoctfsolutions-com-a44601471e`
- Path: `https://picoctfsolutions.com/picoctf-2022-redaction-gone-wrong`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-redaction-gone-wrong

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
