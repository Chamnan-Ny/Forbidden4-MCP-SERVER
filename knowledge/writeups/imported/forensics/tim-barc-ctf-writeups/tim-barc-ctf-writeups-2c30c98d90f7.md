# cyber defenders maranhao lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40283B23664F3A30`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_maranhao_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_maranhao_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Maranhao Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Easy Tools Used: FTK Imager, EvtxECmd, Timeline Explorer, DB Browser for SQLite, MFTECmd, VirusTotal Summary: This lab involves investigating a host compromised by the Maranhao Stealer, which historically targets gamers. The victim downloaded a seemingly legitimate game mod launcher that contained a ZIP archive with a trojanised installer. Execution of this installer silently deployed a dropper binary, which then staged a secondary payload called updater.exe. The secondary payload established persistence via a Run key in the registry. The malware performed extensive reconnaissance using WMI commands, terminated browser processes, collected credentials from Edge, and communicated with C2 servers. Read here for a full report on the Maranhao Stealer explored in this lab. Scenario: A gaming enthusiast in a known o

## Concept

Maranhao Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Easy Tools Used: FTK Imager, EvtxECmd, Timeline Explorer, DB Browser for SQLite, MFTECmd, VirusTotal Summary: This lab involves investigating a host compromised by the Maranhao Stealer, which historically targets gamers. The victim downloaded a seemingly legitimate game mod launcher that contained a ZIP archive with a trojanised installer. Execution of this installer silently deployed a dropper binary, which then staged a secondary payload called updater.exe. The secondary payload established persistence via a Run key in the registry. The malware performed extensive reconnaissance using WMI commands, terminated browser processes, collected credentials from Edge, and communicated with C2 servers. Read here for a full report on the Maranhao Stealer explored in this lab. Scenario: A gaming enthusiast in a known o

## Objective

Reproduce the documented solution for cyber defenders maranhao lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:

## Tools

file

## Phases

### analysis: TLDR:

Export the user’s Edge browsing history file and use DB Browser for SQLite to view the downloads table. Within this lab, we are provided a .ad1 image, therefore, I am going to start by mounting said image using FTK Imager: Now that we have mounted the image, we should start our investigation by looking at browsing history artifacts. After going through Levis’ AppData/Local directory, I discovered that they used edge. Edge browsing artifacts are located at: • In a file called “History”. We can us

**Expected:** C:\Users\\AppData\Local\Microsoft\Edge\User Data\Default

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_maranhao_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_maranhao_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
