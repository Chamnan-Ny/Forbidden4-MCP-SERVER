# COTP 协议

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E03C8CE490086707`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-ics/COTP 协议.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-ics/COTP%20协议.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hello CTF
**Difficulty:** 

## Description

COTP 是 ISO OSI 七层模型中的传输层协议，其正式标准为 ISO 8073，对应的 RFC 文档是 RFC 905。你可以把它理解为 OSI 世界里的 "TCP"

## Concept

COTP 是 ISO OSI 七层模型中的传输层协议，其正式标准为 ISO 8073，对应的 RFC 文档是 RFC 905。你可以把它理解为 OSI 世界里的 "TCP"

## Objective

Reproduce the documented solution for COTP 协议 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- COTP（COTP 协议）

## Phases

### analysis: COTP（COTP 协议）

一眼过去全是 COTP 协议，过滤下 COTP 协议默认端口是 102，所以 {target_ip} 是工控设备 再新增 ip.src == {target_ip} 过滤下，查看工控响应的内容有没有什么异常 第 217 个包长度突然不一样，是之前的两倍 Payload 中还能看到明显的设备信息字符串 这说明攻击者/扫描方正在读取设备型号、版本等信息 因此，这个响应包就是题目要找的 "遭到攻击的数据包" 最后的 flag 如下

Documented artifact:
<REDACTED_FLAG>

**Expected:** 6ES7 211-1BE51-0XB0 ;V3.0

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-ics/COTP 协议.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-ics/COTP%20协议.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
