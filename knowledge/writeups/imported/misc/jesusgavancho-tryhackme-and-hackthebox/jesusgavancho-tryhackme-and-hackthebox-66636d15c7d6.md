# Runtime Detection Evasion

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C66A88003416863C`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Runtime Detection Evasion.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Runtime%20Detection%20Evasion.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

With the release of PowerShell <3 the Blue Team, Microsoft released AMSI (Anti-Malware Scan Interface), a runtime monitoring solution designed to stop and monitor ongoing threats. Learning Objectives Understand the purpose of runtime detections and how they are instrumented. Learn and apply techniques to bypass AMSI. Understand common mitigations and potential alternatives to techniques. Runtime detection measures can cause many headaches and roadblocks when executing malicious code. Luckily for us as attackers, there are several techniques and methods we can abuse and leverage to bypass common runtime detection solutions. This room will use research from several authors and researchers; all

## Concept

With the release of PowerShell <3 the Blue Team, Microsoft released AMSI (Anti-Malware Scan Interface), a runtime monitoring solution designed to stop and monitor ongoing threats. Learning Objectives Understand the purpose of runtime detections and how they are instrumented. Learn and apply techniques to bypass AMSI. Understand common mitigations and potential alternatives to techniques. Runtime detection measures can cause many headaches and roadblocks when executing malicious code. Luckily for us as attackers, there are several techniques and methods we can abuse and leverage to bypass common runtime detection solutions. This room will use research from several authors and researchers; all

## Objective

Reproduce the documented solution for Runtime Detection Evasion and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- AMSI Overview
- PowerShell Downgrade

## Tools

strings, file

## Phases

### analysis: AMSI Overview

AMSI (Anti-Malware Scan Interface) is a PowerShell security feature that will allow any applications or services to integrate directly into anti-malware products. Defender instruments AMSI to scan payloads and scripts before execution inside the .NET runtime. From Microsoft: "The Windows Antimalware Scan Interface (AMSI) is a versatile interface standard that allows your applications and services to integrate with any anti-malware product that's present on a machine. AMSI provides enhanced malwa

Documented artifact:
AMSI Error Response

           
PS C:Users\Tryhackme> 'Invoke-Hacks'
At line:1 char:1
+ "Invoke-Hacks"
+ ~~~~~~~~~~~~~~
This script contains malicious content and has been blocked by your antivirus software.
		+ CategoryInfo          : ParserError: (:) []. ParentContainsErrorRecordException
		+ FullyQualifiedErrorId : ScriptContainedMaliciousContent

### exploitation: PowerShell Downgrade

The PowerShell downgrade attack is a very low-hanging fruit that allows attackers to modify the current PowerShell version to remove security features. Most PowerShell sessions will start with the most recent PowerShell engine, but attackers can manually change the version with a one-liner. By "downgrading" the PowerShell version to 2.0, you bypass security features since they were not implemented until version 5.0. The attack only requires a one-liner to execute in our session. We can launch a

**Expected:** PowerShell -Version 2

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Runtime Detection Evasion.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Runtime%20Detection%20Evasion.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
