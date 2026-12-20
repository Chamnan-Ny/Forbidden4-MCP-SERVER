# Photo Message Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E140F1299FFD08BC`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: misc/Photo-Message/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/misc/Photo-Message/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

0. Download the provided files 1. Check how.txt Decode rot13 2. Once you decrypt the quote search it up on google 3. Connect the dots and realize this is related to Sherlock Holmes, and more specifically the dancing men cipher. Realize that the photos provided has a hidden message in front of you and simply decrypt it using the dancing men cipher tool from dcode as detailed below Step 1 Step 2 4. stepone.png first part of the cipher, steptwo.png is the second. This uses dancing men cipher, the photos have been heavily edited/messed with but we've playtested and confirmed it to be easily visible with a few modifications to the photos. See above ^^ https://www.dcode.fr/dancing-men-cipher 5. Ge

## Concept

0. Download the provided files 1. Check how.txt Decode rot13 2. Once you decrypt the quote search it up on google 3. Connect the dots and realize this is related to Sherlock Holmes, and more specifically the dancing men cipher. Realize that the photos provided has a hidden message in front of you and simply decrypt it using the dancing men cipher tool from dcode as detailed below Step 1 Step 2 4. stepone.png first part of the cipher, steptwo.png is the second. This uses dancing men cipher, the photos have been heavily edited/messed with but we've playtested and confirmed it to be easily visible with a few modifications to the photos. See above ^^ https://www.dcode.fr/dancing-men-cipher 5. Ge

## Objective

Reproduce the documented solution for Photo Message Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Author: Qurti
- Author: Qurti (command 2)

## Tools

file, dcode, sherlock

## Phases

### analysis: Author: Qurti

0. Download the provided files 1. Check how.txt Decode rot13 2. Once you decrypt the quote search it up on google 3. Connect the dots and realize this is related to Sherlock Holmes, and more specifically the dancing men cipher. Realize that the photos provided has a hidden message in front of you and simply decrypt it using the dancing men cipher tool from dcode as detailed below Step 1 Step 2 4. stepone.png first part of the cipher, steptwo.png is the second. This uses dancing men cipher, the p

```bash
7z a -tzip -mem=AES256 -p nothing.zip secret.txt
X = Capitalized letter

rot

"Jung bar zna pna vairag, nabgure pna qvfpbire."
```

**Expected:** "What one man can invent, another can discover."

### analysis: Author: Qurti (command 2)

0. Download the provided files 1. Check how.txt Decode rot13 2. Once you decrypt the quote search it up on google 3. Connect the dots and realize this is related to Sherlock Holmes, and more specifically the dancing men cipher. Realize that the photos provided has a hidden message in front of you and simply decrypt it using the dancing men cipher tool from dcode as detailed below Step 1 Step 2 4. stepone.png first part of the cipher, steptwo.png is the second. This uses dancing men cipher, the p

Documented artifact:
H1dden M3Ssage
Strike the Bank of England at dawn, gold reserves to fund the Professor's empire. No traces  NO ISSSUES, IF THERES ISSUES SOLVE IT.

Flag: <REDACTED_FLAG>

Congratz for solving my challenge!

**Expected:** "What one man can invent, another can discover."

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `misc/Photo-Message/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/misc/Photo-Message/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
