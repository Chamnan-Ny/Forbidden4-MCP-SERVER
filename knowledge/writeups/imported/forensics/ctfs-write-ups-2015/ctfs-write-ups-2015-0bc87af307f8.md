# EasyCTF 2015: Rest in Pepperoni-Pizzas (100)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-656F73A82A17B00B`
> Repository: ctfs/write-ups-2015
> Original path: easyctf-2015/forensics/rest-in-pepperoni-pizzas/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/rest-in-pepperoni-pizzas/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Easyctf 2015
**Difficulty:** 

## Description

by polym This write-up is based on following write-ups: We are given a PDF: We see a picture hidden behind the "Nothing to see here" layer and use foremost to extract the picture: The picture is a puzzle that we have to solve to get the flag: The solved puzzle spells the flag, <REDACTED_FLAG>:

## Concept

by polym This write-up is based on following write-ups: We are given a PDF: We see a picture hidden behind the "Nothing to see here" layer and use foremost to extract the picture: The picture is a puzzle that we have to solve to get the flag: The solved puzzle spells the flag, <REDACTED_FLAG>:

## Objective

Reproduce the documented solution for EasyCTF 2015: Rest in Pepperoni-Pizzas (100) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

foremost

## Phases

### analysis: Write-up

by polym This write-up is based on following write-ups: We are given a PDF: We see a picture hidden behind the "Nothing to see here" layer and use foremost to extract the picture: The picture is a puzzle that we have to solve to get the flag: The solved puzzle spells the flag, <REDACTED_FLAG>:

```bash
foremost ripinpizzas.pdf
Processing: ripinpizzas.pdf
|*|
tree output
output/
├── audit.txt
├── jpg
│   └── 00000001.jpg
└── pdf
    └── 00000000.pdf

2 directories, 3 files
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `easyctf-2015/forensics/rest-in-pepperoni-pizzas/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/rest-in-pepperoni-pizzas/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
