---
id: challenge-runtime-detection-evasion-37c797
name: Runtime Detection Evasion
description: With the release of PowerShell <3 the Blue Team, Microsoft released AMSI (Anti-Malware Scan Interface), a runtime monitoring solution designed to stop and monitor ongoing threats. Learning Objectives Understand the purpose of runtime detections and how they are instrumented. Learn and apply techniques to bypass AMSI. Understand common mitigations and potential alternatives to techniques. Runtime detection measures can cause many headaches and roadblocks when executing malicious code. Luckily for us as attackers, there are several techniques and methods we can abuse and leverage to bypass commo
category: misc
triggers: [runtime detection evasion, encoding, unknown, runtime, detection, evasion]
tools: [strings, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-66636d15c7d6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Runtime Detection Evasion

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-66636d15c7d6.json` (`TECH-C66A88003416863C`)
**Source validation:** `imported`

## When to use

- Runtime Detection Evasion
- encoding
- Unknown

## Steps

### 1. AMSI Overview

AMSI (Anti-Malware Scan Interface) is a PowerShell security feature that will allow any applications or services to integrate directly into anti-malware products. Defender instruments AMSI to scan payloads and scripts before execution inside the .NET runtime. From Microsoft: "The Windows Antimalware Scan Interface (AMSI) is a versatile interface standard that allows your applications and services to integrate with any anti-malware product that's present on a machine. AMSI provides enhanced malwa Documented artifact: AMSI Error Response PS C:Users\Tryhackme> 'Invoke-Hacks' At line:1 char:1 + "Invoke-Hacks" + ~~~~~~~~~~~~~~ This script contains malicious content and has been blocked by your antivirus software. + CategoryInfo : ParserError: (:) []. ParentContainsErrorRecordException + FullyQualifiedErrorId : ScriptContainedMaliciousContent

### 2. PowerShell Downgrade

The PowerShell downgrade attack is a very low-hanging fruit that allows attackers to modify the current PowerShell version to remove security features. Most PowerShell sessions will start with the most recent PowerShell engine, but attackers can manually change the version with a one-liner. By "downgrading" the PowerShell version to 2.0, you bypass security features since they were not implemented until version 5.0. The attack only requires a one-liner to execute in our session. We can launch a

**Expected:** PowerShell -Version 2

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
