# The Enduring Echo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-54FA71BA4BE0CAA6`
> Repository: CleanCoderK/Holmes_CTF_2025_HTB
> Original path: 02_The_Enduring_Echo.md
> Source: https://github.com/CleanCoderK/Holmes_CTF_2025_HTB/blob/f8d8b623a8196e71e60ec1bce02cc42c59877a94/02_The_Enduring_Echo.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Holmes CTF 2025 HTB
**Difficulty:** 

## Description

Q01) What was the first (non cd) command executed by the attacker on the host? (string) Q02) Which parent process (full path) spawned the attacker’s commands? (C:\FOLDER\PATH\FILE.ext) Q03) Which remote-execution tool was most likely used for the attack? (filename.ext) We used Eric Zimmerman's EvtxECmd.exe tool to parse the event logs and check for Windows Security Event ID 4688. Why 4688? Because this event allows us to observe the Process Command Line information. We viewed the parsed CSV file using Timeline Explorer, then filtered for Event ID 4688 and searched for "cmd" in the search box. We observed a remote execution process where WmiPrvSE.exe spawned cmd.exe to execute remote commands

## Concept

Q01) What was the first (non cd) command executed by the attacker on the host? (string) Q02) Which parent process (full path) spawned the attacker’s commands? (C:\FOLDER\PATH\FILE.ext) Q03) Which remote-execution tool was most likely used for the attack? (filename.ext) We used Eric Zimmerman's EvtxECmd.exe tool to parse the event logs and check for Windows Security Event ID 4688. Why 4688? Because this event allows us to observe the Process Command Line information. We viewed the parsed CSV file using Timeline Explorer, then filtered for Event ID 4688 and searched for "cmd" in the search box. We observed a remote execution process where WmiPrvSE.exe spawned cmd.exe to execute remote commands

## Objective

Reproduce the documented solution for The Enduring Echo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Q01, Q02, Q03
- Q04
- Q04 (command 2)

## Tools

file

## Phases

### analysis: Q01, Q02, Q03

Q01) What was the first (non cd) command executed by the attacker on the host? (string) Q02) Which parent process (full path) spawned the attacker’s commands? (C:\FOLDER\PATH\FILE.ext) Q03) Which remote-execution tool was most likely used for the attack? (filename.ext) We used Eric Zimmerman's EvtxECmd.exe tool to parse the event logs and check for Windows Security Event ID 4688. Why 4688? Because this event allows us to observe the Process Command Line information. We viewed the parsed CSV file

```bash
EvtxECmd.exe -d "The_Enduring_Echo\The_Enduring_Echo\C\Windows\System32\winevt\logs" --csv . --csvf evtx.csv
```

### analysis: Q04

Q04) What was the attacker’s IP address? (IPv4 address) We reviewed additional commands executed by the attacker and observed that, on 2025-08-24 23:00:15.2002604, the attacker added his IP address as a domain entry to the hosts file: C:\Windows\System32\cmd.exe cmd.exe /Q /c cmd /C "echo {target_ip} NapoleonsBlackPearl.htb &gt;&gt; C:\Windows\System32\drivers\etc\hosts" 1&gt; \\127.0.0.1\ADMIN$\1756075857.955773 2&gt;&amp;1

Documented artifact:

---

## Q05, Q06

Q05) What is the first element in the attacker's sequence of persistence mechanisms? (string)

Q06) Identify the script executed by the persistence mechanism. (C:\FOLDER\PATH\FILE.ext)

We reviewed additional commands executed by the attacker and observed that, on 2025-08-24 23:03:50.2566689, the attacker established persistence by creating a scheduled task to execute the JM.ps1 file located at C:\Users\Werni\AppData\Local\.

### analysis: Q04 (command 2)

Q04) What was the attacker’s IP address? (IPv4 address) We reviewed additional commands executed by the attacker and observed that, on 2025-08-24 23:00:15.2002604, the attacker added his IP address as a domain entry to the hosts file: C:\Windows\System32\cmd.exe cmd.exe /Q /c cmd /C "echo {target_ip} NapoleonsBlackPearl.htb &gt;&gt; C:\Windows\System32\drivers\etc\hosts" 1&gt; \\127.0.0.1\ADMIN$\1756075857.955773 2&gt;&amp;1

Documented artifact:

---

## Q07

Q07) What local account did the attacker create? (string)

We filtered for Windows Security Event ID 4720: A user account was created and observed that the user svc_netupd was created at 23:05:09.7646587 on 2025-08-24.

---

## Q08

Q08) What domain name did the attacker use for credential exfiltration? (domain)

We examined the persistence PowerShell script JM.ps1, located at The_Enduring_Echo\The_Enduring_Echo\C\Users\Werni\AppData\Local\JM.ps1. The attacker used this script to select a username from a predefined array, generate a password based on the execution timestamp, create the account, and send the credentials to the attacker-controlled domain NapoleonsBlackPearl.htb.

## Source

- Repository: `CleanCoderK/Holmes_CTF_2025_HTB`
- Path: `02_The_Enduring_Echo.md`
- Commit: `f8d8b623a8196e71e60ec1bce02cc42c59877a94`
- URL: https://github.com/CleanCoderK/Holmes_CTF_2025_HTB/blob/f8d8b623a8196e71e60ec1bce02cc42c59877a94/02_The_Enduring_Echo.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
