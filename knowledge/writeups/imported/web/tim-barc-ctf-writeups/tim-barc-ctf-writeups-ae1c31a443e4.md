# cyber defenders thetruth lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5421CCFE19CA5982`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_thetruth_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_thetruth_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

TheTruth Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Autopsy, DB Browser for SQLite, DCode, JADX Summary: This lab involved conducting a forensic analysis of an Android device to verify a suspect’s involvement in an illicit credit card transaction. Using tools such as Autopsy, DB Browser for SQLite and JADX, key artifacts including messages, images, browser data, application databases, and malware were examined. The analysis identified the suspect’s claimed airport pickup contact, verified travel documentation, established the timeline of legitimate credit card activity, and uncovered suspicious communications across Discord and Gmail. Further investigation revealed the download of a malicious APK, later attributed to the RatMilad malware family. Reverse engineering the malicious APK identified its C2 server. Overall, this lab was enjoyable, I

## Concept

TheTruth Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Autopsy, DB Browser for SQLite, DCode, JADX Summary: This lab involved conducting a forensic analysis of an Android device to verify a suspect’s involvement in an illicit credit card transaction. Using tools such as Autopsy, DB Browser for SQLite and JADX, key artifacts including messages, images, browser data, application databases, and malware were examined. The analysis identified the suspect’s claimed airport pickup contact, verified travel documentation, established the timeline of legitimate credit card activity, and uncovered suspicious communications across Discord and Gmail. Further investigation revealed the download of a malicious APK, later attributed to the RatMilad malware family. Reverse engineering the malicious APK identified its C2 server. Overall, this lab was enjoyable, I

## Objective

Reproduce the documented solution for cyber defenders thetruth lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, john, dcode, autopsy, jadx

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** C:\Users\Administrator\Desktop\Start
Here\Artifacts\data\media\0\DCIM

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** C:\Users\Administrator\Desktop\Start
Here\Artifacts\data\data\com.android.chrome\app_chrome\Default

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** C:\Users\Administrator\Desktop\Start
Here\Artifacts\data\data\com.discord\files\kv-
storage\@account.1185329177549873192

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** C:\Users\Administrator\Desktop\Start
Here\Artifacts\data\data\com.google.android.gm\databases

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** C:\Users\Administrator\Desktop\Start
Here\Artifacts\data\data\com.android.providers.media.module\database
s

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** gci -Recurse -Force | sls 'Numrent'

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_thetruth_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_thetruth_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
