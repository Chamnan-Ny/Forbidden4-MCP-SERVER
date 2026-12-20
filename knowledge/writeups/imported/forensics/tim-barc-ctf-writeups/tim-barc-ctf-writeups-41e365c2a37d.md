# cyber defenders hunter lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0A3CB7EDD0C39301`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_hunter_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_hunter_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Hunter Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: FTK Imager, Registry Explorer, DCode, EvtxECmd, Timeline Explorer, PECmd, Sublime, DB Browser for SQLite, SysTools Outlook PST Viewer, ShellBags Explorer, JumpListExplorer Summary: This challenge involved investigating an insider threat scenario, requiring the use of a series of tools. I found it relatively easy, because most questions direct you to look at a certain artifact, meaning you only need to figure out how to parse/view/analyse said artifact. That being said, this was a really enjoyable and insightful lab as it covers a bunch of Windows forensic artifacts, including extracting host information from registry, event logs, Prefetch, PST files, ShellBags, Jump Lists, and more. Scenario: The SOC team got an alert regarding some illegal port scanning activity coming from an employee's syst

## Concept

Hunter Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: FTK Imager, Registry Explorer, DCode, EvtxECmd, Timeline Explorer, PECmd, Sublime, DB Browser for SQLite, SysTools Outlook PST Viewer, ShellBags Explorer, JumpListExplorer Summary: This challenge involved investigating an insider threat scenario, requiring the use of a series of tools. I found it relatively easy, because most questions direct you to look at a certain artifact, meaning you only need to figure out how to parse/view/analyse said artifact. That being said, this was a really enjoyable and insightful lab as it covers a bunch of Windows forensic artifacts, including extracting host information from registry, event logs, Prefetch, PST files, ShellBags, Jump Lists, and more. Scenario: The SOC team got an alert regarding some illegal port scanning activity coming from an employee's syst

## Objective

Reproduce the documented solution for cyber defenders hunter lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

nmap, burpsuite, file, dcode

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** %SystemRoot%\System32\config\

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** %SystemRoot%\System32\config

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** SOFTWARE\Microsoft\Windows NT\CurrentVersion\ProfileList

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** SOFTWARE\Microsoft\Windows NT\CurrentVersion

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** SYSTEM\CurrentControlSet\Control\TimeZoneInformation

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_hunter_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_hunter_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
