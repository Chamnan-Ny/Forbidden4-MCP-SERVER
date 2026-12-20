# cyber defenders malicious pypi lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0C61A220E0B7333`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_malicious_pypi_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_malicious_pypi_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Malicious PyPi Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Notepad++, Event Log Explorer, EvtxECmd, Timeline Explorer, ProcMon, Registry Explorer, PECmd Summary: In this lab, a suspected malicious Python package installation was investigated following alerts triggered during sandbox analysis. By examining PowerShell history, event logs, MFT records, and registry artifacts, we identified a falsified TensorFlow package was installed from an unofficial GitHub repository, which initiated the disabling of Windows Defender and downloaded a malicious payload (“setup.exe”) from an external server. Timeline and network activity analysis revealed subsequent C2 communication over port 8888, the creation of a persistence mechanism via a scheduled task, and the deployment of an additional malicious binary (“system.exe”), later attributed to the Aurora malw

## Concept

Malicious PyPi Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Notepad++, Event Log Explorer, EvtxECmd, Timeline Explorer, ProcMon, Registry Explorer, PECmd Summary: In this lab, a suspected malicious Python package installation was investigated following alerts triggered during sandbox analysis. By examining PowerShell history, event logs, MFT records, and registry artifacts, we identified a falsified TensorFlow package was installed from an unofficial GitHub repository, which initiated the disabling of Windows Defender and downloaded a malicious payload (“setup.exe”) from an external server. Timeline and network activity analysis revealed subsequent C2 communication over port 8888, the creation of a persistence mechanism via a scheduled task, and the deployment of an additional malicious binary (“system.exe”), later attributed to the Aurora malw

## Objective

Reproduce the documented solution for cyber defenders malicious pypi lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 6 minutes after the scheduled task was created, we can see a binary called “system.exe” was

## Tools

python, file, git

## Phases

### analysis: 6 minutes after the scheduled task was created, we can see a binary called “system.exe” was

created in the C:\Windows directory: This is not a legitimate system binary. Answer: system.exe Determine the exact moment the malicious file identified in Question 8 began its operation. When was it first executed? To determine when “system.exe” was first executed, we can parse the Prefetch. Prefetch is a feature in Windows that can improve the performance of the Windows boot process and reduce the time it takes for programs to start. Prefetch files are located at: • To parse the Prefetch file,

Documented artifact:
Get-FileHash -Path .\system.exe

**Expected:** %SYSTEMROOT%\Prefetch
...
.\PECmd.exe -f "SYSTEM.EXE-52946548.pf"

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_malicious_pypi_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_malicious_pypi_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
