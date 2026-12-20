# you have been hacked Challenge Description

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF7D79D645120B1E`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/you have been hacked/you have been hacked.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/you%20have%20been%20hacked/you%20have%20been%20hacked.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

we can hide secret messages, try to capture the flag. Submit answer in MD5

## Concept

After testing different steganography methods, the hidden data was successfully extracted using OpenStego (version 0.6.1). Download link: https://github.com/syvaidya/openstego/releases/tag/openstego-0.6.1

## Objective

Reproduce the documented solution for you have been hacked Challenge Description and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- File Identification
- Final Flag

## Tools

file

## Phases

### analysis: File Identification

The file type can be checked using: The output confirms that the file is an image with a .png extension.

```bash
file Youve_Been_Hacked.jpg.png
```

**Expected:** output confirms that the file is an image with a .

### flag_recovery: Final Flag

The Flag is :

**Expected:** ff78f08dd0f66dcf366065debfc1e55f

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/you have been hacked/you have been hacked.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/you%20have%20been%20hacked/you%20have%20been%20hacked.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
