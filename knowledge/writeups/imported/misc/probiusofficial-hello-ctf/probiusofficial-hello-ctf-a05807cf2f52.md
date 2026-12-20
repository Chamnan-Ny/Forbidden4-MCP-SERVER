# LSIS FEnet 协议

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-233BE92C0F27EB94`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-ics/LSIS FEnet 协议.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-ics/LSIS%20FEnet%20协议.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hello CTF
**Difficulty:** 

## Description

如果命令是读写连续地址（0x0018/0x0019），数据负载结构如下 请求读取： 请求写入： 响应：

## Concept

如果命令是读写连续地址（0x0018/0x0019），数据负载结构如下 请求读取： 请求写入： 响应：

## Objective

Reproduce the documented solution for LSIS FEnet 协议 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 数据负载结构（读取/写入）
- 协议精准定位分析（LSIS XGB Fast Ethernet 模块协议）
- 协议精准定位分析（LSIS XGB Fast Ethernet 模块协议） (command 2)

## Phases

### analysis: 数据负载结构（读取/写入）

如果命令是读写连续地址（0x0018/0x0019），数据负载结构如下 请求读取： 请求写入： 响应：

**Expected:** [起始地址]   (4 bytes, 地址格式取决于 PLC 内存区域)
[读取长度]   (2 bytes, 要读的字数/位数)
...
[起始地址]   (4 bytes)
[写入长度]   (2 bytes)
[写入数据]   (N bytes, 按 DataType 打包)
...
[数据字节数] (1 byte, 表示后续数据的字节长)
[结果数据]   (N bytes)

### analysis: 协议精准定位分析（LSIS XGB Fast Ethernet 模块协议）

此题与常规的 LSIS FEnet 协议不一样 查看会话只有这一组通信 考察 LSIS FEnet 协议，过滤出有用的 TCP 协议 第一个包的 Data 如下 按照 PDF 解析如下： 而 7d 刚好是 }，所以写入的数据是倒序的，把所有数据取出来过后得到 flag

```bash
ip.src == {target_ip} &&
ip.dst == {target_ip} &&
tcp.dstport == 2004 &&
tcp.len > 0
```

**Expected:** 4c 53 49 53 2d 58 47 54  00 00 00 00  a0 33  00 00  16 00
03 47 58 00 14 00  00 00 01 00  06 00  25 4d 42 32 30 30
04 00  7d 00 00 00

### analysis: 协议精准定位分析（LSIS XGB Fast Ethernet 模块协议） (command 2)

此题与常规的 LSIS FEnet 协议不一样 查看会话只有这一组通信 考察 LSIS FEnet 协议，过滤出有用的 TCP 协议 第一个包的 Data 如下 按照 PDF 解析如下： 而 7d 刚好是 }，所以写入的数据是倒序的，把所有数据取出来过后得到 flag

Documented artifact:
<REDACTED_FLAG>

**Expected:** 4c 53 49 53 2d 58 47 54  00 00 00 00  a0 33  00 00  16 00
03 47 58 00 14 00  00 00 01 00  06 00  25 4d 42 32 30 30
04 00  7d 00 00 00

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-ics/LSIS FEnet 协议.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-ics/LSIS%20FEnet%20协议.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
