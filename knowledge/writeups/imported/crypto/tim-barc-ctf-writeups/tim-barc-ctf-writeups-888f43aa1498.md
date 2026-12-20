# cyber defenders revil lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CEC26CC385751EB7`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_revil_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_revil_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Unknown
**Difficulty:** 

## Description

REvil Lab Platform: CyberDefenders Category: Threat Hunting Difficulty: Easy Tools Used:

## Concept

REvil Lab Platform: CyberDefenders Category: Threat Hunting Difficulty: Easy Tools Used:

## Objective

Reproduce the documented solution for cyber defenders revil lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ELK

## Tools

file, cyberchef, dig

## Phases

### analysis: ELK

Summary: This lab involves investigating a host compromised by REvil ransomware. You are required to identify the ransomware note dropped, the ransomware process, and recovery disruption techniques among other things. Whilst this lab was quite easy if you have done threat hunting challenges before, it was still extremely enjoyable. Scenario: You are a Threat Hunter working for a cybersecurity consulting firm. One of your clients has been recently affected by a ransomware attack that caused the e

**Expected:** event.provider : "Microsoft-Windows-Sysmon" AND event.code : 11 AND
winlog.event_data.TargetFilename : *readme*
...
event.provider : "Microsoft-Windows-Sysmon" AND event.code : 1 AND
winlog.event_data.Image : *facebook assistant.exe*
...
event.provider : "Microsoft-Windows-Sysmon" AND event.code : 1 AND
winlog.event_data.ParentImage : *facebook assistant.exe*
...
event.provider : "Microsoft-Windows-Sysmon" AND event.code : 1 AND
winlog.event_data.Image : *facebook assistant.exe*

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_revil_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_revil_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
