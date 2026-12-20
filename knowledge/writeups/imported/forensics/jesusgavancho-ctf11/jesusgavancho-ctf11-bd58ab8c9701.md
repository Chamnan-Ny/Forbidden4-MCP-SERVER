# Hyperfiletable

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF37B37672E88467`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/Hyperfiletable/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Hyperfiletable/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

MFT 的 MD5 哈希值是多少？ 3730C2FEDCDC3ECD9B83CBEA08373226 MFTECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/MFTECmd Command line: -f D:\Downloads\hyperfiletable\mft.raw\mft.raw --csv D:\Downloads\hyperfiletable\mft.raw Warning: Administrator privileges not found! File type: Mft Processed D:\Downloads\hyperfiletable\mft.raw\mft.raw in 1.5877 seconds D:\Downloads\hyperfiletable\mft.raw\mft.raw: FILE records found: 110,818 (Free records: 7,240) File size: 115.5MB CSV output will be saved to D:\Downloads\hyperfiletable\mft.raw\20240102085049_MFTECmd_$MFT_Output.csv ZoneId=3 HostUrl=https://doc-10-8k-docs.googleusercontent.com/docs/securesc/9p3kedtu9rd1pnhecjfevm1clqmh1kc1/9mob6oj9jdbq89eegoedo0c9f3fpmrnj/1680708975000/04991425918988780232/11676194732725945250Z/1hsQhtmZJW9xZGgniME93H3mXZIV4OKgX?e=download&uuid=56e1ab75-ea1e-41b7-bf92-9432

## Concept

MFT 的 MD5 哈希值是多少？ 3730C2FEDCDC3ECD9B83CBEA08373226 MFTECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/MFTECmd Command line: -f D:\Downloads\hyperfiletable\mft.raw\mft.raw --csv D:\Downloads\hyperfiletable\mft.raw Warning: Administrator privileges not found! File type: Mft Processed D:\Downloads\hyperfiletable\mft.raw\mft.raw in 1.5877 seconds D:\Downloads\hyperfiletable\mft.raw\mft.raw: FILE records found: 110,818 (Free records: 7,240) File size: 115.5MB CSV output will be saved to D:\Downloads\hyperfiletable\mft.raw\20240102085049_MFTECmd_$MFT_Output.csv ZoneId=3 HostUrl=https://doc-10-8k-docs.googleusercontent.com/docs/securesc/9p3kedtu9rd1pnhecjfevm1clqmh1kc1/9mob6oj9jdbq89eegoedo0c9f3fpmrnj/1680708975000/04991425918988780232/11676194732725945250Z/1hsQhtmZJW9xZGgniME93H3mXZIV4OKgX?e=download&uuid=56e1ab75-ea1e-41b7-bf92-9432

## Objective

Reproduce the documented solution for Hyperfiletable and recover the flag.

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

MFT 的 MD5 哈希值是多少？ 3730C2FEDCDC3ECD9B83CBEA08373226 MFTECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/MFTECmd Command line: -f D:\Downloads\hyperfiletable\mft.raw\mft.raw --csv D:\Downloads\hyperfiletable\mft.raw Warning: Administrator privileges not found! File type: Mft Processed D:\Downloads\hyperfiletable\mft.raw\mft.raw in 1.5877 seconds D:\Downloads\hyperfiletable\mft.raw\mft.raw: FILE records found: 110,818 (Free records: 7,240) Fil

```bash
File path and name: D:\Downloads\hyperfiletable\mft.raw\mft.raw
Name: mft.raw
Type: .raw
Size: 115.5 MB
Bytes: 121110528
Modified: 2023-06-02 22:38:10
Attributes: A
Copies: 1
CRC32: 29C15241
CRC64: 4EE3D6ED243B4347
MD5: 3730C2FEDCDC3ECD9B83CBEA08373226
```

**Expected:** 分析输出的结果文件，在其中搜索关键词 `\user`，即可得到用户个人文件夹的路径

### analysis: Task 1 (command 2)

MFT 的 MD5 哈希值是多少？ 3730C2FEDCDC3ECD9B83CBEA08373226 MFTECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/MFTECmd Command line: -f D:\Downloads\hyperfiletable\mft.raw\mft.raw --csv D:\Downloads\hyperfiletable\mft.raw Warning: Administrator privileges not found! File type: Mft Processed D:\Downloads\hyperfiletable\mft.raw\mft.raw in 1.5877 seconds D:\Downloads\hyperfiletable\mft.raw\mft.raw: FILE records found: 110,818 (Free records: 7,240) Fil

Documented artifact:
## Task 2

:::info

这里使用到 [MFTECmd](https://github.com/EricZimmerman/MFTECmd) 这款工具

:::

> 系统中唯一用户的名称是什么？

使用 `MFTECmd` 这款工具解析 mft 文件

**Expected:** 分析输出的结果文件，在其中搜索关键词 `\user`，即可得到用户个人文件夹的路径

### analysis: Task 1 (command 3)

MFT 的 MD5 哈希值是多少？ 3730C2FEDCDC3ECD9B83CBEA08373226 MFTECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/MFTECmd Command line: -f D:\Downloads\hyperfiletable\mft.raw\mft.raw --csv D:\Downloads\hyperfiletable\mft.raw Warning: Administrator privileges not found! File type: Mft Processed D:\Downloads\hyperfiletable\mft.raw\mft.raw in 1.5877 seconds D:\Downloads\hyperfiletable\mft.raw\mft.raw: FILE records found: 110,818 (Free records: 7,240) Fil

Documented artifact:
## Task 3

> 被该用户下载的恶意 HTA 的名称是什么？

使用用户的默认下载目录作为关键词进行搜索 `.\Users\Randy Savage\Downloads`

> 由于数据量较大，完整数据未在此体现

| EntryNumber | SequenceNumber | InUse | ParentEntryNumber | ParentSequenceNumber | ParentPath                     | FileName                       | Extension   | FileSize | ReferenceCount | ReparseTarget | IsDirectory | HasAds | IsAds | `SI<FN` | uSecZeros | Copied | SiFlags | NameType | Created0x10 | Created0x30 | LastModified0x10 | LastModified0x30 | LastRecordChange0x10 | LastRecordChange0x30 | LastAccess0x10 | LastAccess0x30 | UpdateSequenceNumber | LogfileSequenceNumber | SecurityId |
| :---------- | :------------- | :---- | :---------------- | :------------------- | :----------------------------- | :----------------------------- | :---------- | :------- | :------------- | :------------ | :---------- | :----- | :---- | :---- | :-------- | :----- | :------ | :------- | :---------- | :---------- | :--------------- | :--------------- | :--------

**Expected:** 分析输出的结果文件，在其中搜索关键词 `\user`，即可得到用户个人文件夹的路径

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/Hyperfiletable/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Hyperfiletable/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
