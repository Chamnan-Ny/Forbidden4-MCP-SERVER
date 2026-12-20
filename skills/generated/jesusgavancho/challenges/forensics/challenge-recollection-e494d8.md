---
id: challenge-recollection-e494d8
name: Recollection
description: 机器的操作系统是什么？ Volatility2 Volatility Foundation Volatility Framework 2.6.1 INFO : volatility.debug : Determining profile based on KDBG search... WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes Suggested Profile(s) : Win7SP1x64, Win7SP0x64, Win2008R2SP0x64, Win2008R2SP1x64_24000, Win2008R2SP1x64_23418, Win2008R2SP1x64, Win7SP
category: forensics
triggers: [recollection, memory_forensics, ctf 11]
tools: [python, strings, file, exiftool, volatility, sherlock]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-1655a9efe897
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Recollection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-1655a9efe897.json` (`TECH-D594225583CB5AA9`)
**Source validation:** `imported`

## When to use

- Recollection
- memory_forensics
- CTF 11

## Steps

### 1. Task 1

机器的操作系统是什么？ Volatility2 Volatility Foundation Volatility Framework 2.6.1 INFO : volatility.debug : Determining profile based on KDBG search... WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes Suggested Profile(s) : Win7SP1x64

**Expected:** Volatility3 ... 在其中关注到 ... 定位到 `\REGISTRY\MACHINE\SYSTEM` ... 然后将文件提取出来 ... 对 `file.None.0xfffffa8003b62990.b0ad704122d9cffddd57ec92991a1e99fc1ac02d5b4d8fd31720978c02635cb1.exe.dat` 这个文件，使用 `Pestudio` 进行分析 ... 定位 `Local Address` 即可 ... 然后将历史记录的文件提取出来 ... 从中可以定位到这条记录

### 2. Task 1 (command 2)

机器的操作系统是什么？ Volatility2 Volatility Foundation Volatility Framework 2.6.1 INFO : volatility.debug : Determining profile based on KDBG search... WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes Suggested Profile(s) : Win7SP1x64 Documented artifact: ## Task 2 > 内存转储是什么时候创建的？ 上文中就有

**Expected:** Volatility3 ... 在其中关注到 ... 定位到 `\REGISTRY\MACHINE\SYSTEM` ... 然后将文件提取出来 ... 对 `file.None.0xfffffa8003b62990.b0ad704122d9cffddd57ec92991a1e99fc1ac02d5b4d8fd31720978c02635cb1.exe.dat` 这个文件，使用 `Pestudio` 进行分析 ... 定位 `Local Address` 即可 ... 然后将历史记录的文件提取出来 ... 从中可以定位到这条记录

### 3. Task 1 (command 3)

机器的操作系统是什么？ Volatility2 Volatility Foundation Volatility Framework 2.6.1 INFO : volatility.debug : Determining profile based on KDBG search... WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes WARNING : volatility.debug : Overlay structure cpuinfo_x86 not present in vtypes Suggested Profile(s) : Win7SP1x64 Documented artifact: ## Task 3 > 在攻击者获得对机器的访问权限后，攻击者将一个混淆的 PowerShell 命令复制到了剪贴板上。这个命令是什么？

**Expected:** Volatility3 ... 在其中关注到 ... 定位到 `\REGISTRY\MACHINE\SYSTEM` ... 然后将文件提取出来 ... 对 `file.None.0xfffffa8003b62990.b0ad704122d9cffddd57ec92991a1e99fc1ac02d5b4d8fd31720978c02635cb1.exe.dat` 这个文件，使用 `Pestudio` 进行分析 ... 定位 `Local Address` 即可 ... 然后将历史记录的文件提取出来 ... 从中可以定位到这条记录

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
