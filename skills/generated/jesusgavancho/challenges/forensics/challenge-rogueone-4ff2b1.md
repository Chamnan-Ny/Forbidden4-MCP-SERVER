---
id: challenge-rogueone-4ff2b1
name: RogueOne
description: 请识别恶意进程并确认恶意进程的进程 ID。 首先，先识别出来镜像的基本信息 Volatility 3 Framework 2.5.0 Progress: 100.00 PDB scanning finished Variable Value Kernel Base 0xf80178400000 DTB 0x16a000 Symbols file:///home/randark/.local/lib/python3.10/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/3789767E34B7A48A3FC80CE12DE18E65-1.json.xz Is64Bit True IsPAE False layer_name 0 WindowsIntel32e memory_layer 1 FileLayer KdVersionBlock 0xf8017900f398 Major/Minor 15.19041 MachineType 34404 KeNumberProcessors 8 SystemTime 2023-08-10 11:32:00 NtSystemRoot C:\WINDOWS NtProductType NtProductWinNt NtMajorVersion 10 NtMinorVersion 0 PE
category: forensics
triggers: [rogueone, memory_forensics, ctf 11]
tools: [python, file, volatility, sherlock]
artifacts: [.xz]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-c8b2b2a1ce48
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# RogueOne

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-c8b2b2a1ce48.json` (`TECH-B8E04B965D891AFC`)
**Source validation:** `imported`

## When to use

- RogueOne
- memory_forensics
- CTF 11

## Steps

### 1. Task 1

请识别恶意进程并确认恶意进程的进程 ID。 首先，先识别出来镜像的基本信息 Volatility 3 Framework 2.5.0 Progress: 100.00 PDB scanning finished Variable Value Kernel Base 0xf80178400000 DTB 0x16a000 Symbols file:///home/randark/.local/lib/python3.10/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/3789767E34B7A48A3FC80CE12DE18E65-1.json.xz Is64Bit True IsPAE False layer_name 0 WindowsIntel32e memory_layer 1 FileLayer KdVersionBlock 0xf8017900f398 Major/Minor 15.19041 MachineType 34404 KeNumberProcessors 8 SystemTime 2023-08-10 Documented artifact: ## Task 2 > SOC 团队认为恶意进程可能生成了另一个进程，使威胁参与者能够执行命令。该子进程的进程 ID 是多少？ 查看进程树

**Expected:** 分析 `cmdline` 记录 ... 根据常识，文件 `C:\Users\simon.stark\Downloads\svchost.exe` 绝对有问题，系统组件不可能存在于下载目录 ... 从中可以定位到 ... 对文件的内存地址进行定位 ... 将文件提取出来 ... 计算提取出来文件的哈希 ... 在其中定位到 `PID` 为 6812 的记录

### 2. Task 1 (command 2)

请识别恶意进程并确认恶意进程的进程 ID。 首先，先识别出来镜像的基本信息 Volatility 3 Framework 2.5.0 Progress: 100.00 PDB scanning finished Variable Value Kernel Base 0xf80178400000 DTB 0x16a000 Symbols file:///home/randark/.local/lib/python3.10/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/3789767E34B7A48A3FC80CE12DE18E65-1.json.xz Is64Bit True IsPAE False layer_name 0 WindowsIntel32e memory_layer 1 FileLayer KdVersionBlock 0xf8017900f398 Major/Minor 15.19041 MachineType 34404 KeNumberProcessors 8 SystemTime 2023-08-10

**Expected:** 分析 `cmdline` 记录 ... 根据常识，文件 `C:\Users\simon.stark\Downloads\svchost.exe` 绝对有问题，系统组件不可能存在于下载目录 ... 从中可以定位到 ... 对文件的内存地址进行定位 ... 将文件提取出来 ... 计算提取出来文件的哈希 ... 在其中定位到 `PID` 为 6812 的记录

### 3. Task 1 (command 3)

请识别恶意进程并确认恶意进程的进程 ID。 首先，先识别出来镜像的基本信息 Volatility 3 Framework 2.5.0 Progress: 100.00 PDB scanning finished Variable Value Kernel Base 0xf80178400000 DTB 0x16a000 Symbols file:///home/randark/.local/lib/python3.10/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/3789767E34B7A48A3FC80CE12DE18E65-1.json.xz Is64Bit True IsPAE False layer_name 0 WindowsIntel32e memory_layer 1 FileLayer KdVersionBlock 0xf8017900f398 Major/Minor 15.19041 MachineType 34404 KeNumberProcessors 8 SystemTime 2023-08-10 Documented artifact: ## Task 3 > 逆向工程团队需要恶意文件样本进行分析。您的 SOC 经理指示您查找文件的哈希，然后将样本转发给逆向工程团队。恶意文件的 md5 哈希是什么？ 在上文中，我们已经找到了恶意文件的绝对路径

**Expected:** 分析 `cmdline` 记录 ... 根据常识，文件 `C:\Users\simon.stark\Downloads\svchost.exe` 绝对有问题，系统组件不可能存在于下载目录 ... 从中可以定位到 ... 对文件的内存地址进行定位 ... 将文件提取出来 ... 计算提取出来文件的哈希 ... 在其中定位到 `PID` 为 6812 的记录

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
