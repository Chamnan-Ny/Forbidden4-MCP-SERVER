# cyber defenders reporeaper lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E59394D9A8287E2`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_reporeaper_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_reporeaper_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

RepoReaper Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Hard Tools Used: FTK Imager, DB Browser for SQLite, DCode, Event Log Explorer, MFTECmd, Timeline Explorer, VirusTotal, Registry Explorer, PECmd Summary: Initial access was achieved on July 11 , 2025, at 15:15 (UTC), after user th DemonSlayer installed a zip archive called “Script2Scene-main.zip” from a GitHub repository. During the compilation process, a PowerShell script called “Clcw.ps1.ps1” was dropped on the host. Following this, another payload was deployed via a password protected zip archive. Within this archive was a malicious core Electron application. The malware achieved persistence via creating three scheduled tasks, and elevated privileges through abusing a UAC bypass technique using ComputerDefaults.exe. The malware performed registry modifications targeting the SystemRestore key to hinder reco

## Concept

RepoReaper Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Hard Tools Used: FTK Imager, DB Browser for SQLite, DCode, Event Log Explorer, MFTECmd, Timeline Explorer, VirusTotal, Registry Explorer, PECmd Summary: Initial access was achieved on July 11 , 2025, at 15:15 (UTC), after user th DemonSlayer installed a zip archive called “Script2Scene-main.zip” from a GitHub repository. During the compilation process, a PowerShell script called “Clcw.ps1.ps1” was dropped on the host. Following this, another payload was deployed via a password protected zip archive. Within this archive was a malicious core Electron application. The malware achieved persistence via creating three scheduled tasks, and elevated privileges through abusing a UAC bypass technique using ComputerDefaults.exe. The malware performed registry modifications targeting the SystemRestore key to hinder reco

## Objective

Reproduce the documented solution for cyber defenders reporeaper lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:
- Persistence
- Defence Evasion
- TDLR:

## Tools

file, dcode

## Phases

### analysis: TLDR:

Look for file creation events in the MFT around the time that Clcw.ps1.ps1 was executed. To find the filename of the password-protected archive, we can parse the MFT. The Master File Table ($MFT) is a database that tracks all object (file and folder) changes on an NTFS filesystem. Each object has its own record in the $MFT, containing metadata about that file. The $MFT is located in the root directory of the disk image. To parse the MFT, we can use a tool by Eric Zimmerman called MFTECmd: • To v

**Expected:** .\MFTECmd.exe -f "`$MFT" --csv . --csvf mft_out.csv

### post_exploitation: Persistence

Recognizing the method of persistence helps in effective eradication and ensures no remnants of the malware survive reboot. What are the names of the three scheduled tasks created by the malware? To find scheduled tasks created by the malware, we can load the SOFTWARE registry hive using Registry Explorer and navigate to the following key: • Here I discovered three interesting scheduled tasks created around the time of intrusion: All of which were created in the same second. Answer: RegisterDevi

**Expected:** HKLM\Software\Microsoft\Windows
NT\CurrentVersion\Schedule\Taskcache\Tasks

### analysis: Defence Evasion

Understanding registry modifications ensures complete cleanup and system restoration. When were the registry values modified to disable system backup functionality? Within the SOFTWARE hive is a SystemRestore key located at: • This key allows you to enable, disable, or configure System Protection. Threat actors often disable System Restore to hinder recovery efforts. If you navigate to this key in Registry Explorer, we can see that two keys were modified, with the last write timestamp correspond

**Expected:** Policies\Microsoft\Windows NT\SystemRestore

### analysis: TDLR:

Analyse PowerShell script block logs (Event ID 4104). If you examine PowerShell script block logs (Event ID 4104 in PowerShell operational logs), we can find the contents of a PowerShell script called “d0561448-8738-44f3-b528- cfd4dcdada56.ps1”. This script contains an AES decryption routine: Going through the logs, we can see that it decrypts three files: Answer: boot_f, kernel_f, thread_f Masquerading malicious binaries as legitimate applications helps attackers evade detection and maintain pe

**Expected:** %SYSTEMROOT%\Prefetch
...
.\PECmd.exe -d "Windows\Prefetch" --csv . --csvf pre_out.csv
...
.\Users\DemonSlayer\AppData\Local\Microsoft\Vault\UserRoamingTiles\N
VIDIAContainer

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_reporeaper_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_reporeaper_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
