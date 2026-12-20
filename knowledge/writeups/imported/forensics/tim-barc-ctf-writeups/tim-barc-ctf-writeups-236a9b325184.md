# cyber defenders andromeda bot lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16091BA835AD8D41`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_andromeda_bot_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_andromeda_bot_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Andromeda Bot Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: MemProcFS, EvtxECmd, Timeline Explorer, VirusTotal Summary: This lab involves investigating a memory image from a compromised Windows host. Using tools like MemProcFS, EvtxECmd, and Timeline Explorer, it was determined that Andromeda malware was executed from a removeable USB storage device on the host. Further analysis revealed defence evasion techniques by disabling Windows Defender protections and dropped payloads including an executable and multiple DLLs. Scenario: As a member of the DFIR team at SecuTech, you're tasked with investigating a security breach affecting multiple endpoints across the organization. Alerts from different systems suggest the breach may have spread via removable devices. You’ve been provided with a memory image from one of the compromised machines. Your obje

## Concept

Andromeda Bot Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: MemProcFS, EvtxECmd, Timeline Explorer, VirusTotal Summary: This lab involves investigating a memory image from a compromised Windows host. Using tools like MemProcFS, EvtxECmd, and Timeline Explorer, it was determined that Andromeda malware was executed from a removeable USB storage device on the host. Further analysis revealed defence evasion techniques by disabling Windows Defender protections and dropped payloads including an executable and multiple DLLs. Scenario: As a member of the DFIR team at SecuTech, you're tasked with investigating a security breach affecting multiple endpoints across the organization. Alerts from different systems suggest the breach may have spread via removable devices. You’ve been provided with a memory image from one of the compromised machines. Your obje

## Objective

Reproduce the documented solution for cyber defenders andromeda bot lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** memprocfs.exe -f "C:\Users\Administrator\Desktop\Start
Here\Artifacts\memory.dmp" -forensic 3

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** M:\registry\HKLM\SYSTEM\ControlSet001\Enum\USBSTOR\Disk&Ven_VendorCo
&Prod_ProductCode&Rev_2.00\7095411056659025437&0\Properties\{83da632
6-97a6-4088-9453-a1923f573b29}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** .\EvtxECmd.exe -d "M:\misc\eventlog\" --csv . --csvf logs_out.csv

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** M:\registry\HKLM\SYSTEM\MountedDevices

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** C:\Users\Tomy\AppData\Local\Temp\Gozekeneka.dll

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_andromeda_bot_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_andromeda_bot_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
