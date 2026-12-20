---
id: challenge-volatility-4c775f
name: Volatility
description: Volatility is a free memory forensics tool developed and maintained by Volatility Foundation, commonly used by malware and SOC analysts within a blue team or as part of their detection and monitoring solutions. Volatility is written in Python and is made up of python plugins and modules designed as a plug-and-play way of analyzing memory dumps. Volatility is available for Windows, Linux, and Mac OS and is written purely in Python. Security Operations Center (SOC) is a team of IT security professionals tasked with monitoring, preventing , detecting , investigating, and responding to threats wit
category: forensics
triggers: [volatility, memory_forensics, unknown]
tools: [python, strings, file, volatility, git]
artifacts: [.xz]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-8138668ba2f4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Volatility

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-8138668ba2f4.json` (`TECH-52D7F853B81278DD`)
**Source validation:** `imported`

## When to use

- Volatility
- memory_forensics
- Unknown

## Steps

### 1. Memory Extraction

Extracting a memory dump can be performed in numerous ways, varying based on the requirements of your investigation. Listed below are a few of the techniques and tools that can be used to extract a memory from a bare-metal machine. FTK Imager Redline DumpIt.exe win32dd.exe / win64dd.exe Memoryze FastDump When using an extraction tool on a bare-metal host, it can usually take a considerable amount of time; take this into consideration during your investigation if time is a constraint. Most of the

**Expected:** ┌──(kali㉿kali)-[~/volatility/volatility3] └─$ unzip 'Practical Investigation Memory Files.zip' Archive: Practical Investigation Memory Files.zip inflating: Investigation-1.vmem inflating: Investigation-2.raw ┌──(kali㉿kali)-[~/volatility/volatility3] └─$ ┌──(kali㉿kali)-[~/volatility/volatility3] └─$ ls API_CHANGES.md mypy.ini test development 'Practical Investigation Memory Files.zip' volatility3 doc README.md vol.py Investigation-1.vmem requirements-dev.txt volshell.py Investigation-2.raw requir

### 2. Identifying Image Info and Profiles

By default, Volatility comes with all existing Windows profiles from Windows XP to Windows 10. Image profiles can be hard to determine if you don't know exactly what version and build the machine you extracted a memory dump from was. In some cases, you may be given a memory file with no other context, and it is up to you to figure out where to go from there. In that case, Volatility has your back and comes with the imageinfo plugin. This plugin will take the provided memory dump and assign it a Documented artifact: ──(kali㉿kali)-[~/volatility/volatility3] └─$ python3 vol.py -f Investigation-1.vmem windows.info Volatility 3 Framework 2.4.1 Progress: 99.99 Reading Symbol layer Progress: 100.00 PDB scanning finished Variable Value Kernel Base 0x804d7000 DTB 0x2fe000 Symbols file:///home/kali/volatility/volatility3/volatility3/symbols/windows/ntkrnlpa.pdb/30B5FB31AE7E4ACAABA750AA241FF331-1.json.xz Is64Bit False IsPAE True layer_name 0 WindowsIntelPAE memory_layer 1 FileLayer KdDebuggerData

### 3. Listing Processes and Connections

Five different plugins within Volatility allow you to dump processes and network connections, each with varying techniques used. In this task, we will be discussing each and its pros and cons when it comes to evasion techniques used by adversaries. The most basic way of listing processes is using pslist; this plugin will get the list of processes from the doubly-linked list that keeps track of processes in memory, equivalent to the process list in task manager. The output from this plugin will i Documented artifact: thmanalyst@ubuntu:/opt/volatility3$ python3 vol.py -f dump.vmem windows.pslist Volatility 3 Framework 1.0.1 Progress: 100.00 PDB scanning finished PID PPID ImageFileName Offset(V) Threads Handles SessionId Wow64 CreateTime ExitTime File output 4 0 System 0x823c89c8 53 240 N/A False N/A N/A Disabled 368 4 smss.exe 0x822f1020 3 19 N/A False 2012-07-22 02:42:31.000000 N/A Disabled 584 368 csrss.exe 0x822a0598 9 326 0 False 2012-07-22 02:42:32.000000 N/A Disabled 608 368 winlog

**Expected:** output from this plugin will include all current processes and terminated processes with their exit times.

### 4. Volatility Hunting and Detection Capabilities

Volatility offers a plethora of plugins that can be used to aid in your hunting and detection capabilities when hunting for malware or other anomalies within a system's memory. It is recommended that you have a basic understanding of how evasion techniques and various malware techniques are employed by adversaries, as well as how to hunt and detect them before going through this section. The first plugin we will be talking about that is one of the most useful when hunting for code injection is m Documented artifact: thmanalyst@ubuntu:/opt/volatility3$ python3 vol.py -f dump.vmem windows.malfind Volatility 3 Framework 1.0.1 Progress: 100.00 PDB scanning finished PID Process Start VPN End VPN Tag Protection CommitCharge PrivateMemory File output Hexdump Disasm 584 csrss.exe 0x7f6f0000 0x7f7effff Vad PAGE_EXECUTE_READWRITE00 Disabled c8 00 00 00 91 01 00 00 ........ ff ee ff ee 08 70 00 00 .....p.. 08 00 00 00 00 fe 00 00 ........ 00 00 10 00 00 20 00 00 ........ 00 02 00 00 00 20 00 00 .

### 5. Advanced Memory Forensics

Advanced Memory Forensics can become confusing when you begin talking about system objects and how malware interacts directly with the system, especially if you do not have prior experience hunting some of the techniques used such as hooking and driver manipulation. When dealing with an advanced adversary, you may encounter malware, most of the time rootkits that will employ very nasty evasion measures that will require you as an analyst to dive into the drivers, mutexes, and hooked functions. A Documented artifact: thmanalyst@ubuntu:/opt/volatility3$ python3 vol.py -f dump.vmem windows.ssdt Volatility 3 Framework 1.0.1 Progress: 100.00 PDB scanning finished Index Address Module Symbol 0 0x80599948 ntoskrnl NtAcceptConnectPort 1 0x805e6db6 ntoskrnl NtAccessCheck 2 0x805ea5fc ntoskrnl NtAccessCheckAndAuditAlarm 3 0x805e6de8 ntoskrnl NtAccessCheckByType 4 0x805ea636 ntoskrnl NtAccessCheckByTypeAndAuditAlarm 5 0x805e6e1e ntoskrnl NtAccessCheckByTypeResultList 6 0x805ea67a ntoskrnl NtAcces

**Expected:** output its results.

### 6. Practical Investigations

Case 001 - BOB! THIS ISN'T A HORSE! Your SOC has informed you that they have gathered a memory dump from a quarantined endpoint thought to have been compromised by a banking trojan masquerading as an Adobe document. Your job is to use your knowledge of threat intelligence and reverse engineering to perform memory forensics on the infected host. You have been informed of a suspicious IP in connection to the file that could be helpful. {target_ip} The memory file is located in /Scenarios/Investig

**Expected:** ┌──(kali㉿kali)-[~/volatility/volatility3] └─$ python3 vol.py -f Investigation-1.vmem windows.info Volatility 3 Framework 2.4.1 Progress: 100.00 PDB scanning finished Variable Value Kernel Base 0x804d7000 DTB 0x2fe000 Symbols file:///home/kali/volatility/volatility3/volatility3/symbols/windows/ntkrnlpa.pdb/30B5FB31AE7E4ACAABA750AA241FF331-1.json.xz Is64Bit False IsPAE True layer_name 0 WindowsIntelPAE memory_layer 1 FileLayer KdDebuggerDataBlock 0x80545ae0 NTBuildLab 2600.xpsp.080413-2111 CSDVers

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
