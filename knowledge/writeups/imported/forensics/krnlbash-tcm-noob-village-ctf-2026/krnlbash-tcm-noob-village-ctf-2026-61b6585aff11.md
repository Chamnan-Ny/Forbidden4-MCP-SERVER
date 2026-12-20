# TCM Security: CTF @ DEF CON 2026 — Noob Village

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C6DC9CD59C706F5C`
> Repository: krnlbash/tcm-noob-village-ctf-2026
> Original path: Memory-Forensics/ghost-process-beacon/writeup.md
> Source: https://github.com/krnlbash/tcm-noob-village-ctf-2026/blob/b7718516d5d0adc13db897dfa88b201300f90c8d/Memory-Forensics/ghost-process-beacon/writeup.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Tcm Noob Village CTF 2026
**Difficulty:** 

## Description

Category: Memory Forensics / Process Analysis Flag: <REDACTED_FLAG>

## Concept

Category: Memory Forensics / Process Analysis Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for TCM Security: CTF @ DEF CON 2026 — Noob Village and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Triage
- Initial Triage (command 2)
- Cross-Referencing the Process Tree
- Confirming with Network Data

## Tools

strings

## Phases

### analysis: Initial Triage

The memory dump was noisy by design — it mixed in legitimate host telemetry (Windows Update, OneDrive, Teams, Defender signature versions, browser cache headers) with two base64-encoded blobs meant to look like "diagnostic" or "cached note" data: Decoding both from base64: Two candidate flags meant one of them was a planted red herring — the process table and netstat output were used to determine which.

Documented artifact:
cached_note=Tk9PQnt0aGlzX2lzX29ubHlfYV9kZWNveX18cHJvY2Vzcz1ub3RlcGFkLmV4ZXxjMj11cGRhdGVzLmV4YW1wbGUuY29t
encoded_beacon_note=Tk9PQntnaG9zdF9wcm9jZXNzX2JlYWNvbn18cHJvY2Vzcz1zdmNob3N0MzIuZXhlfGMyPWJlYWNvbi5maXJzdC1zaWduYWwubG9jYWw=

**Expected:** output were used to determine which.

### analysis: Initial Triage (command 2)

The memory dump was noisy by design — it mixed in legitimate host telemetry (Windows Update, OneDrive, Teams, Defender signature versions, browser cache headers) with two base64-encoded blobs meant to look like "diagnostic" or "cached note" data: Decoding both from base64: Two candidate flags meant one of them was a planted red herring — the process table and netstat output were used to determine which.

Documented artifact:
cached_note          -> <REDACTED_FLAG>|process=notepad.exe|c2=updates.example.com
encoded_beacon_note   -> <REDACTED_FLAG>|process=svchost32.exe|c2=beacon.first-signal.local

**Expected:** output were used to determine which.

### analysis: Cross-Referencing the Process Tree

Looking at the PID/PPID table: Two things stand out immediately: 1. svchost32.exe — note the trailing 32. Legitimate svchost.exe processes on Windows are always spawned by services.exe (PID 564 in this dump) and run under SYSTEM/NETWORK SERVICE/LOCAL SERVICE. This process instead has PPID 620, which is explorer.exe — a user's interactive desktop session — and it's running as mia, not SYSTEM. That's a classic masquerade: a malicious binary named to look like a trusted system process, dropped into

Documented artifact:
CommandLine=powershell.exe -NoProfile -WindowStyle Hidden -EncodedCommand 
parent_process=svchost32.exe
pid=1888
ppid=1337
network_destination=beacon.first-signal.local:443

**Expected:** PID   PPID  Name                 User    Notes
1337  620   svchost32.exe        mia     windows update
1888  1337  powershell.exe       mia     encoded beacon helper

### analysis: Confirming with Network Data

The connection table confirms the process is actively communicating with its C2: PID 1337 (svchost32.exe) has an active TLS session to beacon.first-signal.local. Compare this against the decoy's claimed C2, updates.example.com — that domain is real traffic in the capture, but it belongs to PID 820, a legitimate svchost.exe instance parented correctly under smss.exe/services.exe. It has nothing to do with the injected process.

**Expected:** Proto  Local Address       Foreign Address                    PID   State
TCP    {target_ip}:49701    beacon.first-signal.local:443       1337  ESTABLISHED

## Lessons Learned

- Always validate a suspicious process against its parent-child lineage and execution context (user vs. SYSTEM) — name alone (svchost32.exe vs svchost.exe) is often the only visible tell.
- Multiple "flag-shaped" strings in an artifact should be triangulated against independent evidence (process table + netstat) before submission — CTF authors plant decoys specifically to catch rushed analysis.
- Hidden-window PowerShell with -EncodedCommand spawned from a non-standard parent is a strong indicator of beaconing/C2 activity.

## Source

- Repository: `krnlbash/tcm-noob-village-ctf-2026`
- Path: `Memory-Forensics/ghost-process-beacon/writeup.md`
- Commit: `b7718516d5d0adc13db897dfa88b201300f90c8d`
- URL: https://github.com/krnlbash/tcm-noob-village-ctf-2026/blob/b7718516d5d0adc13db897dfa88b201300f90c8d/Memory-Forensics/ghost-process-beacon/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
