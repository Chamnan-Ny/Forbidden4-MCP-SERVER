---
id: challenge-hyperfiletable-587952
name: Hyperfiletable
description: MFT 的 MD5 哈希值是多少？ 3730C2FEDCDC3ECD9B83CBEA08373226 MFTECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/MFTECmd Command line: -f D:\Downloads\hyperfiletable\mft.raw\mft.raw --csv D:\Downloads\hyperfiletable\mft.raw Warning: Administrator privileges not found! File type: Mft Processed D:\Downloads\hyperfiletable\mft.raw\mft.raw in 1.5877 seconds D:\Downloads\hyperfiletable\mft.raw\mft.raw: FILE records found: 110,818 (Free records: 7,240) File size: 115.5MB CSV output will be saved to D:\Downloads\hyperfiletable\mft.raw\20240102085049_M
category: forensics
triggers: [hyperfiletable, general, ctf 11]
tools: [file, sherlock]
artifacts: [.csv]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-bd58ab8c9701
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Hyperfiletable

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-bd58ab8c9701.json` (`TECH-BF37B37672E88467`)
**Source validation:** `imported`

## When to use

- Hyperfiletable
- general
- CTF 11

## Steps

### 1. Task 1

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

### 2. Task 1 (command 2)

MFT 的 MD5 哈希值是多少？ 3730C2FEDCDC3ECD9B83CBEA08373226 MFTECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/MFTECmd Command line: -f D:\Downloads\hyperfiletable\mft.raw\mft.raw --csv D:\Downloads\hyperfiletable\mft.raw Warning: Administrator privileges not found! File type: Mft Processed D:\Downloads\hyperfiletable\mft.raw\mft.raw in 1.5877 seconds D:\Downloads\hyperfiletable\mft.raw\mft.raw: FILE records found: 110,818 (Free records: 7,240) Fil Documented artifact: ## Task 2 :::info 这里使用到 [MFTECmd](https://github.com/EricZimmerman/MFTECmd) 这款工具 ::: > 系统中唯一用户的名称是什么？ 使用 `MFTECmd` 这款工具解析 mft 文件

**Expected:** 分析输出的结果文件，在其中搜索关键词 `\user`，即可得到用户个人文件夹的路径

### 3. Task 1 (command 3)

MFT 的 MD5 哈希值是多少？ 3730C2FEDCDC3ECD9B83CBEA08373226 MFTECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/MFTECmd Command line: -f D:\Downloads\hyperfiletable\mft.raw\mft.raw --csv D:\Downloads\hyperfiletable\mft.raw Warning: Administrator privileges not found! File type: Mft Processed D:\Downloads\hyperfiletable\mft.raw\mft.raw in 1.5877 seconds D:\Downloads\hyperfiletable\mft.raw\mft.raw: FILE records found: 110,818 (Free records: 7,240) Fil Documented artifact: ## Task 3 > 被该用户下载的恶意 HTA 的名称是什么？ 使用用户的默认下载目录作为关键词进行搜索 `.\Users\Randy Savage\Downloads` > 由于数据量较大，完整数据未在此体现 | EntryNumber | SequenceNumber | InUse | ParentEntryNumber | ParentSequenceNumber | ParentPath | FileName | Extension | FileSize | ReferenceCount | ReparseTarget | IsDirectory | HasAds | IsAds | `SI<FN` | uSecZeros | Copied | SiFlags | NameType | Created0x10 | Created0x30 | LastModified0x10 | LastModified0x30 | LastRecordChange0x10 | LastRecordChange0x30 | LastAcc

**Expected:** 分析输出的结果文件，在其中搜索关键词 `\user`，即可得到用户个人文件夹的路径

## Placeholders to review

`CRC32`, `CRC64`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
