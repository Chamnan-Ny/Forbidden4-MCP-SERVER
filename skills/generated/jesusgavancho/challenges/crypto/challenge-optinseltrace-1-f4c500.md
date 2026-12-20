---
id: challenge-optinseltrace-1-f4c500
name: OpTinselTrace-1
description: 小精灵正在使用的电子邮件客户端的名称是什么？ 列出 elfidence_collection\TriageData\C\users\Elfin\Appdata\Roaming 目录下的数据 eM Client ExifTool Version Number : 12.67 File Name : santa_deliveries.zip Directory : . File Size : 13 kB File Modification Date/Time : 2023:11:29 02:01:29+09:00 File Access Date/Time : 2023:12:20 10:18:26+09:00 File Inode Change Date/Time : 2023:12:19 23:53:16+09:00 Administrator:500:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: DefaultAccount:503:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b7
category: crypto
triggers: [optinseltrace-1, general, ctf 11]
tools: [file, exiftool, sherlock]
artifacts: [.zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-1debee717d30
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OpTinselTrace-1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-1debee717d30.json` (`TECH-6DB85729E5825730`)
**Source validation:** `imported`

## When to use

- OpTinselTrace-1
- general
- CTF 11

## Steps

### 1. Task 1

小精灵正在使用的电子邮件客户端的名称是什么？ 列出 elfidence_collection\TriageData\C\users\Elfin\Appdata\Roaming 目录下的数据 eM Client ExifTool Version Number : 12.67 File Name : santa_deliveries.zip Directory : . File Size : 13 kB File Modification Date/Time : 2023:11:29 02:01:29+09:00 File Access Date/Time : 2023:12:20 10:18:26+09:00 File Inode Change Date/Time : 2023:12:19 23:53:16+09:00 Administrator:500:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cf Documented artifact: Mode LastWriteTime Length Name ---- ------------- ------ ---- d---- 2023/12/11 17:05 eM Client d---- 2023/12/11 1:20 Microsoft d---- 2023/12/11 1:30 Notepad++ d---- 2023/12/11 1:30 top-secret

**Expected:** 查询 NTLM 的彩虹表即可得到

### 2. Task 1 (command 2)

小精灵正在使用的电子邮件客户端的名称是什么？ 列出 elfidence_collection\TriageData\C\users\Elfin\Appdata\Roaming 目录下的数据 eM Client ExifTool Version Number : 12.67 File Name : santa_deliveries.zip Directory : . File Size : 13 kB File Modification Date/Time : 2023:11:29 02:01:29+09:00 File Access Date/Time : 2023:12:20 10:18:26+09:00 File Inode Change Date/Time : 2023:12:19 23:53:16+09:00 Administrator:500:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cf Documented artifact: ## Task 2 > 威胁者正在使用的电子邮件是什么？ 下载软件之后，使用题目附件中的数据覆盖本地的 `Appdata` 文件夹，加载数据即可 :::note 不建议直接手撕，直接使用软件进行加载 `Appdata` 数据即可 :::

**Expected:** 查询 NTLM 的彩虹表即可得到

### 3. Task 1 (command 3)

小精灵正在使用的电子邮件客户端的名称是什么？ 列出 elfidence_collection\TriageData\C\users\Elfin\Appdata\Roaming 目录下的数据 eM Client ExifTool Version Number : 12.67 File Name : santa_deliveries.zip Directory : . File Size : 13 kB File Modification Date/Time : 2023:11:29 02:01:29+09:00 File Access Date/Time : 2023:12:20 10:18:26+09:00 File Inode Change Date/Time : 2023:12:19 23:53:16+09:00 Administrator:500:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cf Documented artifact: ## Task 3 > 威胁者什么时候联系小精灵？

**Expected:** 查询 NTLM 的彩虹表即可得到

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
