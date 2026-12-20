# WALKTHROUGH

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-99EB8934FDB740E5`
> Repository: securinets-enit/cat-the-flag2
> Original path: threat-intel/carbanak/WALKTHROUGH.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/threat-intel/carbanak/WALKTHROUGH.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You are a cybersecurity analyst at a major Insurance and Banking firm. Recently, your blue team intercepted and detected a what could've been a disaster: suspicious actions around ATMs, some phishing and spear-phishing attempts were detected and well isolated. After sharing informations with other Threat Intelligence teams, turns out that these techniques were used by a threat actor group known as Carbanak. This group was decalared as neutralized. Your job is to investiagate this group and map its weapons. Answer the questions by connecting to: nc Author: 7ankalis

## Concept

You are a cybersecurity analyst at a major Insurance and Banking firm. Recently, your blue team intercepted and detected a what could've been a disaster: suspicious actions around ATMs, some phishing and spear-phishing attempts were detected and well isolated. After sharing informations with other Threat Intelligence teams, turns out that these techniques were used by a threat actor group known as Carbanak. This group was decalared as neutralized. Your job is to investiagate this group and map its weapons. Answer the questions by connecting to: nc Author: 7ankalis

## Objective

Reproduce the documented solution for WALKTHROUGH and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

file, netcat

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** questions := []question{
{"What other name is the Carbanak campaign known by?", "ANUNAK"},
{"In what year was the Carbanak campaign first publicly reported by Kaspersky Lab?", "2015"},
{"Which industry was primarily targeted by Carbanak?", "Banking"},
{"What is the MITRE ATT&CK ID assigned to Carbanak?", "G0008"},
{"Carbanak named their malware svchost.exe to match a legitimate service name. What is the ID of this technique?", "T1036.005"},
{"What was the main initial access vector used by Carbanak? (Technique ID)", "T1566.001"},
{"Carbanak used mutiple CVEs in their attacks. Which Microsoft Word CVE was exploited? (format: CVE-YYYY-NNNN)", "CVE-2014-1761"},
{"Upon sucessful exploitation, the shellcode decrypts and executes the backdoor. What is the backdoor's name?", "Carbanak"},
{"For remote interactive C2 communications with the target/victim, Carbanak used legitimate tools like TeamViewer. What is this technique's ID?", "T1219"},
{"In order to render the malware less suspicious, some of Carbanak's tools were signed. What is the MD5 hash of their PAExec-6980-PB-FS-01.ex_", "86A5C466947A6A84554843D852478248"},
{"What Sysinternals tool did Carbanak use to execute commands remotely

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `threat-intel/carbanak/WALKTHROUGH.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/threat-intel/carbanak/WALKTHROUGH.md
- Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/threat-intel/carbanak/description.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
