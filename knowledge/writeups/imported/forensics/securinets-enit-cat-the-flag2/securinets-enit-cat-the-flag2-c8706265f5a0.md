# Chrome Footprints Challenge - Organizer Guide

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FF257BC5B89C4488`
> Repository: securinets-enit/cat-the-flag2
> Original path: Forensics/challenge3_chrome_footprints/chrome_footprints_challenge/organizer_files/README.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge3_chrome_footprints/chrome_footprints_challenge/organizer_files/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge Name: Chrome Footprints in Sidi Bou Said Category: Digital Forensics Difficulty: Intermediate to Advanced Estimated Time: 15-25 minutes Points: 500

## Concept

Players examine the Chrome profile structure Identify suspicious extensions (Zodiac-Helper) Notice the machmoum/jasmine theme

## Objective

Reproduce the documented solution for Chrome Footprints Challenge - Organizer Guide and recover the flag.

## Prerequisites

- Basic Forensics Tools: strings, grep, file Database Tools: sqlite3 Text Editors: Any text editor Programming: Python for decryption (optional)

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Finding the Encrypted Data
- 2. Discovering the Decryption Method
- 2. Discovering the Decryption Method** (command 2)

## Tools

python, strings, file

## Phases

### analysis: **1. Finding the Encrypted Data**

The encrypted data is stored in the Local Extension Settings for the Zodiac-Helper extension:

```bash
# Location: profile/Default/Local Extension Settings/mplghmkobfajdnppdjmclfcachmezzzz/
# Files: 000001.log, 000002.log, 000003.log, 000004.log

# Content:
k:pref://helper/chunk/1
v:PgQAHR8GGwgZEiYmJA==

k:pref://helper/chunk/2
v:Ow5cAwILCQEDFAUyNQ==

k:pref://helper/chunk/3
v:UAkfPQZdGD40NzkF

k:pref://helper/chunk/4
v:RA9dFDw8GlwYWUwc
```

### exploitation: **2. Discovering the Decryption Method**

Players can find hints in multiple places: Extension Background Script: Vault HTML Page:

```javascript
const vaultData = {
    encrypted: true,
    method: "XOR",
    keySource: "jasmine_essence_2024",
    chunks: [...]
};
```

### exploitation: **2. Discovering the Decryption Method** (command 2)

Players can find hints in multiple places: Extension Background Script: Vault HTML Page:

Documented artifact:
Method: XOR with jasmine essence
Key Source: jasmine_essence_2024

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `Forensics/challenge3_chrome_footprints/chrome_footprints_challenge/organizer_files/README.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge3_chrome_footprints/chrome_footprints_challenge/organizer_files/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
