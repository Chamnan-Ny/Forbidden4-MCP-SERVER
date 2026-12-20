# Hot Off The Press (malware, 879 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-382EC62E2876FFBF`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: temp/malware_hot_off_the_press/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/malware_hot_off_the_press/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Download the challenge file and see it has no extension. Use file and see it is a UHarc archive data file. Found UHARC extractor software and extracted the file. It has an extension of .ps1. .ps1 stands for list powershell commands and can be read with a text editor. I struggled with de-obfuscating this code for hours. I finally stumbled onto a video from John Hammond talking about this exact malware and he walks through how to do it using Remnux. I downloaded the remnux iso and followed along step by step and now have the encoded flag. flag=%66%6c%61%67%7b%64%62%66%65%35%66%37%35%35%61%38%39%38%63%65%35%66%32%30%38%38%62%30%38%39%32%38%35%30%62%66%37%7d Decode from hex to get the flag.

## Concept

Download the challenge file and see it has no extension. Use file and see it is a UHarc archive data file. Found UHARC extractor software and extracted the file. It has an extension of .ps1. .ps1 stands for list powershell commands and can be read with a text editor. I struggled with de-obfuscating this code for hours. I finally stumbled onto a video from John Hammond talking about this exact malware and he walks through how to do it using Remnux. I downloaded the remnux iso and followed along step by step and now have the encoded flag. flag=%66%6c%61%67%7b%64%62%66%65%35%66%37%35%35%61%38%39%38%63%65%35%66%32%30%38%38%62%30%38%39%32%38%35%30%62%66%37%7d Decode from hex to get the flag.

## Objective

Reproduce the documented solution for Hot Off The Press (malware, 879 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, john

## Phases

### exploitation: Solution

Download the challenge file and see it has no extension. Use file and see it is a UHarc archive data file. Found UHARC extractor software and extracted the file. It has an extension of .ps1. .ps1 stands for list powershell commands and can be read with a text editor. I struggled with de-obfuscating this code for hours. I finally stumbled onto a video from John Hammond talking about this exact malware and he walks through how to do it using Remnux. I downloaded the remnux iso and followed along s

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `temp/malware_hot_off_the_press/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/malware_hot_off_the_press/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
