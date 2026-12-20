# The Coverup — Prefetch Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16104D0D81B552E4`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/forensics/The Coverup — Prefetch Analysis.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/forensics/The%20Coverup%20—%20Prefetch%20Analysis.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** BunaByte
**Difficulty:** 

## Description

The attacker was careful. Before deploying the ransomware, they deleted most of their tools from the compromised system. The files are gone, and the Recycle Bin was emptied. But Windows keeps a secret record. Every time a program runs, Windows Prefetch creates a trace file in C:\Windows\Prefetch. Even after the executable is deleted, the Prefetch file remains proving the program was executed. We pulled a Prefetch file from the compromised workstation. We suspect the attacker ran a well-known credential-dumping tool. Analyze the Prefetch file to identify what was executed. Files: artifacts.zip → MIMIKATZ.EXE-F084BEA4.pf (Windows Prefetch file, 3850 bytes)

## Concept

The attacker was careful. Before deploying the ransomware, they deleted most of their tools from the compromised system. The files are gone, and the Recycle Bin was emptied. But Windows keeps a secret record. Every time a program runs, Windows Prefetch creates a trace file in C:\Windows\Prefetch. Even after the executable is deleted, the Prefetch file remains proving the program was executed. We pulled a Prefetch file from the compromised workstation. We suspect the attacker ran a well-known credential-dumping tool. Analyze the Prefetch file to identify what was executed. Files: artifacts.zip → MIMIKATZ.EXE-F084BEA4.pf (Windows Prefetch file, 3850 bytes)

## Objective

Reproduce the documented solution for The Coverup — Prefetch Analysis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Identify the Prefetch File
- Flag

## Tools

file

## Phases

### analysis: 1. Identify the Prefetch File

The extracted file is a Windows Prefetch file — name format EXECUTABLE.EXE-HASH.pf: The filename immediately reveals: Executable: MIMIKATZ.EXE Path Hash: F084BEA4

**Expected:** MIMIKATZ.EXE-F084BEA4.pf

### flag_recovery: Flag

Note: this flag was marked "to verify" in the original writeup; the full walkthrough of the same challenge reports [REDACTED] — see [[The Coverup 4 — Full Walkthrough]].*

**Expected:** [REDACTED]

## Lessons Learned

- Windows Prefetch files survive even when the source executable is deleted — they are forensically valuable artifacts that prove program execution.
- The .pf filename encodes the executable name and a path hash, giving instant identification of the executed tool.
- Prefetch analysis caught the attacker red-handed running a credential dumper.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/forensics/The Coverup — Prefetch Analysis.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/forensics/The%20Coverup%20—%20Prefetch%20Analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
