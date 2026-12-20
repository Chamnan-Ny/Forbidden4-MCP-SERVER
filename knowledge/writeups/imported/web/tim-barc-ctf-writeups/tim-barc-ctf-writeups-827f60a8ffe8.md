# cyber defenders revengehotels apt lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4EB41F85B5E191B3`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_revengehotels_apt_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_revengehotels_apt_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

RevengeHotels APT Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Easy Tools Used: DB Browser for SQLite, Event Log Explorer, Timeline Explorer, EvtxECmd, dnSpy, CyberChef Summary: This investigation focused on analysing a compromised Windows host following a phishing attack that leveraged a malicious JavaScript downloader disguised as a document, ultimately leading to multi-stage malware execution, persistence, defence evasion, and data exfiltration. Through analysis of browser artifacts, Sysmon logs, and more, it was determined that the malware disabled Windows defender, downloaded and executed additional payloads, established C2 communication, modified security related registry keys, deployed persistence, and finally collected and compressed data for exfiltration. Scenario: On September 28, 2025, the SOC team detected suspicious network activity from an administr

## Concept

RevengeHotels APT Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Easy Tools Used: DB Browser for SQLite, Event Log Explorer, Timeline Explorer, EvtxECmd, dnSpy, CyberChef Summary: This investigation focused on analysing a compromised Windows host following a phishing attack that leveraged a malicious JavaScript downloader disguised as a document, ultimately leading to multi-stage malware execution, persistence, defence evasion, and data exfiltration. Through analysis of browser artifacts, Sysmon logs, and more, it was determined that the malware disabled Windows defender, downloaded and executed additional payloads, established C2 communication, modified security related registry keys, deployed persistence, and finally collected and compressed data for exfiltration. Scenario: On September 28, 2025, the SOC team detected suspicious network activity from an administr

## Objective

Reproduce the documented solution for cyber defenders revengehotels apt lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:

## Tools

file, cyberchef

## Phases

### analysis: TLDR:

Filter for Sysmon file creation events (Event ID 11) originating from a binary associated with executing JavaScript files on Windows hosts. To execute JavaScript files, wscript.exe is often used. Using the following command: • We can parse the Sysmon logs using EvtxECmd and view the output in Timeline Explorer. If we filter for event ID 11, which records all file creation events, and WScript.exe, we can see that WScript was responsible for creating a PowerShell script file in C:\Users\Public\Scr

**Expected:** .\EvtxECmd.exe -f "Microsoft-Windows-Sysmon%4Operational.evtx" --csv
. --csvf sysmon_out.csv

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_revengehotels_apt_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_revengehotels_apt_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
