# operation blackout 2025 phantom check

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92966DE1C6A87117`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/operation_blackout_2025_phantom_check.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/operation_blackout_2025_phantom_check.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Operation Blackout 2025: Phantom Check Platform: HackTheBox Category: Endpoint Forensics Difficulty: Medium Tools Used: EvtxECmd, Timeline Explorer Summary: This challenge involved investigating PowerShell logs to uncover virtualisation detection techniques. I personally didn’t enjoy this Sherlock that much, as it only required you to look at a couple of logs. Scenario: Talion suspects that the threat actor carried out anti-virtualization checks to avoid detection in sandboxed environments. Your task is to analyze the event logs and identify the specific techniques used for virtualization detection. Byte Doctor requires evidence of the registry checks or processes the attacker executed to perform these checks. Which WMI class did the attacker use to retrieve model and manufacturer information for virtualization detection? Before we dive into this question, we first need to parse the even

## Concept

Operation Blackout 2025: Phantom Check Platform: HackTheBox Category: Endpoint Forensics Difficulty: Medium Tools Used: EvtxECmd, Timeline Explorer Summary: This challenge involved investigating PowerShell logs to uncover virtualisation detection techniques. I personally didn’t enjoy this Sherlock that much, as it only required you to look at a couple of logs. Scenario: Talion suspects that the threat actor carried out anti-virtualization checks to avoid detection in sandboxed environments. Your task is to analyze the event logs and identify the specific techniques used for virtualization detection. Byte Doctor requires evidence of the registry checks or processes the attacker executed to perform these checks. Which WMI class did the attacker use to retrieve model and manufacturer information for virtualization detection? Before we dive into this question, we first need to parse the even

## Objective

Reproduce the documented solution for operation blackout 2025 phantom check and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, sherlock

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** .\EvtxECmd.exe -d . --csv . --csvf out.csv

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** o

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** o

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/operation_blackout_2025_phantom_check.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/operation_blackout_2025_phantom_check.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
