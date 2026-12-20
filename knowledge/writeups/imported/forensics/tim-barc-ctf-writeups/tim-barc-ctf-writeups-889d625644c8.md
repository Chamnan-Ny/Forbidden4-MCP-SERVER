# cyber defenders lockbit lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-788614628B68D6BF`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_lockbit_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_lockbit_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Lockbit Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: EvtxECmd, Timeline Explorer, Notepad ++, VirusTotal Summary: This lab involved investigating four machines that were compromised, ultimately leading to the deployment of ransomware. The primary tools used were EvtxECmd and Timeline Explorer, however, you can also just use event viewer or a similar tool to analyse the event logs. If you are familiar with event logs, especially Sysmon and Defender logs, you will find this lab easy but enjoyable. Scenario: A medium-sized corporation has experienced a ransomware attack, first identified when a user reported a ransom note on their screen alongside a Windows Defender alert indicating malicious activity. Your task is to analyze logs provided from the compromised machines and identify the ransomware's entry point.

## Concept

Lockbit Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: EvtxECmd, Timeline Explorer, Notepad ++, VirusTotal Summary: This lab involved investigating four machines that were compromised, ultimately leading to the deployment of ransomware. The primary tools used were EvtxECmd and Timeline Explorer, however, you can also just use event viewer or a similar tool to analyse the event logs. If you are familiar with event logs, especially Sysmon and Defender logs, you will find this lab easy but enjoyable. Scenario: A medium-sized corporation has experienced a ransomware attack, first identified when a user reported a ransom note on their screen alongside a Windows Defender alert indicating malicious activity. Your task is to analyze logs provided from the compromised machines and identify the ransomware's entry point.

## Objective

Reproduce the documented solution for cyber defenders lockbit lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Machine: DC01
- Machine: SQL Server
- Machine: FileServer
- Machine: DevPC

## Tools

file, cyberchef

## Phases

### analysis: Machine: DC01

Windows Defender flagged a suspicious executable. Can you identify the name of this executable? When Windows Defender detects malware, it logs Event ID 1116 (malware detected), which includes details such as severity, detection name, and the suspicious executable that raised the alert. We can look for this event ID within the operational Windows Defender logs located at: • To parse this file, we can use a tool called EvtxECmd: • We can now open the CSV file in Timeline Explorer, and filter for e

**Expected:** C:\Users\Administrator\Desktop\Start
here\Artifacts\DC01\Windows\System32\winevt\logs\ Microsoft-Windows-Windows
Defender%4Operational.evtx
...
EvtxECmd.exe -f "Microsoft-Windows-Windows Defender%4Operational.evtx" --
csv . --csvf defender_out.csv
...
EvtxECmd.exe -f "Microsoft-Windows-Sysmon%4Operational.evtx" --csv . --csvf
sysmon_out.csv

### analysis: Machine: SQL Server

What’s the name of the process that had suspicious behavior as detected by Windows Defender? As done in the first question for the DC01 machine, start by parsing the Defender operational logs using EvtxECmd and view the output using Timeline Explorer. This enables us to filter for event ID 1116 (malware detected): • At 2023-12-14 14:45:23, a log was generated with event ID 1116: As you can see, the process that prompted this alert is cmd.exe. Answer: cmd.exe What’s the parent process name of the

**Expected:** EvtxECmd.exe -f "Microsoft-Windows-Windows Defender%4Operational.evtx" --
csv . --csvf sql_defender_out.csv
...
EvtxECmd.exe -f "Microsoft-Windows-Sysmon%4Operational.evtx" --csv . --csvf
sql_sysmon_out.csv
...
C:\Users\Administrator\Desktop\Start
here\Artifacts\SQLServer\MSSQL15.MSSQLSERVER\MSSQL\Log\ERRORLOG

### analysis: Machine: FileServer

What's the name of the malicious service executable blocked by Windows Defender? As we have done previously, start by parsing the operational Defender logs by using EvtxECmd: • We can then hunt for event ID 1116 (malware detected) using Timeline Explorer to find the service executable that was blocked by Windows Defender: As you can see, there are three detections for CobaltStrike. The associated executables are as follows: Answer: ceabe99.exe

**Expected:** EvtxECmd.exe -f "Microsoft-Windows-Windows Defender%4Operational.evtx" --
csv . --csvf file_server_defender_out.csv

### analysis: Machine: DevPC

What’s the name of the ransomware executable dropped on the machine? Let’s start by looking at the Sysmon logs of DevPC: • We can now focus on event ID 11 (file create) to look for any unusual file creation events. At 2023-12-14 15:22:57 a file called HHuYRxB06.README.txt is created. This is followed by a series of other file creation events with the same filename: The image associated with these process creation events is wmware.exe: To confirm that this is the ransomware executable, if you fin

**Expected:** EvtxECmd.exe -f "Microsoft-Windows-Sysmon%4Operational.evtx" --csv . --csvf
devpc_sysmon_out.csv

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_lockbit_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_lockbit_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
