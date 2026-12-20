# cyber defenders job trap lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51F3221AD821887A`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_job_trap_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_job_trap_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Job Trap Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: FTK Imager, DB Browser for SQLite, DCode, Olevba, EvtxECmd, Timeline Explorer, Notepad++ Summary: This lab involves investigating a compromised Windows host in which an employee opened a malicious macro-enabled Word document disguised as a job application. Through analysis of a provided disk image, the investigation reconstructs the full attack lifecycle, including the initial download and execution of the document, the creation of secondary payloads, and subsequent C2 communication. Multiple persistence mechanisms implemented through scheduled tasks were identified alongside the deployment of a keylogging component that leveraged a renamed legitimate binary. Captured keystrokes were stored within the Windows registry before staging it for exfiltration. Scenario: The SOC team received a high

## Concept

Job Trap Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: FTK Imager, DB Browser for SQLite, DCode, Olevba, EvtxECmd, Timeline Explorer, Notepad++ Summary: This lab involves investigating a compromised Windows host in which an employee opened a malicious macro-enabled Word document disguised as a job application. Through analysis of a provided disk image, the investigation reconstructs the full attack lifecycle, including the initial download and execution of the document, the creation of secondary payloads, and subsequent C2 communication. Multiple persistence mechanisms implemented through scheduled tasks were identified alongside the deployment of a keylogging component that leveraged a renamed legitimate binary. Captured keystrokes were stored within the Windows registry before staging it for exfiltration. Scenario: The SOC team received a high

## Objective

Reproduce the documented solution for cyber defenders job trap lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Access
- Execution
- UTC)

## Tools

file, dcode

## Phases

### exploitation: Initial Access

During the initial compromise phase, a malicious document was downloaded to the victim's system. What is the timestamp when this download activity began? Within this lab, we are provided with an E01 disk image. I am going to start by mounting said image using FTK Imager: There are multiple approaches to find when the download activity began, the best being browsing history. After exploring the Administrators AppData directory, I located their Google Chrome history file: • We can use DB Browser f

**Expected:** D:\Users\Administrator\AppData\Local\Google\Chrome\User Data\Default

### analysis: Execution

After the malicious document was executed, embedded code created additional files on the system. What is the full directory path where these secondary payloads were stored? We can find the malicious document located in the Administrators Documents folder: To start analysing this Macro enabled word document, we can use a tool called Olevba, which enables us to parse OLE and OpenXML files to detect and extract VBA Macros: • At the bottom of the output, we are provided with a summary of suspicious

Documented artifact:
C:\Users\Administrator\AppData\Local\Microsoft\Windows\Update

**Expected:** olevba "Apply Form.docm"

### analysis: UTC)

Fortunately, this host had Sysmon enabled, which gives great visibility into what occurred on the system. Let’s start by parsing the Sysmon logs using EvtxECmd: • We can then view the output in Timeline Explorer. If you filter for file creation events (Event ID 11), we can see that WINWORD.EXE was responsible for 39 file creation events: Following the creation of the malicious word document, we can see the creation of multiple suspicious files to the directory identified previously: All of which

**Expected:** .\EvtxECmd.exe -f "Microsoft-Windows-Sysmon%4Operational.evtx" --csv
. --csvf sysmon_out.csv

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_job_trap_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_job_trap_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
