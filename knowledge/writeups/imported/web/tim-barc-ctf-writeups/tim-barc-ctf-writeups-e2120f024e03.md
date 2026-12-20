# cyber defenders vaultbreak lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A1D2AB4A4E827E1B`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_vaultbreak_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_vaultbreak_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

VaultBreak Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: DB Browser for SQLite, EvtxECmd, Timeline Explorer, MFTECmd Summary: This lab involved investigating a compromised Windows host where the initial access vector was a macro-enabled word document received via a phishing email. The main tools used were EvtxECmd, MFTECmd, Timeline Explorer, and DB Browser for SQLite, although you can use a variety of other tools as well. I really enjoyed this lab, as you get exposed to WMI, something I am still quite unfamiliar with. I found It relatively challenging, but I still highly recommend it for those who enjoy Windows forensics. Scenario: In May 2025, a financial services firm detected suspicious activity after an employee opened an urgent document received via email. The workstation exhibited abnormal behavior, including unexpected processes and unus

## Concept

VaultBreak Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: DB Browser for SQLite, EvtxECmd, Timeline Explorer, MFTECmd Summary: This lab involved investigating a compromised Windows host where the initial access vector was a macro-enabled word document received via a phishing email. The main tools used were EvtxECmd, MFTECmd, Timeline Explorer, and DB Browser for SQLite, although you can use a variety of other tools as well. I really enjoyed this lab, as you get exposed to WMI, something I am still quite unfamiliar with. I found It relatively challenging, but I still highly recommend it for those who enjoy Windows forensics. Scenario: In May 2025, a financial services firm detected suspicious activity after an employee opened an urgent document received via email. The workstation exhibited abnormal behavior, including unexpected processes and unus

## Objective

Reproduce the documented solution for cyber defenders vaultbreak lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Access & Execution
- Defence Evasion
- Persistence

## Tools

file, cyberchef

## Phases

### exploitation: Initial Access & Execution

What is the filename of the malicious document that was downloaded after clicking a link in the phishing email? I started off by exploring the web history of the user ‘nevans’. This user only had Edge installed, therefore you can locate the history file by navigating to: • To open this History file, you can use a tool called DB Browser for SQLite. If you then navigate to the downloads table, you can find that the user downloaded a word doc called ‘Finanical_Support.docm’: If you look at the mime

**Expected:** \Users\\AppData\Local\Microsoft\Edge\User Data\Default\History
...
C:\Users\Administrator\Desktop\Start
Here\Artifacts\C\Windows\System32\winevt\Logs
...
.\EvtxECmd.exe -f ".\Microsoft-Windows-Sysmon%4Operational.evtx" --csv . --
csvf sysmon_out.csv

### analysis: Defence Evasion

To evade detection, the malware employed process spoofing techniques. Which legitimate Windows process was impersonated during the attack? Recall how in the previous question we observed notepad.exe spawning cmd.exe, to my knowledge, the legitimate notepad.exe binary cannot spawn cmd.exe. The fact that notepad.exe was being used to spawn cmd.exe likely suggests that it is spoofing the legitimate notepad process to evade detection. Answer: notepad.exe The malware created a configuration file to s

**Expected:** C:\Users\Administrator\Desktop\Start Here\Artifacts\C\$Extend\$J
...
C:\Users\Administrator\Desktop\Start Here\Artifacts\C\$MFT
...
.\MFTECmd.exe -f ".\`$J" -m ".\`$MFT" --csv . --csvf usn_journal_out.csv

### post_exploitation: Persistence

The attacker established persistence using Windows Task Scheduler. What is the full task path that was created? On a Windows host, you can find scheduled tasks located at: • After exploring the tasks folder, I came across the following task called UpdateAssistant: Within this task you can see that it executes a base64 encoded PowerShell command (the one we have observed previously): If you also filter for event ID 13 (Registry Event Value Set) and technique_name=Scheduled Task in the Sysmon logs

**Expected:** %SystemRoot%\System32\Tasks

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_vaultbreak_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_vaultbreak_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
