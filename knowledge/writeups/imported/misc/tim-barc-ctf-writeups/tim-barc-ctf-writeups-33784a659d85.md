# crownjewewl2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-974D36713DC5D2E0`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/crownjewewl2.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/crownjewewl2.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

CrownJewel-2 Platform: HackTheBox Category: Sherlock Difficulty: Very Easy Tools Used: EvtxECmd, Timeline Explorer Summary: This sherlock involved investigating three Windows event logs from a compromised domain controller (DC). The tools primarily used were EvtxECmd and Timeline Explorer. I personally found this challenging, as I don’t have experience with Kerberos authentication, so wrapping my head around correlating Kerberos events took a lot of time. Nonetheless, I still recommend giving this challenge a go. Scenario: Forela's Domain environment is pure chaos. Just got another alert from the Domain controller of NTDS.dit database being exfiltrated. Just one day prior you responded to an alert on the same domain controller where an attacker dumped NTDS.dit via vssadmin utility. However, you managed to delete the dumped files kick the attacker out of the DC, and restore a clean snapsh

## Concept

CrownJewel-2 Platform: HackTheBox Category: Sherlock Difficulty: Very Easy Tools Used: EvtxECmd, Timeline Explorer Summary: This sherlock involved investigating three Windows event logs from a compromised domain controller (DC). The tools primarily used were EvtxECmd and Timeline Explorer. I personally found this challenging, as I don’t have experience with Kerberos authentication, so wrapping my head around correlating Kerberos events took a lot of time. Nonetheless, I still recommend giving this challenge a go. Scenario: Forela's Domain environment is pure chaos. Just got another alert from the Domain controller of NTDS.dit database being exfiltrated. Just one day prior you responded to an alert on the same domain controller where an attacker dumped NTDS.dit via vssadmin utility. However, you managed to delete the dumped files kick the attacker out of the DC, and restore a clean snapsh

## Objective

Reproduce the documented solution for crownjewewl2 and recover the flag.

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

**Expected:** .\EvtxECmd.exe -d . --csv . --csvf event_logs_out.csv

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
- Path: `writeups/crownjewewl2.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/crownjewewl2.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
