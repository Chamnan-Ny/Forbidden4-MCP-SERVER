# cyber defenders phishy lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CFDAE5134BE57BE`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_phishy_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_phishy_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Phishy Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: FTK Imager, Autopsy, Registry Explorer, WhatsApp Viewer, CyberChef, Olevba, oledump.py, BrowsingHistoryView, PasswordFox, VirusTotal Summary: This lab involves investigating a Windows host infected by a macro enabled Word document delivered via a WhatsApp message link. You are provided with a logical image (AD1 file) to analyse, you can use any tools you desire. I found this lab really enjoyable, I learnt a lot regarding WhatsApp forensics along with how you can recover passwords from Firefox via PasswordFox among other things. Scenario: A company’s employee joined a fake iPhone giveaway. Our team took a disk image of the employee's system for further analysis. As a soc analyst, you are tasked to identify how the system was compromised. What is the hostname of the victim machine?

## Concept

Phishy Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: FTK Imager, Autopsy, Registry Explorer, WhatsApp Viewer, CyberChef, Olevba, oledump.py, BrowsingHistoryView, PasswordFox, VirusTotal Summary: This lab involves investigating a Windows host infected by a macro enabled Word document delivered via a WhatsApp message link. You are provided with a logical image (AD1 file) to analyse, you can use any tools you desire. I found this lab really enjoyable, I learnt a lot regarding WhatsApp forensics along with how you can recover passwords from Firefox via PasswordFox among other things. Scenario: A company’s employee joined a fake iPhone giveaway. Our team took a disk image of the employee's system for further analysis. As a soc analyst, you are tasked to identify how the system was compromised. What is the hostname of the victim machine?

## Objective

Reproduce the documented solution for cyber defenders phishy lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:

## Tools

file, cyberchef, autopsy

## Phases

### analysis: TLDR:

Navigate to AppData\Local and look for a folder named after a popular messaging app. There are multiple ways of approaching this question. The Windows Registry maintains a lot of information regarding installed programs. The Installed Programs artifact retains information such as the name of the installed application, version, size, publisher, location, and much more. Evidence of installed applications are found within the following registry keys: • • • As you can see, all keys are located withi

**Expected:** HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall
...
HKLM\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall
...
HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_phishy_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_phishy_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
