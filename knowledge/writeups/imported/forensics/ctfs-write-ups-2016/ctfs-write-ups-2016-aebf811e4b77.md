# Cyber Security Challenge 2016: Rebuild the hidden picture

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-253A9C31706D13EA`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/Digital Forensics/Rebuild-The-Hidden-Picture/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Digital%20Forensics/Rebuild-The-Hidden-Picture/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: Digital Forensics Points: 30 Challenge designer: Yves Vandermeer Description: Provide MD5 hash value for the JPEG picture file hidden by a suspect in this file Note: Criminals are known to mess with their files to make your life harder, avoid the blocks that they tried to wipe. Hints: Use file type headers Use file type trailers

## Concept

Category: Digital Forensics Points: 30 Challenge designer: Yves Vandermeer Description: Provide MD5 hash value for the JPEG picture file hidden by a suspect in this file Note: Criminals are known to mess with their files to make your life harder, avoid the blocks that they tried to wipe. Hints: Use file type headers Use file type trailers

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: Rebuild the hidden picture and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file, foremost

## Phases

### analysis: Write-up

Use foremost to extract the image: foremost -t jpeg,png FCCU_E.dd Once we open the image, we can see that it is not prefect. a simple xdd command shows “blocks” of zeroes. A deeper search show that “Zeroed” blocks are at sector 3000 (3000 sectors), and 9000 (3000 sectors). It’s now time to extract only “good” sectors and avoid zeroed ones. Something like : Solution 221fda8d1e083526038c6e1fa82d49f6

Documented artifact:
dd if=test.jpg count=3000 > result.jpg  
dd if=test.jpg count=3000 skip=6000 >> result.jpg
dd if=test.jpg count=3562 skip=12000 >> result.jpg

**Expected:** shows “blocks” of zeroes.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/Digital Forensics/Rebuild-The-Hidden-Picture/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Digital%20Forensics/Rebuild-The-Hidden-Picture/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
