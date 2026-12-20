# cyber defenders detectlog4j lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A981EA79CFE18CC9`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_detectlog4j_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_detectlog4j_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

DetectLog4j Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Arsenal Image Mounter, Registry Explorer, Event Log Explorer, CyberChef, FakeNet, Java Decompiler, VirusTotal, dnSpy Summary: As the name suggests, this lab focused on investigating the exploitation of the Log4Shell vulnerability on a VMware vCenter Server. Using a provided E01 disk image, you are required to analyse registry hives, event logs, log files, and .NET malware. The analysis revealed that the threat actor exploited a vulnerable Log4j library. After exploiting this vulnerability, the threat actor spawned a reverse shell back to their infrastructure through an obfuscated PowerShell payload. Persistence was achieved through a malicious RunOnce key that executes a binary called baaaackdooor.exe located in the Administrators Desktop directory. Further analysis uncovered Khonsari ran

## Concept

DetectLog4j Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Arsenal Image Mounter, Registry Explorer, Event Log Explorer, CyberChef, FakeNet, Java Decompiler, VirusTotal, dnSpy Summary: As the name suggests, this lab focused on investigating the exploitation of the Log4Shell vulnerability on a VMware vCenter Server. Using a provided E01 disk image, you are required to analyse registry hives, event logs, log files, and .NET malware. The analysis revealed that the threat actor exploited a vulnerable Log4j library. After exploiting this vulnerability, the threat actor spawned a reverse shell back to their infrastructure through an obfuscated PowerShell payload. Persistence was achieved through a malicious RunOnce key that executes a binary called baaaackdooor.exe located in the Administrators Desktop directory. Further analysis uncovered Khonsari ran

## Objective

Reproduce the documented solution for cyber defenders detectlog4j lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:

## Tools

file, john, cyberchef, whois

## Phases

### analysis: TLDR:

Investigate PowerShell script-block logs (Event ID 4104), focusing on events around the time of the malicious payload delivery. After doing research on log4Shell exploitation, we can see that PowerShell is often used to get a reverse shell. Let’s start by investigating Event ID 4104 within the PowerShell operational logs. These are PowerShell script block logs that capture the exact code being executed by PowerShell scripts and commands. These logs are located at: • To view these logs, I’m perso

**Expected:** %SYSTEMROOT%\System32\winevt\Logs
...
:\ProgramData\VMware\vCenterServer\runtime\VMw
areSTSService\webapps\ROOT\WEB-INF\lib

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_detectlog4j_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_detectlog4j_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
