# Hidden

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3C3E64F99B26DE3`
> Repository: silly-lily/CTF-Writeups
> Original path: 2025_Cyber_Sentinel/Forensics/Hidden/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_Cyber_Sentinel/Forensics/Hidden/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2025 Cyber Sentinel
**Difficulty:** 

## Description

Analysts recovered a suspicious image from a threat actor’s social media account. At first glance, it looks like an innocent selfie - but insider reports suggest that a flag might be hiding in the image metadata. Can you extract it? Challenge Files: selfie.png

## Concept

Reproduce the documented solution for Hidden and recover the flag.

## Objective

Reproduce the documented solution for Hidden and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Flag

## Tools

file, exiftool

## Phases

### flag_recovery: Flag

We can use the exiftool to view the file metadata. The flag is the comment:

```bash
exiftool selfie.png
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2025_Cyber_Sentinel/Forensics/Hidden/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_Cyber_Sentinel/Forensics/Hidden/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
