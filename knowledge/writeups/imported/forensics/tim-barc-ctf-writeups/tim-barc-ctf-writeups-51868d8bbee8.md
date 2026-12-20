# cyber defenders chollima lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1023F7AB769D6AEC`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_chollima_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_chollima_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Chollima Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: FTK Imager, DB Browser for SQLite, Event Log Explorer, Timeline Explorer, MFTECmd, VirusTotal, Notepad++, Registry Explorer, Summary: This lab involved investigating a malware infection that began when a user executed a malicious PowerShell command disguised as a video driver installer. The PowerShell command downloaded vcam-installer.exe to %TEMP% as nvidiaRelease.zip, where the Expand- Archive cmdlet was used to extract the archive to a folder named nvidiaRelease, which contains update.vbs and other malicious scripts. The malware established persistence through a Run key. It used techniques such as privilege escalation, random sleep intervals for evasion (jitter), and custom packet encryption using RC4 for C2 communications. The malware collected credentials and cryptocurrency wallet data

## Concept

Chollima Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: FTK Imager, DB Browser for SQLite, Event Log Explorer, Timeline Explorer, MFTECmd, VirusTotal, Notepad++, Registry Explorer, Summary: This lab involved investigating a malware infection that began when a user executed a malicious PowerShell command disguised as a video driver installer. The PowerShell command downloaded vcam-installer.exe to %TEMP% as nvidiaRelease.zip, where the Expand- Archive cmdlet was used to extract the archive to a folder named nvidiaRelease, which contains update.vbs and other malicious scripts. The malware established persistence through a Run key. It used techniques such as privilege escalation, random sleep intervals for evasion (jitter), and custom packet encryption using RC4 for C2 communications. The malware collected credentials and cryptocurrency wallet data

## Objective

Reproduce the documented solution for cyber defenders chollima lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:

## Tools

python, file

## Phases

### analysis: TLDR:

Look at event ID 400 within the PowerShell event logs. Here you can find PowerShell being used to download a file disguised as a video driver installer. Given the scenario, we may be able to find the URL within PowerShell or process creation logs. However, I am personally going to begin by looking at browsing history. In this lab we are provided a .ad1 disk image. Let’s start by mounting this disk image using FTK Imager: There is only one user on the machine, “z4hra”, and I notice they had Googl

**Expected:** %SYSTEMROOT%\System32\winevt\Logs

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_chollima_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_chollima_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
