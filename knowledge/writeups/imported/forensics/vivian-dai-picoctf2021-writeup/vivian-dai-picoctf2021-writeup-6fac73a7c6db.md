# Matryoshka doll

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0E5E43510051E31E`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Forensics/Matryoshka doll/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Forensics/Matryoshka%20doll/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Matryoshka dolls are a set of wooden dolls of decreasing size placed one inside another. What's the final one? Image: this

## Concept

Matryoshka dolls are a set of wooden dolls of decreasing size placed one inside another. What's the final one? Image: this

## Objective

Reproduce the documented solution for Matryoshka doll and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Alternative Approach

## Tools

python, file, binwalk

## Phases

### analysis: Alternative Approach

You can also use Binwalk. it's a tool that allows you to search binary images for embedded files and executable code. I found a zip file inside and extracted it using this command: visit this link to learn more.

```bash
binwalk -e dolls.png
```

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Forensics/Matryoshka doll/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Forensics/Matryoshka%20doll/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
