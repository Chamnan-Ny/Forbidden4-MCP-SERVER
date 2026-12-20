# cyber defenders minerhunt lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-19CC98A60FA30C7C`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_minerhunt_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_minerhunt_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

MinerHunt Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: EvtxECmd, Timeline Explorer, VirusTotal Summary: This lab involved investigating a comprised Microsoft SQL Server environment. Initial access was achieved through a brute force attack, ultimately leading to the threat actor deploying XMRig miner on the system. The primary tools used were EvtxECmd for parsing event logs, Timeline Explorer for viewing CSV files, and VirusTotal for hash searching. I really enjoyed this room and recommend those who appreciate Windows forensics to give it a shot. Scenario: CyberSecure Dynamics, a rapidly expanding technology services firm, has identified anomalous activity within its cloud-hosted SQL Server environment, attributed to outdated authentication configurations and weak default accounts. As an incident responder, your responsibility is to conduct a th

## Concept

MinerHunt Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: EvtxECmd, Timeline Explorer, VirusTotal Summary: This lab involved investigating a comprised Microsoft SQL Server environment. Initial access was achieved through a brute force attack, ultimately leading to the threat actor deploying XMRig miner on the system. The primary tools used were EvtxECmd for parsing event logs, Timeline Explorer for viewing CSV files, and VirusTotal for hash searching. I really enjoyed this room and recommend those who appreciate Windows forensics to give it a shot. Scenario: CyberSecure Dynamics, a rapidly expanding technology services firm, has identified anomalous activity within its cloud-hosted SQL Server environment, attributed to outdated authentication configurations and weak default accounts. As an incident responder, your responsibility is to conduct a th

## Objective

Reproduce the documented solution for cyber defenders minerhunt lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Access
- Execution
- Persistence

## Tools

file, responder

## Phases

### exploitation: Initial Access

The attacker attempts to gain access by compromising a privileged SQL Server account. Which MITRE ATT&CK ID corresponds to this credential access technique, and what specific account was targeted? On a Windows system, the Application.evtx file records events related to applications running on the system. Given that the scenario outlines the host machine as an SQL Server, I am going to start by looking at Event ID 18456 in the Application.evtx logs, which details failed authentication attempts to

**Expected:** C:\Users\Administrator\Desktop\Start
Here\Artifacts\C\Windows\System32\winevt\logs\ Application.evtx
...
.\EvtxECmd.exe -f ".\Application.evtx" --csv . --csvf application_out.csv
...
o
...
o
...
o

### analysis: Execution

What is the full command executed to extract the contents of the archive downloaded from the attacker's machine? Fortunately for us, this system had Sysmon enabled. Sysmon, short for System Monitor, is a free tool from Microsoft’s Sysinternals that enhances Windows system monitoring capabilities, enabling you to record process and file creation, network connections, and much more. The Sysmon logs are located at: • Within these Sysmon logs, we can focus on process creation events (Event ID 1) and

**Expected:** C:\Users\Administrator\Desktop\Start
Here\Artifacts\C\Windows\System32\winevt\logs\Microsoft-Windows-
Sysmon_4Operational.evtx
...
.\EvtxECmd.exe -f ".\Microsoft-Windows-Sysmon_4Operational.evtx" --csv . --
csvf sysmon_out.csv
...
o
...
o
...
o

### post_exploitation: Persistence

What is the full path of the batch file created by the attacker, which contains multiple commands essential to their attack, such as user account creation, privilege escalation, and system configuration modifications? If you explore the Sysmon Event ID 1 logs, on March 9, 2025, at 12:00:06 (2025-03-09 12:00:06) the threat actor used cmd.exe to create a batch file called N1F10.bat. This batch file contains commands that create a hidden admin user, enable RDP, and modify registry settings. The bat

**Expected:** o
...
o
...
o
...
o
...
o
...
o
...
o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_minerhunt_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_minerhunt_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
