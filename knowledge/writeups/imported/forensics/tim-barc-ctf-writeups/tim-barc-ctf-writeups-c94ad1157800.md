# cyber defenders lummastealer lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A8EBEADEE803C6B3`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_lummastealer_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_lummastealer_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

LummaStealer Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: EvtxECmd, Timeline Explorer, DB Browser for SQLite Summary: This lab involved investigating a host infected with Lumma Stealer, which is a notorious infostealer. The primary tools used were EvtxECmd for parsing event logs, Timeline Explorer for viewing the CSV output, and DB Browser for SQLite to view browsing history artifacts. I really enjoyed this lab; I highly recommend it for those that enjoy Windows forensics and basic cyber threat intelligence (CTI). Scenario: Lumma Stealer is a powerful malware written in C that secretly steals a wide range of data from infected systems. This MaaS (Malware-as-a-Service) tool has quickly become known for its ability to target and steal important information like cryptocurrency wallets, browser data, email credentials, financial details, personal f

## Concept

LummaStealer Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: EvtxECmd, Timeline Explorer, DB Browser for SQLite Summary: This lab involved investigating a host infected with Lumma Stealer, which is a notorious infostealer. The primary tools used were EvtxECmd for parsing event logs, Timeline Explorer for viewing the CSV output, and DB Browser for SQLite to view browsing history artifacts. I really enjoyed this lab; I highly recommend it for those that enjoy Windows forensics and basic cyber threat intelligence (CTI). Scenario: Lumma Stealer is a powerful malware written in C that secretly steals a wide range of data from infected systems. This MaaS (Malware-as-a-Service) tool has quickly become known for its ability to target and steal important information like cryptocurrency wallets, browser data, email credentials, financial details, personal f

## Objective

Reproduce the documented solution for cyber defenders lummastealer lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 400. This indicates that a new process has started. The critical fields within these logs

## Tools

python, file, cyberchef

## Phases

### analysis: 400. This indicates that a new process has started. The critical fields within these logs

are: HostApplication: Shows what process initiated the PowerShell command. You can see the exact command line arguments used. HostID & RunspaceID: Unique identifiers to the script execution. This can help you connect related events. Timestamp: The time the script started. • Event ID 600 : Once a script is running, it may need to interact with parts of the OS. To do so, it loads Providers. Event ID 600 is generated every time a script loads a provider. Providers are like PowerShell’s version of D

Documented artifact:
Get-FileHash -Algorithm SHA256 .\chkbkx.exe

**Expected:** o
...
o
...
o
...
C:\Users\Administrator\Desktop\Start
Here\Artifacts\Users\Infern0o\AppData\Local\Microsoft\Edge\User
Data\Default\History
...
C:\Users\Administrator\Desktop\Start
Here\Artifacts\Users\Infern0o\AppData\Local\Temp\tera15

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_lummastealer_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_lummastealer_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
