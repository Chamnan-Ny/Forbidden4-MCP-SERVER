# crownjewel1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C22D7D7CBC1660AC`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/crownjewel1.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/crownjewel1.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

CrownJewel-1 Platform: HackTheBox Category: Sherlock Difficulty: Very Easy Tools Used: Hayabusa, Timeline Explorer, EvtxECmd, MFTECmd, Event Viewer Summary: This sherlock involved analysing Windows event logs and the MFT file to determine if a threat actor dumped the NTDS.dit database on the domain controller (DC). Once again, I found that this sherlock being labelled as very easy is not accurate whatsoever. I am in no way an expert, however, I found this relatively difficult, even though I have a lot of experience analysing event logs and the MFT. Regardless, this was an enjoyable challenge, it was interesting to learn about how threat actors abuse Volume Shadow Copies to dump the NTDS.dit database. Scenario: Forela's domain controller is under attack. The Domain Administrator account is believed to be compromised, and it is suspected that the threat actor dumped the NTDS.dit database o

## Concept

CrownJewel-1 Platform: HackTheBox Category: Sherlock Difficulty: Very Easy Tools Used: Hayabusa, Timeline Explorer, EvtxECmd, MFTECmd, Event Viewer Summary: This sherlock involved analysing Windows event logs and the MFT file to determine if a threat actor dumped the NTDS.dit database on the domain controller (DC). Once again, I found that this sherlock being labelled as very easy is not accurate whatsoever. I am in no way an expert, however, I found this relatively difficult, even though I have a lot of experience analysing event logs and the MFT. Regardless, this was an enjoyable challenge, it was interesting to learn about how threat actors abuse Volume Shadow Copies to dump the NTDS.dit database. Scenario: Forela's domain controller is under attack. The Domain Administrator account is believed to be compromised, and it is suspected that the threat actor dumped the NTDS.dit database o

## Objective

Reproduce the documented solution for crownjewel1 and recover the flag.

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

**Expected:** ./hayabusa-3.3.0-win-x64.exe csv-timeline -d . -o crownjewel_out.csv

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** o

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** o

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** .\EvtxECmd.exe -d . --csv . --csvf event_logs_out.csv

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** o

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/crownjewel1.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/crownjewel1.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
