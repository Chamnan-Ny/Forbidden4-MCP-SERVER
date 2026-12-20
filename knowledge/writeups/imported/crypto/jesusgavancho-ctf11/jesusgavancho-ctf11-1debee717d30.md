# OpTinselTrace-1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6DB85729E5825730`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/OpTinselTrace-1/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/OpTinselTrace-1/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

小精灵正在使用的电子邮件客户端的名称是什么？ 列出 elfidence_collection\TriageData\C\users\Elfin\Appdata\Roaming 目录下的数据 eM Client ExifTool Version Number : 12.67 File Name : santa_deliveries.zip Directory : . File Size : 13 kB File Modification Date/Time : 2023:11:29 02:01:29+09:00 File Access Date/Time : 2023:12:20 10:18:26+09:00 File Inode Change Date/Time : 2023:12:19 23:53:16+09:00 Administrator:500:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: DefaultAccount:503:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: WDAGUtilityAccount:504:aad3b435b51404eeaad3b435b51404ee:95199bba413194e567908de6220d677e::: Elfin:1001:aad3b435b51404eeaad3b435b51404ee:529848fe56902d9595be4a608f9fbe89:::

## Concept

小精灵正在使用的电子邮件客户端的名称是什么？ 列出 elfidence_collection\TriageData\C\users\Elfin\Appdata\Roaming 目录下的数据 eM Client ExifTool Version Number : 12.67 File Name : santa_deliveries.zip Directory : . File Size : 13 kB File Modification Date/Time : 2023:11:29 02:01:29+09:00 File Access Date/Time : 2023:12:20 10:18:26+09:00 File Inode Change Date/Time : 2023:12:19 23:53:16+09:00 Administrator:500:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: DefaultAccount:503:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: WDAGUtilityAccount:504:aad3b435b51404eeaad3b435b51404ee:95199bba413194e567908de6220d677e::: Elfin:1001:aad3b435b51404eeaad3b435b51404ee:529848fe56902d9595be4a608f9fbe89:::

## Objective

Reproduce the documented solution for OpTinselTrace-1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1
- Task 1 (command 2)
- Task 1 (command 3)

## Tools

file, exiftool, sherlock

## Phases

### analysis: Task 1

小精灵正在使用的电子邮件客户端的名称是什么？ 列出 elfidence_collection\TriageData\C\users\Elfin\Appdata\Roaming 目录下的数据 eM Client ExifTool Version Number : 12.67 File Name : santa_deliveries.zip Directory : . File Size : 13 kB File Modification Date/Time : 2023:11:29 02:01:29+09:00 File Access Date/Time : 2023:12:20 10:18:26+09:00 File Inode Change Date/Time : 2023:12:19 23:53:16+09:00 Administrator:500:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cf

Documented artifact:
Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d----          2023/12/11    17:05                eM Client
d----          2023/12/11     1:20                Microsoft
d----          2023/12/11     1:30                Notepad++
d----          2023/12/11     1:30                top-secret

**Expected:** 查询 NTLM 的彩虹表即可得到

### analysis: Task 1 (command 2)

小精灵正在使用的电子邮件客户端的名称是什么？ 列出 elfidence_collection\TriageData\C\users\Elfin\Appdata\Roaming 目录下的数据 eM Client ExifTool Version Number : 12.67 File Name : santa_deliveries.zip Directory : . File Size : 13 kB File Modification Date/Time : 2023:11:29 02:01:29+09:00 File Access Date/Time : 2023:12:20 10:18:26+09:00 File Inode Change Date/Time : 2023:12:19 23:53:16+09:00 Administrator:500:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cf

Documented artifact:
## Task 2

> 威胁者正在使用的电子邮件是什么？

下载软件之后，使用题目附件中的数据覆盖本地的 `Appdata` 文件夹，加载数据即可

:::note

不建议直接手撕，直接使用软件进行加载 `Appdata` 数据即可

:::

**Expected:** 查询 NTLM 的彩虹表即可得到

### analysis: Task 1 (command 3)

小精灵正在使用的电子邮件客户端的名称是什么？ 列出 elfidence_collection\TriageData\C\users\Elfin\Appdata\Roaming 目录下的数据 eM Client ExifTool Version Number : 12.67 File Name : santa_deliveries.zip Directory : . File Size : 13 kB File Modification Date/Time : 2023:11:29 02:01:29+09:00 File Access Date/Time : 2023:12:20 10:18:26+09:00 File Inode Change Date/Time : 2023:12:19 23:53:16+09:00 Administrator:500:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0::: Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cf

Documented artifact:
## Task 3

> 威胁者什么时候联系小精灵？

**Expected:** 查询 NTLM 的彩虹表即可得到

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/OpTinselTrace-1/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/OpTinselTrace-1/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
