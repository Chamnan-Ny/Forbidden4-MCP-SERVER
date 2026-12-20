# RogueOne

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8E04B965D891AFC`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/RogueOne/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/RogueOne/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** CTF 11
**Difficulty:** 

## Description

请识别恶意进程并确认恶意进程的进程 ID。 首先，先识别出来镜像的基本信息 Volatility 3 Framework 2.5.0 Progress: 100.00 PDB scanning finished Variable Value Kernel Base 0xf80178400000 DTB 0x16a000 Symbols file:///home/randark/.local/lib/python3.10/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/3789767E34B7A48A3FC80CE12DE18E65-1.json.xz Is64Bit True IsPAE False layer_name 0 WindowsIntel32e memory_layer 1 FileLayer KdVersionBlock 0xf8017900f398 Major/Minor 15.19041 MachineType 34404 KeNumberProcessors 8 SystemTime 2023-08-10 11:32:00 NtSystemRoot C:\WINDOWS NtProductType NtProductWinNt NtMajorVersion 10 NtMinorVersion 0 PE MajorOperatingSystemVersion 10 PE MinorOperatingSystemVersion 0 PE Machine 34404 PE TimeDateStamp Mon Nov 24 23:45:00 2070 6812 svchost.exe "C:\Users\simon.stark\Downloads\svchost.exe" 4364 cmd.exe C:\WINDOWS\system32\cmd.exe 9204 conhost.exe \??\C:\WINDOWS\system32\conhost.exe 0x4 9784 SearchFilte

## Concept

请识别恶意进程并确认恶意进程的进程 ID。 首先，先识别出来镜像的基本信息 Volatility 3 Framework 2.5.0 Progress: 100.00 PDB scanning finished Variable Value Kernel Base 0xf80178400000 DTB 0x16a000 Symbols file:///home/randark/.local/lib/python3.10/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/3789767E34B7A48A3FC80CE12DE18E65-1.json.xz Is64Bit True IsPAE False layer_name 0 WindowsIntel32e memory_layer 1 FileLayer KdVersionBlock 0xf8017900f398 Major/Minor 15.19041 MachineType 34404 KeNumberProcessors 8 SystemTime 2023-08-10 11:32:00 NtSystemRoot C:\WINDOWS NtProductType NtProductWinNt NtMajorVersion 10 NtMinorVersion 0 PE MajorOperatingSystemVersion 10 PE MinorOperatingSystemVersion 0 PE Machine 34404 PE TimeDateStamp Mon Nov 24 23:45:00 2070 6812 svchost.exe "C:\Users\simon.stark\Downloads\svchost.exe" 4364 cmd.exe C:\WINDOWS\system32\cmd.exe 9204 conhost.exe \??\C:\WINDOWS\system32\conhost.exe 0x4 9784 SearchFilte

## Objective

Reproduce the documented solution for RogueOne and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1
- Task 1 (command 2)
- Task 1 (command 3)

## Tools

python, file, volatility, sherlock

## Phases

### analysis: Task 1

请识别恶意进程并确认恶意进程的进程 ID。 首先，先识别出来镜像的基本信息 Volatility 3 Framework 2.5.0 Progress: 100.00 PDB scanning finished Variable Value Kernel Base 0xf80178400000 DTB 0x16a000 Symbols file:///home/randark/.local/lib/python3.10/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/3789767E34B7A48A3FC80CE12DE18E65-1.json.xz Is64Bit True IsPAE False layer_name 0 WindowsIntel32e memory_layer 1 FileLayer KdVersionBlock 0xf8017900f398 Major/Minor 15.19041 MachineType 34404 KeNumberProcessors 8 SystemTime 2023-08-10

Documented artifact:
## Task 2

> SOC 团队认为恶意进程可能生成了另一个进程，使威胁参与者能够执行命令。该子进程的进程 ID 是多少？

查看进程树

**Expected:** 分析 `cmdline` 记录
...
根据常识，文件 `C:\Users\simon.stark\Downloads\svchost.exe` 绝对有问题，系统组件不可能存在于下载目录
...
从中可以定位到
...
对文件的内存地址进行定位
...
将文件提取出来
...
计算提取出来文件的哈希
...
在其中定位到 `PID` 为 6812 的记录

### analysis: Task 1 (command 2)

请识别恶意进程并确认恶意进程的进程 ID。 首先，先识别出来镜像的基本信息 Volatility 3 Framework 2.5.0 Progress: 100.00 PDB scanning finished Variable Value Kernel Base 0xf80178400000 DTB 0x16a000 Symbols file:///home/randark/.local/lib/python3.10/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/3789767E34B7A48A3FC80CE12DE18E65-1.json.xz Is64Bit True IsPAE False layer_name 0 WindowsIntel32e memory_layer 1 FileLayer KdVersionBlock 0xf8017900f398 Major/Minor 15.19041 MachineType 34404 KeNumberProcessors 8 SystemTime 2023-08-10

**Expected:** 分析 `cmdline` 记录
...
根据常识，文件 `C:\Users\simon.stark\Downloads\svchost.exe` 绝对有问题，系统组件不可能存在于下载目录
...
从中可以定位到
...
对文件的内存地址进行定位
...
将文件提取出来
...
计算提取出来文件的哈希
...
在其中定位到 `PID` 为 6812 的记录

### analysis: Task 1 (command 3)

请识别恶意进程并确认恶意进程的进程 ID。 首先，先识别出来镜像的基本信息 Volatility 3 Framework 2.5.0 Progress: 100.00 PDB scanning finished Variable Value Kernel Base 0xf80178400000 DTB 0x16a000 Symbols file:///home/randark/.local/lib/python3.10/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/3789767E34B7A48A3FC80CE12DE18E65-1.json.xz Is64Bit True IsPAE False layer_name 0 WindowsIntel32e memory_layer 1 FileLayer KdVersionBlock 0xf8017900f398 Major/Minor 15.19041 MachineType 34404 KeNumberProcessors 8 SystemTime 2023-08-10

Documented artifact:
## Task 3

> 逆向工程团队需要恶意文件样本进行分析。您的 SOC 经理指示您查找文件的哈希，然后将样本转发给逆向工程团队。恶意文件的 md5 哈希是什么？

在上文中，我们已经找到了恶意文件的绝对路径

**Expected:** 分析 `cmdline` 记录
...
根据常识，文件 `C:\Users\simon.stark\Downloads\svchost.exe` 绝对有问题，系统组件不可能存在于下载目录
...
从中可以定位到
...
对文件的内存地址进行定位
...
将文件提取出来
...
计算提取出来文件的哈希
...
在其中定位到 `PID` 为 6812 的记录

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/RogueOne/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/RogueOne/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
