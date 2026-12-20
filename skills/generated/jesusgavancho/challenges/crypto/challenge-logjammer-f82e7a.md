---
id: challenge-logjammer-f82e7a
name: Logjammer
description: 用户 cyberjunkie 何时成功登录了他的计算机？（UTC 时间） 登录的事件 ID 为 4648，借此可以定位到以下记录 记得转换为 UTC 标准时间 27/03/2023 14:37:09 2004 0 4 0 0 0x8000020000000000 1120 Microsoft-Windows-Windows Firewall With Advanced Security/Firewall DESKTOP-887GK2L {11309293-FB68-4969-93F9-7F75A9032570} Metasploit C2 Bypass 1 2 6 4444 3 2147483647 1 1 0 0 0 S-1-5-21-3393683511-3463148672-371912004-1001 C:\Windows\System32\mmc.exe 542 65536 0 4719 0 0 13568 0 0x8020000000000000 13102 Security DESKTOP-887GK2L S-1-5-18 DESKTOP-887GK2L$ WORKGROUP 0x3e7 %%8274 %%12804 {0cce9227-69ae-11d9-bed3-505054503030} %%8449 4698 1 0 12804 0 0x80200000000
category: crypto
triggers: [logjammer, hash_cracking, ctf 11]
tools: [file, sherlock]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-67d2a618d90f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Logjammer

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-67d2a618d90f.json` (`TECH-9D832E703F394EEE`)
**Source validation:** `imported`

## When to use

- Logjammer
- hash_cracking
- CTF 11

## Steps

### 1. Task 1

用户 cyberjunkie 何时成功登录了他的计算机？（UTC 时间） 登录的事件 ID 为 4648，借此可以定位到以下记录 记得转换为 UTC 标准时间 27/03/2023 14:37:09 2004 0 4 0 0 0x8000020000000000 1120 Microsoft-Windows-Windows Firewall With Advanced Security/Firewall DESKTOP-887GK2L {11309293-FB68-4969-93F9-7F75A9032570} Metasploit C2 Bypass 1 2 6 4444 3 2147483647 1 1 0 0 0 S-1-5-21-3393683511-3463148672-371912004-1001 C:\Windows\System32\mmc.exe 542 65536 0 4719 0 0 13568 0 0x8020000000000000 13102 Security DESKTOP-887GK2L S-1-5-18 DESKTOP-887GK2L$ WORKGRO Documented artifact: 4648 0 0 12544 0 0x8020000000000000 13057 Security DESKTOP-887GK2L S-1-5-18 DESKTOP-887GK2L$ WORKGROUP 0x3e7 {00000000-0000-0000-0000-000000000000} CyberJunkie DESKTOP-887GK2L {00000000-0000-0000-0000-000000000000} localhost</Da

**Expected:** Other Object Access Events

### 2. Task 1 (command 2)

用户 cyberjunkie 何时成功登录了他的计算机？（UTC 时间） 登录的事件 ID 为 4648，借此可以定位到以下记录 记得转换为 UTC 标准时间 27/03/2023 14:37:09 2004 0 4 0 0 0x8000020000000000 1120 Microsoft-Windows-Windows Firewall With Advanced Security/Firewall DESKTOP-887GK2L {11309293-FB68-4969-93F9-7F75A9032570} Metasploit C2 Bypass 1 2 6 4444 3 2147483647 1 1 0 0 0 S-1-5-21-3393683511-3463148672-371912004-1001 C:\Windows\System32\mmc.exe 542 65536 0 4719 0 0 13568 0 0x8020000000000000 13102 Security DESKTOP-887GK2L S-1-5-18 DESKTOP-887GK2L$ WORKGRO Documented artifact: ## Task 2 > 用户篡改了系统的防火墙设置。分析防火墙事件日志以找出添加的防火墙规则的名称是什么？ 添加防火墙规则的事件 ID 为 `2004` 通过对日志文件的筛查，可以得到用户的用户 ID 为 `S-1-5-21-3393683511-3463148672-371912004-1001` 借此得到了以下记录

**Expected:** Other Object Access Events

### 3. Task 1 (command 3)

用户 cyberjunkie 何时成功登录了他的计算机？（UTC 时间） 登录的事件 ID 为 4648，借此可以定位到以下记录 记得转换为 UTC 标准时间 27/03/2023 14:37:09 2004 0 4 0 0 0x8000020000000000 1120 Microsoft-Windows-Windows Firewall With Advanced Security/Firewall DESKTOP-887GK2L {11309293-FB68-4969-93F9-7F75A9032570} Metasploit C2 Bypass 1 2 6 4444 3 2147483647 1 1 0 0 0 S-1-5-21-3393683511-3463148672-371912004-1001 C:\Windows\System32\mmc.exe 542 65536 0 4719 0 0 13568 0 0x8020000000000000 13102 Security DESKTOP-887GK2L S-1-5-18 DESKTOP-887GK2L$ WORKGRO

**Expected:** Other Object Access Events

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
