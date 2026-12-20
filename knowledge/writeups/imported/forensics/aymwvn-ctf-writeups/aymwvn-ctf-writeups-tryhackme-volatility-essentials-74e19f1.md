# TryHackMe — Volatility Essentials

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68AB2D0CD70A52D0`
> Repository: Aymwvn/CTF-Writeups
> Original path: forensics-dfir/thm_volatility-essentials/README.md
> Source: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/forensics-dfir/thm_volatility-essentials/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** TryHackMe
**Difficulty:** medium

## Description

When a computer is running, everything currently happening — open programs, active network connections, typed passwords, malware mid-execution — lives in RAM, not on disk. The moment the machine shuts down, all of it is gone. In real incident response, before anyone touches a compromised machine, someone captures a memory dump — a frozen snapshot of RAM at that exact moment. Volatility is the open-source framework used to dig through that snapshot after the fact and pull out evidence: what processes were running, what network connections were open, what files were touched, and sometimes even malware hiding in memory that never touched the disk at all. This room works through two separate inv

## Concept

Reproduce the documented solution for TryHackMe — Volatility Essentials and recover the flag.

## Objective

Reproduce the documented solution for TryHackMe — Volatility Essentials and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 7/7 snippets parsed; none executed.

## Indicators

- Memory Forensics · Volatility 3 Framework · Windows Process Tree Analysis · DLL / Loaded Module Analysis · Handle Enumeration · SSDT / Rootkit Hook Awareness · Malware Identificati

## Tools

python, file, volatility, autopsy, dig

## Phases

### analysis: Step 2 — Finding the target process

Used windows.pstree (lists all running processes in their parent→child hierarchy) filtered down to anything Adobe-related: Why pstree and not just pslist: pstree shows the parent-child relationship, which matters a lot in forensics — malware often gets spawned by an unexpected parent (e.g., a Word document spawning cmd.exe is a huge red flag). Seeing a legitimate parent here helps confirm whether this process is behaving normally or not. Room questions answered at this stage: What is the absolut

```bash
python3 vol.py -f ~/Desktop/Investigations/Investigation-1.vmem windows.pstree | grep "Adobe"
```

**Expected:** shows the parent-child relationship, which matters a lot in forensics — malware often gets spawned by an unexpected parent (e.

### enumeration: Step 3 — Enumerating loaded DLLs

Once you have a PID, windows.dlllist shows every DLL (shared library) that process has loaded into memory — useful for spotting a legitimate process that's been hijacked into loading a malicious DLL (a technique called DLL injection/sideloading). Why this matters: legitimate DLLs almost always load from system32 or the application's own install folder. DLLs loading from unusual paths (temp folders, user directories) are a classic red flag for injected malicious code. Room question answered at th

```bash
python3 vol.py -f ~/Desktop/Investigations/Investigation-1.vmem windows.dlllist --pid 1640
```

**Expected:** shows every DLL (shared library) that process has loaded into memory — useful for spotting a legitimate process that's been hijacked into loading a malicious DLL (a technique called DLL injection/sideloading).

### analysis: Step 4 — Checking open handles

windows.handles lists every object (files, registry keys, mutexes, events, etc.) a process currently has a handle open to — this can reveal what a process is actively interacting with, including synchronization objects that malware sometimes uses to check "am I already running" (a common technique to avoid running twice). Room question answered at this stage: What is the name of the one KeyedEvent associated with the process's handles? → ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓

```bash
python3 vol.py -f ~/Desktop/Investigations/Investigation-1.vmem windows.handles --pid 1640
```

**Expected:** reveal what a process is actively interacting with, including synchronization objects that malware sometimes uses to check "am I already running" (a common technique to avoid running twice).

### analysis: Step 6 — Checking the SSDT for hooking

windows.ssdt dumps the System Service Descriptor Table — essentially the internal address table Windows uses to route system calls (like "create a file," "open a process") to their actual kernel code. Rootkits historically loved hooking this table — redirecting a legitimate system call to malicious code instead, so that even the OS itself gets fooled. Checking the address of a sensitive syscall like NtCreateFile (used every time a file gets created or opened) against its expected legitimate addr

```bash
python3 vol.py -f ~/Desktop/Investigations/Investigation-1.vmem windows.ssdt | grep "37"
```

### analysis: Step 1 — Hunting for suspicious DLL activity

Started broad — scanning windows.dlllist output for anything referencing a suspicious PID: The process name @WanaDecryptor@.exe immediately jumps out — real Windows/Adobe/system processes never name themselves with @ symbols like that. This is exactly the kind of naming pattern that should trigger suspicion during any real triage.

```bash
python3 vol.py -f ~/Desktop/Investigations/Investigation-2.raw windows.dlllist | grep "740"
```

**Expected:** output for anything referencing a suspicious PID: The process name @WanaDecryptor@.

### analysis: Step 2 — Mapping the infection chain

Used windows.pstree again, this time tracing the process's entire parent chain to understand how it got there — critical for understanding the actual infection/execution flow, not just spotting the malware in isolation. Why trace the parent, not just the malware itself: the parent process (tasksche.exe) is what *launched* @WanaDecryptor@, and understanding that launch chain is exactly what a real incident report needs — "how did this get executed" matters as much as "what got executed" for conta

```bash
python3 vol.py -f ~/Desktop/Investigations/Investigation-2.raw windows.pstree | grep "740"
python3 vol.py -f ~/Desktop/Investigations/Investigation-2.raw windows.pstree | grep "1940"
```

### recon: Step 3 — Confirming with a scan-based technique

windows.psscan differs from pstree/pslist in an important way: it scans raw memory pool signatures directly, rather than walking the OS's own process list structures. This means it can find processes even if malware has actively tried to hide itself from normal listing tools — a technique real rootkits and malware use (unlinking themselves from the OS's process list while still running). Getting a matching result here (same PID, same binary) confirms the process wasn't hidden — but running this

```bash
python3 vol.py -f ~/Desktop/Investigations/Investigation-2.raw windows.psscan | grep "740"
```

## Lessons Learned

- Memory forensics reveals what disk forensics can't. Running processes, active malware, in-memory-only artifacts — none of this survives a reboot, which is exactly why memory acquisition is a priority step in real incident response.
- Volatility isn't one tool, it's a framework of specialized plugins — each answering a different investigative question (pstree for hierarchy, dlllist for loaded libraries, handles for open objects, ssdt for kernel-level tampering, psscan for hidden processes).
- Naming conventions and unusual parent-child chains are huge red flags — @WanaDecryptor@.exe spawned by tasksche.exe is not subtle once you know what normal looks like, but you have to actually build the process tree to see it.
- psscan vs pstree/pslist is a meaningful distinction — scan-based tools catch what list-based tools can miss when malware actively hides itself.
- The MZ header check is a nice fundamental — a low-level, tool-agnostic way to confirm "this memory region really is an executable," useful even outside Volatility specifically.
- This complements my existing Autopsy (disk forensics) experience — I now have a starting point on both sides of DFIR: what's on disk, and what was live in memory.

## Source

- Repository: `Aymwvn/CTF-Writeups`
- Path: `forensics-dfir/thm_volatility-essentials/README.md`
- Commit: `ab5c7caad986ebdfcc99c1677aea89f82f12d053`
- URL: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/forensics-dfir/thm_volatility-essentials/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
