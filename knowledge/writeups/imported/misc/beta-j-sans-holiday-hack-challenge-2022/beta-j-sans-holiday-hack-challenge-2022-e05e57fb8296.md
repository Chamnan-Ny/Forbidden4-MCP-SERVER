# OBJECTIVE 2 - Recover the Tolkien Ring

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8C5216C470F5B01F`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2022
> Original path: OBJECTIVE 2 - Recover the Tolkien Ring/OBJECTIVE_2B-Windows_Event_Logs.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2022/blob/1eb9a8a538585b40527f5a3646aab6b6a6a3e079/OBJECTIVE%202%20-%20Recover%20the%20Tolkien%20Ring/OBJECTIVE_2B-Windows_Event_Logs.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** SANS Holiday Hack Challenge 2022
**Difficulty:** 

## Description

Investigate the Windows event log mystery in the terminal or offline. Get hints for this challenge by typing hint in the upper panel of the Windows Event Logs terminal.

## Concept

Investigate the Windows event log mystery in the terminal or offline. Get hints for this challenge by typing hint in the upper panel of the Windows Event Logs terminal.

## Objective

Reproduce the documented solution for OBJECTIVE 2 - Recover the Tolkien Ring and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)

## Tools

file

## Phases

### analysis: PROCEDURE :

The terminal provides us with a Windows Powershell log export as a text file called powershell.evtx.log Q1: What month/day/year did the attack take place? For example, 09/05/2021 A1: First things first – let’s extract a list of dates found in the log file. We can use grep with a regex expression for this: Q2: An attacker got a secret from a file. What was the original file’s name? A2: By searching for log entries that happened on the 12/24/2022 and that contained the Add-Content powershell strin

```bash
cat powershell.evtx.log | grep -o -E “[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}” | uniq | sort
```

### analysis: PROCEDURE : (command 2)

The terminal provides us with a Windows Powershell log export as a text file called powershell.evtx.log Q1: What month/day/year did the attack take place? For example, 09/05/2021 A1: First things first – let’s extract a list of dates found in the log file. We can use grep with a regex expression for this: Q2: An attacker got a secret from a file. What was the original file’s name? A2: By searching for log entries that happened on the 12/24/2022 and that contained the Add-Content powershell strin

```bash
cat powershell.evtx.log | grep 12/24/2022 -B 4 | grep Add-Content
```

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2022`
- Path: `OBJECTIVE 2 - Recover the Tolkien Ring/OBJECTIVE_2B-Windows_Event_Logs.md`
- Commit: `1eb9a8a538585b40527f5a3646aab6b6a6a3e079`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2022/blob/1eb9a8a538585b40527f5a3646aab6b6a6a3e079/OBJECTIVE%202%20-%20Recover%20the%20Tolkien%20Ring/OBJECTIVE_2B-Windows_Event_Logs.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
