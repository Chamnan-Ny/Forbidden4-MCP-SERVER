# Logjammer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9D832E703F394EEE`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/Logjammer/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Logjammer/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** CTF 11
**Difficulty:** 

## Description

用户 cyberjunkie 何时成功登录了他的计算机？（UTC 时间） 登录的事件 ID 为 4648，借此可以定位到以下记录 记得转换为 UTC 标准时间 27/03/2023 14:37:09 2004 0 4 0 0 0x8000020000000000 1120 Microsoft-Windows-Windows Firewall With Advanced Security/Firewall DESKTOP-887GK2L {11309293-FB68-4969-93F9-7F75A9032570} Metasploit C2 Bypass 1 2 6 4444 3 2147483647 1 1 0 0 0 S-1-5-21-3393683511-3463148672-371912004-1001 C:\Windows\System32\mmc.exe 542 65536 0 4719 0 0 13568 0 0x8020000000000000 13102 Security DESKTOP-887GK2L S-1-5-18 DESKTOP-887GK2L$ WORKGROUP 0x3e7 %%8274 %%12804 {0cce9227-69ae-11d9-bed3-505054503030} %%8449 4698 1 0 12804 0 0x8020000000000000 13103 Security DESKTOP-887GK2L S-1-5-21-3393683511-3463148672-371912004-1001 CyberJunkie DESKTOP-887GK2L 0x25f28 \HTB-AUTOMATION ...... 4222124650660162 9320 6112 0 DESKTOP-887GK2L 2023-03-27T07:51:21.4599985 DESKTOP-887GK2L\CyberJunkie practice \HTB-AUTOMATION 2023-03-27T09:00:00 true 1 Least

## Concept

用户 cyberjunkie 何时成功登录了他的计算机？（UTC 时间） 登录的事件 ID 为 4648，借此可以定位到以下记录 记得转换为 UTC 标准时间 27/03/2023 14:37:09 2004 0 4 0 0 0x8000020000000000 1120 Microsoft-Windows-Windows Firewall With Advanced Security/Firewall DESKTOP-887GK2L {11309293-FB68-4969-93F9-7F75A9032570} Metasploit C2 Bypass 1 2 6 4444 3 2147483647 1 1 0 0 0 S-1-5-21-3393683511-3463148672-371912004-1001 C:\Windows\System32\mmc.exe 542 65536 0 4719 0 0 13568 0 0x8020000000000000 13102 Security DESKTOP-887GK2L S-1-5-18 DESKTOP-887GK2L$ WORKGROUP 0x3e7 %%8274 %%12804 {0cce9227-69ae-11d9-bed3-505054503030} %%8449 4698 1 0 12804 0 0x8020000000000000 13103 Security DESKTOP-887GK2L S-1-5-21-3393683511-3463148672-371912004-1001 CyberJunkie DESKTOP-887GK2L 0x25f28 \HTB-AUTOMATION ...... 4222124650660162 9320 6112 0 DESKTOP-887GK2L 2023-03-27T07:51:21.4599985 DESKTOP-887GK2L\CyberJunkie practice \HTB-AUTOMATION 2023-03-27T09:00:00 true 1 Least

## Objective

Reproduce the documented solution for Logjammer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1
- Task 1 (command 2)
- Task 1 (command 3)

## Tools

file, sherlock

## Phases

### analysis: Task 1

用户 cyberjunkie 何时成功登录了他的计算机？（UTC 时间） 登录的事件 ID 为 4648，借此可以定位到以下记录 记得转换为 UTC 标准时间 27/03/2023 14:37:09 2004 0 4 0 0 0x8000020000000000 1120 Microsoft-Windows-Windows Firewall With Advanced Security/Firewall DESKTOP-887GK2L {11309293-FB68-4969-93F9-7F75A9032570} Metasploit C2 Bypass 1 2 6 4444 3 2147483647 1 1 0 0 0 S-1-5-21-3393683511-3463148672-371912004-1001 C:\Windows\System32\mmc.exe 542 65536 0 4719 0 0 13568 0 0x8020000000000000 13102 Security DESKTOP-887GK2L S-1-5-18 DESKTOP-887GK2L$ WORKGRO

Documented artifact:

  
    
    4648
    0
    0
    12544
    0
    0x8020000000000000
    
    13057
    
    
    Security
    DESKTOP-887GK2L
    
  
  
    S-1-5-18
    DESKTOP-887GK2L$
    WORKGROUP
    0x3e7
    {00000000-0000-0000-0000-000000000000}
    CyberJunkie
    DESKTOP-887GK2L
    {00000000-0000-0000-0000-000000000000}
    localhost</Da

**Expected:** Other Object Access Events

### analysis: Task 1 (command 2)

用户 cyberjunkie 何时成功登录了他的计算机？（UTC 时间） 登录的事件 ID 为 4648，借此可以定位到以下记录 记得转换为 UTC 标准时间 27/03/2023 14:37:09 2004 0 4 0 0 0x8000020000000000 1120 Microsoft-Windows-Windows Firewall With Advanced Security/Firewall DESKTOP-887GK2L {11309293-FB68-4969-93F9-7F75A9032570} Metasploit C2 Bypass 1 2 6 4444 3 2147483647 1 1 0 0 0 S-1-5-21-3393683511-3463148672-371912004-1001 C:\Windows\System32\mmc.exe 542 65536 0 4719 0 0 13568 0 0x8020000000000000 13102 Security DESKTOP-887GK2L S-1-5-18 DESKTOP-887GK2L$ WORKGRO

Documented artifact:
## Task 2

> 用户篡改了系统的防火墙设置。分析防火墙事件日志以找出添加的防火墙规则的名称是什么？

添加防火墙规则的事件 ID 为 `2004`

通过对日志文件的筛查，可以得到用户的用户 ID 为 `S-1-5-21-3393683511-3463148672-371912004-1001`

借此得到了以下记录

**Expected:** Other Object Access Events

### analysis: Task 1 (command 3)

用户 cyberjunkie 何时成功登录了他的计算机？（UTC 时间） 登录的事件 ID 为 4648，借此可以定位到以下记录 记得转换为 UTC 标准时间 27/03/2023 14:37:09 2004 0 4 0 0 0x8000020000000000 1120 Microsoft-Windows-Windows Firewall With Advanced Security/Firewall DESKTOP-887GK2L {11309293-FB68-4969-93F9-7F75A9032570} Metasploit C2 Bypass 1 2 6 4444 3 2147483647 1 1 0 0 0 S-1-5-21-3393683511-3463148672-371912004-1001 C:\Windows\System32\mmc.exe 542 65536 0 4719 0 0 13568 0 0x8020000000000000 13102 Security DESKTOP-887GK2L S-1-5-18 DESKTOP-887GK2L$ WORKGRO

**Expected:** Other Object Access Events

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/Logjammer/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Logjammer/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
