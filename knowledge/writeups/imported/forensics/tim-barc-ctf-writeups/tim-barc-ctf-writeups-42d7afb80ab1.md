# cyber defenders spottedinthewild lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F4A9A6715B2B2BA3`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_spottedinthewild_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_spottedinthewild_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

SpottedInTheWild Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Hard Tools Used: Arsenal Image Mounter, FTK Imager, PECmd, MFTECmd, EvtxECmd, Timeline Explorer, Strings, CyberChef, AnyRun Summary: This lab involved investigating a host that was vulnerable to CVE-2023-38831, enabling arbitrary command execution. The primary tools used were Arsenal Image Mounter, FTK Imager, MFTECmd, EvtxECmd, Strings, CyberChef, and VirusTotal. I found this lab to be enjoyable and quite challenging, testing my forensics skills and research capabilities. For those that enjoy endpoint forensics, I highly recommend giving this lab a shot. Scenario: You are part of the incident response team at FinTrust Bank. This morning, the network monitoring system flagged unusual outbound traffic patterns from several workstations. Preliminary analysis by the IT department has identified a potentia

## Concept

SpottedInTheWild Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Hard Tools Used: Arsenal Image Mounter, FTK Imager, PECmd, MFTECmd, EvtxECmd, Timeline Explorer, Strings, CyberChef, AnyRun Summary: This lab involved investigating a host that was vulnerable to CVE-2023-38831, enabling arbitrary command execution. The primary tools used were Arsenal Image Mounter, FTK Imager, MFTECmd, EvtxECmd, Strings, CyberChef, and VirusTotal. I found this lab to be enjoyable and quite challenging, testing my forensics skills and research capabilities. For those that enjoy endpoint forensics, I highly recommend giving this lab a shot. Scenario: You are part of the incident response team at FinTrust Bank. This morning, the network monitoring system flagged unusual outbound traffic patterns from several workstations. Preliminary analysis by the IT department has identified a potentia

## Objective

Reproduce the documented solution for cyber defenders spottedinthewild lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

strings, file, cyberchef

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** .\PECmd.exe -d "D:\C\Windows\prefetch\" --csv . --csvf pre_out.csv

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** o

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** o

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** o

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** .\MFTECmd.exe -f "D:\C\`$MFT" --csv . --csvf mft_out.csv

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_spottedinthewild_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_spottedinthewild_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
