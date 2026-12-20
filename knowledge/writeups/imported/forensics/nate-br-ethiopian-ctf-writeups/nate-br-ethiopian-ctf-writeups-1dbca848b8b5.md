# The Foothold — Scheduled Task Persistence

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EBD4C57688C02F39`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/forensics/The Foothold — Scheduled Task Persistence.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Foothold%20—%20Scheduled%20Task%20Persistence.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** EACAS
**Difficulty:** 

## Description

After the malicious file from Challenge 2 was executed, it didn't just run once — the attacker wanted to make sure they could get back in even after a reboot. The malware created a Windows Scheduled Task that runs every time the system starts up, calling back to the attacker's server. This is how the attacker maintained persistent access to the network for days before deploying the ransomware. We've exported the Windows Security Event Logs from the compromised workstation. Find the name of the malicious scheduled task the attacker created. Files: security_events.evtx (69 KB)

## Concept

After the malicious file from Challenge 2 was executed, it didn't just run once — the attacker wanted to make sure they could get back in even after a reboot. The malware created a Windows Scheduled Task that runs every time the system starts up, calling back to the attacker's server. This is how the attacker maintained persistent access to the network for days before deploying the ransomware. We've exported the Windows Security Event Logs from the compromised workstation. Find the name of the malicious scheduled task the attacker created. Files: security_events.evtx (69 KB)

## Objective

Reproduce the documented solution for The Foothold — Scheduled Task Persistence and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Identify the Malicious Task
- Flag

## Tools

file

## Phases

### analysis: 2. Identify the Malicious Task

The only Event ID 4698 in the log reveals: Task details: Name: \System_Telemetry_Updater Description: "Microsoft Windows System Telemetry Update Service" (spoofed) Trigger: LogonTrigger (runs every time a user logs in) Principal: SYSTEM (S-1-5-18), HighestAvailable run level Hidden: Enabled (hidden from normal task scheduler view) Action: Executes C:\Windows\System32\calc.exe Created by: User A (SID: S-1-5-21-1517760472-681045901-2887825990-1002)

**Expected:** TaskName: \System_Telemetry_Updater

### flag_recovery: Flag

The attacker disguised a persistence mechanism as a legitimate System_Telemetry_Updater service — a classic masquerading technique that relies on users not inspecting scheduled tasks closely.

**Expected:** [REDACTED]

## Lessons Learned

- Event ID 4698 records scheduled task creation; Event ID 4719 records audit policy changes — both are key hunting events in Windows security logs.
- Masquerading: naming a malicious task like a legitimate Microsoft telemetry service (with a spoofed description) hides it from casual inspection.
- Hidden tasks running as SYSTEM on logon are a persistent, stealthy foothold — inspect scheduled tasks for unknown LogonTrigger entries.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/forensics/The Foothold — Scheduled Task Persistence.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Foothold%20—%20Scheduled%20Task%20Persistence.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
