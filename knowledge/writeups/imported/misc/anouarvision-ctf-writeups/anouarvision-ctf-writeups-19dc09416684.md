# Emergency Access

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1DF238300454F054`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/Girone_2026/3a_Giornata/Misc/EmergencyAccess/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/3a_Giornata/Misc/EmergencyAccess/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Legacy emergency terminal with a restrictive shell. The service exposes only a few documented commands, all blocked by a DEBUG mode. The goal is to enable the hidden maintenance mode and retrieve system logs containing the flag.

## Concept

Legacy emergency terminal with a restrictive shell. The service exposes only a few documented commands, all blocked by a DEBUG mode. The goal is to enable the hidden maintenance mode and retrieve system logs containing the flag.

## Objective

Reproduce the documented solution for Emergency Access and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Initial reconnaissance
- 1. Initial reconnaissance (command 2)
- 2. Enumerating hidden commands
- 3. Bypass: enabling maintenance mode

## Tools

netcat

## Phases

### recon: 1. Initial reconnaissance

Connect to the service via netcat: Banner output: All documented commands return:

```bash
ncat sfide.itscybergame.it
```

**Expected:** ERROR: Access denied. DEBUG mode required.

### recon: 1. Initial reconnaissance (command 2)

Connect to the service via netcat: Banner output: All documented commands return:

Documented artifact:
--- Welcome to Emergency Terminal v1.0 ---
Type 'help' for available commands.
restricted-sh> help
Available commands: ls, exit, status

**Expected:** ERROR: Access denied. DEBUG mode required.

### enumeration: 2. Enumerating hidden commands

The help command lists only ls, exit, and status, but the shell may accept undocumented commands. We fuzz common keywords related to debug/maintenance:

```bash
debug       # no response
debug on    # no response
enable debug # no response
maintenance  # no response
mode debug   # no response
DEBUG        # → ACTIVATION
```

### exploitation: 3. Bypass: enabling maintenance mode

The DEBUG command (case-sensitive, uppercase) is not shown by help but is accepted by the shell:

Documented artifact:
restricted-sh> DEBUG
*** MAINTENANCE MODE ACTIVATED ***
Enter unlock code (Hint: 2+2*2):

### analysis: 4. Solving the challenge math

The system requests a numeric code. The hint 2+2*2 tests operator precedence:

Documented artifact:
2 + 2*2
= 2 + 4      # multiplication first (precedence)
= 6

### analysis: 4. Solving the challenge math (command 2)

The system requests a numeric code. The hint 2+2*2 tests operator precedence:

Documented artifact:
restricted-sh> 6
Code accepted. Access to system logs granted.
Log 05/03/2026: Retrieving system flag... flag{...}

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/Girone_2026/3a_Giornata/Misc/EmergencyAccess/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/3a_Giornata/Misc/EmergencyAccess/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
