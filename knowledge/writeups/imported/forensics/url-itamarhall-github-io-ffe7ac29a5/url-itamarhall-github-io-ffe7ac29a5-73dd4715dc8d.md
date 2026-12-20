# Tracepoint

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-521D861A380CEA9C`
> Repository: url/itamarhall-github-io-ffe7ac29a5
> Original path: https://itamarhall.github.io/Tracepoint/blog/writeups/dissecting-process-hollowing-rogue-lsass-with-injected-shellcode/
> Source: https://itamarhall.github.io/Tracepoint/blog/writeups/dissecting-process-hollowing-rogue-lsass-with-injected-shellcode/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

The memory image analyzed in this writeup was provided as part of the 13Cubed "Investigating Windows Memory" course and can also be found in this Youtube video. The intent of this memory image is to display how "Process Hollowing" can be analyzed\determined using Volatility 3. Goal: The goal of the investigation is to determine whether or not Process hollowing was really in place, what were the affects on the host, how was it executed and what evidence did it leave in memory that we can investigate.

## Concept

Now that we have solid evidence of malicious activity, including processes and files present in the memory image we can pivot to a more traditional disk based forensics by extracting several artifacts: ShimCache (AppCompatCache) - treat as evidence of presence, not reliable proof of execution. Use it mainly to show a file existed (with rare exceptions 1, 2). Even if the SYSTEM hive can’t be exported, Volatility 3’s windows.shimcache can parse it from memory. Note limitations and corroborate with Amcache/PCA/Prefetch. Amcache - install/execution metadata (path, hash, timestamps). PCA (Program Compatibility Assistant) - AppCompat traces tied to user launches. Prefetch - Evidence of execution f

## Objective

Reproduce the documented solution for Tracepoint and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Investigation
- System Information
- Investigation - Finding malware in memory
- Investigation - Extracting artifacts for disk based analysis

## Tools

strings, file, volatility, dig

## Phases

### analysis: **Investigation**

Basic system information: This plugin basic metadata information such as: SystemTime - the time at which the image was taken MajorOperatingSystemVersion - Windows Version Major/Minor - Release version. windows.info* The plugin suggests that the Windows version is Windows 10 but the Major/Minor, which are "15.26100", seem to mismatch. So we will query the registry to determine the version more accurately: Query windows version registry* We an conclude this is Windows 11 because of the build numbe

**Expected:** windows.info
...
windows.registry.printkey --key "Microsoft\Windows NT\CurrentVersion" | grep -E "ProductName|ReleaseId|CurrentBuild|CurrentBuildNumber|CompositionEditionID|DisplayVersion"
...
windows.sessions

### analysis: System Information

OS Version: Windows 11 System Time (at capture): 2025-01-27 02:31:50 (UTC) Hostname: DESKTOP-MAHIJHF Username: User Process enumeration Starting off with simple process enumeration: windows.pslist in Volatility walks the ActiveProcessLinks doubly-linked list in the EPROCESS structure. Every process has an ActiveProcessLinks entry that points forward and backward to its neighbors. Together they form a circular doubly-linked list anchored at PsActiveProcessHead. By traversing this list, pslist sho

**Expected:** windows.pslist
...
windows.pslist | grep -i svchost
...
windows.pslist | grep 772 | grep -i services
...
windows.pslist | grep -i lsass.exe
...
windows.pslist | grep 628
...
windows.psscan
...
windows.netscan
windows.netstat

### analysis: **Investigation - Finding malware in memory**

Now that suspicious activity and related processes have been identified, the next step is to dig deeper. Given the evidence, the primary focus will be on the anomalous lsass.exe, which is likely at the core of this compromise. Investigating handles - lsass.exe: windows.handles lists the handles each process has open (files, registry keys, mutexes, events, named pipes, etc.), Which gives us evidence that reveal what a process is interacting with. lsass.exe handles* Process handle → cmd.exe (PID 1

**Expected:** windows.handles --pid 12028
...
windows.handles --pid 12088
...
windows.ldrmodules --pid 12028
...
windows.malfind --pid 12028
...
windows.procsentinel
...
windows.filescan | grep \Downloads

### analysis: **Investigation - Extracting artifacts for disk based analysis**

Now that we have solid evidence of malicious activity, including processes and files present in the memory image we can pivot to a more traditional disk based forensics by extracting several artifacts: ShimCache (AppCompatCache) - treat as evidence of presence, not reliable proof of execution. Use it mainly to show a file existed (with rare exceptions 1, 2). Even if the SYSTEM hive can’t be exported, Volatility 3’s windows.shimcache can parse it from memory. Note limitations and corroborate with

**Expected:** windows.shimcachemem
...
C:\Users\User\AppData\Local\Temp\svchost.exe

### analysis: Investigation - Poor man's malware analysis:

This section uses basic triage tools-PEStudio, strings, and MemProcFS (for running Elastic YARA). Target: svchost.exe at C:\Users\User\AppData\Local\Temp\ PEStudio - basic info PEStudio basic* SHA256: 79AEC4FDF6CC931BCEE95EA14F627AA7347DFDD861290BD40F518580CE028D86 Compilation time: Thu Jan 23 01:18:33 2025 (UTC) PEStudio - flagged imports PEStudio imports* Seven imports consistent with a hollowing/remote-injection toolchain: Assessment Given the confirmed memory-resident injection in LSASS and

**Expected:** CreateProcessA
GetThreadContext
SetThreadContext
VirtualAllocEx
VirtualProtect
VirtualQuery
WriteProcessMemory

### analysis: `invoice.pdf.exe` - `svchost.exe` relationship:

Actor (controller/launcher) - invoice.pdf.exe Masquerading loader executed by the user. Orchestrates the attack by launching the next-stage tool. Action file/process (injector/tool) - C:\Users\User\AppData\Local\Temp\svchost.exe Malicious injector that performs process hollowing/reflective injection into lsass.exe (memory-resident PE). Victim/target process - lsass.exe Hosts the injected code and subsequently enables attacker activity (e.g., spawning cmd.exe). Amcache provides execution evidence

**Expected:** Match Index:  0
Rule:         Windows_Trojan_Metasploit_7bc0f998
Tags:         
Author:       Elastic Security
Id:           7bc0f998-7014-4883-8a56-d5ee00c15aed
Fingerprint:  fdb5c665503f07b2fc1ed7e4e688295e1222a500bfb68418661db60c8e75e835
Creation_date: 2021-03-23
Last_modified: 2021-08-23
Description:  Identifies the API address lookup function leverage by metasploit shellcode
Threat_name:  Windows.Trojan.Metasploit
Severity:     84
Arch_context: x86
Scan_context: file, memory
License:      Elastic License v2
Os:           windows
Memory Type:  Virtual Memory (VAD)
Memory Tag:   
Base Address: 0x0000000140000000
PID:          12028
Process Name: lsass.exe
Process Path: \Device\HarddiskVolume3\Windows\System32\lsass.exe
CommandLine:  "C:\Windows\System32\lsass.exe"
User:         User
Created:      2025-01-27 02:30:54 UTC

Matches:
[]: 140004011

[] 140004011:
0000000140003fd0    00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00   ................
0000000140003fe0    00 00 00 00 00 00

## Source

- Repository: `url/itamarhall-github-io-ffe7ac29a5`
- Path: `https://itamarhall.github.io/Tracepoint/blog/writeups/dissecting-process-hollowing-rogue-lsass-with-injected-shellcode/`
- Commit: ``
- URL: https://itamarhall.github.io/Tracepoint/blog/writeups/dissecting-process-hollowing-rogue-lsass-with-injected-shellcode/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
