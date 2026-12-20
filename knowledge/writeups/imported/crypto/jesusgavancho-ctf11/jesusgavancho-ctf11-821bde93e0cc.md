# Tracer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A18A48D76E2F2435`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/Tracer/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Tracer/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF 11
**Difficulty:** 

## Description

SOC 团队怀疑有一个对手潜伏在他们的环境中，并且正在使用 PsExec 进行横向移动。一名初级 SOC 分析师特别报告了在一台工作站上使用了 PsExec。攻击者在系统上执行了多少次 PsExec？ 在 Security.evtx 中，日志第一条就是我们要追踪的 PsExec 对象 可以得到 PsExec 的具体服务的名称：PSEXESVC 使用 FullEventLogView 使用关键字 psexesvc security，共筛选出来 9 条记录 9 01: \<REDACTED_FLAG>\WINDOWS\PSEXESVC.EXE (Executable: True) 02: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\KERNEL32.DLL 03: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\KERNELBASE.DLL 04: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\LOCALE.NLS 05: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\USER32.DLL 06: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\USERENV.DLL 07: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\WIN32U.DLL 08: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\UCRTBASE.DLL 09: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\GDI32.DLL 10: \<REDACTED_FLAG>\WINDOWS

## Concept

SOC 团队怀疑有一个对手潜伏在他们的环境中，并且正在使用 PsExec 进行横向移动。一名初级 SOC 分析师特别报告了在一台工作站上使用了 PsExec。攻击者在系统上执行了多少次 PsExec？ 在 Security.evtx 中，日志第一条就是我们要追踪的 PsExec 对象 可以得到 PsExec 的具体服务的名称：PSEXESVC 使用 FullEventLogView 使用关键字 psexesvc security，共筛选出来 9 条记录 9 01: \<REDACTED_FLAG>\WINDOWS\PSEXESVC.EXE (Executable: True) 02: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\KERNEL32.DLL 03: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\KERNELBASE.DLL 04: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\LOCALE.NLS 05: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\USER32.DLL 06: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\USERENV.DLL 07: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\WIN32U.DLL 08: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\UCRTBASE.DLL 09: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\GDI32.DLL 10: \<REDACTED_FLAG>\WINDOWS

## Objective

Reproduce the documented solution for Tracer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1
- Task 1 (command 2)
- Task 1 (command 3)

## Tools

responder, sherlock

## Phases

### analysis: Task 1

SOC 团队怀疑有一个对手潜伏在他们的环境中，并且正在使用 PsExec 进行横向移动。一名初级 SOC 分析师特别报告了在一台工作站上使用了 PsExec。攻击者在系统上执行了多少次 PsExec？ 在 Security.evtx 中，日志第一条就是我们要追踪的 PsExec 对象 可以得到 PsExec 的具体服务的名称：PSEXESVC 使用 FullEventLogView 使用关键字 psexesvc security，共筛选出来 9 条记录 9 01: \<REDACTED_FLAG>\WINDOWS\PSEXESVC.EXE (Executable: True) 02: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\KERNEL32.DLL 03: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\KERNELBASE.DLL 04: \<REDACTED_FLAG>\WINDOWS\SYS

Documented artifact:

  
    
    4625
    0
    0
    12544
    0
    0x8010000000000000
    
    24554
    
    
    Security
    Forela-Wkstn002.forela.local
    
  
  
    S-1-5-18
    FORELA-WKSTN002$
    FORELA
    0x3e7
    S-1-0-0
    administrator
    FORELA-WKSTN002
    0xc000006d
    %%2313
    0xc000006a
    <Data

**Expected:** 即可从 key 文件的文件名中，得到主机名
...
按照顺序定位第五个即可

### analysis: Task 1 (command 2)

SOC 团队怀疑有一个对手潜伏在他们的环境中，并且正在使用 PsExec 进行横向移动。一名初级 SOC 分析师特别报告了在一台工作站上使用了 PsExec。攻击者在系统上执行了多少次 PsExec？ 在 Security.evtx 中，日志第一条就是我们要追踪的 PsExec 对象 可以得到 PsExec 的具体服务的名称：PSEXESVC 使用 FullEventLogView 使用关键字 psexesvc security，共筛选出来 9 条记录 9 01: \<REDACTED_FLAG>\WINDOWS\PSEXESVC.EXE (Executable: True) 02: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\KERNEL32.DLL 03: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\KERNELBASE.DLL 04: \<REDACTED_FLAG>\WINDOWS\SYS

Documented artifact:
## Task 2

> PsExec 工具释放的服务二进制文件的名称是什么，使得攻击者能够执行远程命令？

上一题中就有

**Expected:** 即可从 key 文件的文件名中，得到主机名
...
按照顺序定位第五个即可

### analysis: Task 1 (command 3)

SOC 团队怀疑有一个对手潜伏在他们的环境中，并且正在使用 PsExec 进行横向移动。一名初级 SOC 分析师特别报告了在一台工作站上使用了 PsExec。攻击者在系统上执行了多少次 PsExec？ 在 Security.evtx 中，日志第一条就是我们要追踪的 PsExec 对象 可以得到 PsExec 的具体服务的名称：PSEXESVC 使用 FullEventLogView 使用关键字 psexesvc security，共筛选出来 9 条记录 9 01: \<REDACTED_FLAG>\WINDOWS\PSEXESVC.EXE (Executable: True) 02: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\KERNEL32.DLL 03: \<REDACTED_FLAG>\WINDOWS\SYSTEM32\KERNELBASE.DLL 04: \<REDACTED_FLAG>\WINDOWS\SYS

Documented artifact:
## Task 3

> 现在我们确认了 PsExec 运行了多次，我们特别关注第 5 次运行的 PsExec 实例。PsExec 服务二进制文件运行的时间戳是什么？

:::warning

问题需要认真审题，需要注意的是，这里提问的是 `psexec` 的执行时间，而系统日志中所记录的是 `psexec` 执行用户登录的事件

:::

如果需要对程序的执行数据进行分析，结合题目中所给的附件，就只能对 `prefetch` 文件进行分析

接下来要对 `prefetch` 文件进行分析，因为 `prefetch` 文件中储存了程序在运行时的缓存数据，可能其中含有有价值的信息

为了对 `prefetch` 文件进行分析，将使用 [PECmd](https://github.com/EricZimmerman/PECmd) 这个工具

针对 `psexec`，定位到 `PSEXESVC.EXE-AD70946C.pf` 文件，进行分析

**Expected:** 即可从 key 文件的文件名中，得到主机名
...
按照顺序定位第五个即可

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/Tracer/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Tracer/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
