# MIFARE Classic 1K IC 卡

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5336903CB5D527D4`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-ics/IC 卡.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-ics/IC%20卡.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hello CTF
**Difficulty:** 

## Description

门禁卡、电梯卡、水卡大量使用它 用读卡器 dump 出的文件通常就是一个二进制镜像，大小正好 1KB（1024字节），在十六进制编辑器里就是 1024 个字节，每行 16 字节

## Concept

门禁卡、电梯卡、水卡大量使用它 用读卡器 dump 出的文件通常就是一个二进制镜像，大小正好 1KB（1024字节），在十六进制编辑器里就是 1024 个字节，每行 16 字节

## Objective

Reproduce the documented solution for MIFARE Classic 1K IC 卡 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 访问控制字节的十六进制规律
- IC 卡分析（MIFARE Classic 1K IC 卡）
- IC 卡分析（MIFARE Classic 1K IC 卡） (command 2)
- IC 卡分析（MIFARE Classic 1K IC 卡） (command 3)

## Tools

python

## Phases

### analysis: 访问控制字节的十六进制规律

以常见门禁卡为例，若块 3 为： 78 77 88 就是访问控制位（以及它的非值，实际存储是取反备份） C1 是用户字节，在不同应用中意义不同 从这些十六进制就能判断每个数据块是用密钥 A 还是密钥 B 读写，以及控制块自身能否更改 这种格式是分析卡片权限的基础

Documented artifact:
FF FF FF FF FF FF  78 77 88  C1  FF FF FF FF FF FF
│                 │         │   │
│                 │         │   └─ Key B：6 字节
│                 │         └──── GPB / 用户字节：1 字节
│                 └────────────── Access Bits：3 字节
└──────────────────────────────── Key A：6 字节

### analysis: IC 卡分析（MIFARE Classic 1K IC 卡）

两个文件只有 sector 2 的两个 Value Block 不同 这题的关键是通过金额块发现 IC 卡 Value Block 的存储规律 其中金额是小端序 金额差是 27000 - 25550 = 1450 更重要的是可以看出加密/校验规律 也就是 后面有多组伪造的 Value Block，结构类似 每组取 3 个位置 得到 <REDACTED_FLAG>

Documented artifact:
文件 1 block 9:
ce 63 00 00 31 9c ff ff ce 63 00 00 01 fe 01 fe

文件 2 block 9:
78 69 00 00 87 96 ff ff 78 69 00 00 01 fe 01 fe

**Expected:** [ value ][ ~value ][ value ][ addr ][ ~addr ][ addr ][ ~addr ]
...
第 1 字节：明文
第 5 字节：取反后得到明文
第 9 字节：明文

### analysis: IC 卡分析（MIFARE Classic 1K IC 卡） (command 2)

两个文件只有 sector 2 的两个 Value Block 不同 这题的关键是通过金额块发现 IC 卡 Value Block 的存储规律 其中金额是小端序 金额差是 27000 - 25550 = 1450 更重要的是可以看出加密/校验规律 也就是 后面有多组伪造的 Value Block，结构类似 每组取 3 个位置 得到 <REDACTED_FLAG>

Documented artifact:
0x000063ce = 25550
0x00006978 = 27000

**Expected:** [ value ][ ~value ][ value ][ addr ][ ~addr ][ addr ][ ~addr ]
...
第 1 字节：明文
第 5 字节：取反后得到明文
第 9 字节：明文

### analysis: IC 卡分析（MIFARE Classic 1K IC 卡） (command 3)

两个文件只有 sector 2 的两个 Value Block 不同 这题的关键是通过金额块发现 IC 卡 Value Block 的存储规律 其中金额是小端序 金额差是 27000 - 25550 = 1450 更重要的是可以看出加密/校验规律 也就是 后面有多组伪造的 Value Block，结构类似 每组取 3 个位置 得到 <REDACTED_FLAG>

Documented artifact:
ce 63 00 00  ->  31 9c ff ff
78 69 00 00  ->  87 96 ff ff

**Expected:** [ value ][ ~value ][ value ][ addr ][ ~addr ][ addr ][ ~addr ]
...
第 1 字节：明文
第 5 字节：取反后得到明文
第 9 字节：明文

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-ics/IC 卡.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-ics/IC%20卡.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
