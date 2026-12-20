# hideme picoCTF 2023 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F22D5777691FC47`
> Repository: url/picoctfsolutions-com-822b43b186
> Original path: https://picoctfsolutions.com/picoctf-2023-hideme
> Source: https://picoctfsolutions.com/picoctf-2023-hideme
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

Every file gets a flag. The SOC analyst saw one image been sent back and forth between two people. They decided to investigate and found out that there was more than what meets the eye here. Setup Download flag.png Download the flag.png file from the artifacts server. bash

## Concept

Every file gets a flag. The SOC analyst saw one image been sent back and forth between two people. They decided to investigate and found out that there was more than what meets the eye here. Setup Download flag.png Download the flag.png file from the artifacts server. bash

## Objective

Reproduce the documented solution for hideme picoCTF 2023 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

wget, strings, file, binwalk, steghide, zsteg, foremost, sleuthkit

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. Not sure what binwalk does or when to use it? The Introduction to Steganography Tools post explains binwalk alongside zsteg, steghide, and Stegsolve. 1. Step 1Analyze the PNG file with binwalkObservationThe description says there is more to the PNG than meets the eye, which points at data embedded in the file rather than visible steganography. binwalk scans for magic-byte signatures and will reveal any append

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-822b43b186`
- Path: `https://picoctfsolutions.com/picoctf-2023-hideme`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-hideme

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
