# MQTT 协议

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C6B03286ECEF6023`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-ics/MQTT 协议.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-ics/MQTT%20协议.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hello CTF
**Difficulty:** 

## Description

MQTT（Message Queuing Telemetry Transport）是一种基于发布/订阅模式的轻量级通信协议，专为低带宽、不可靠网络下的物联网设备设计

## Concept

MQTT（Message Queuing Telemetry Transport）是一种基于发布/订阅模式的轻量级通信协议，专为低带宽、不可靠网络下的物联网设备设计

## Objective

Reproduce the documented solution for MQTT 协议 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 固定报头
- 工业物联网智能网关数据分析（MQTT 协议 + PNG 宽高篡改 + LSB 隐写）
- 工业物联网智能网关数据分析（MQTT 协议 + PNG 宽高篡改 + LSB 隐写） (command 2)

## Tools

wireshark

## Phases

### analysis: 固定报头

字节 1：高 4 位为 MQTT 控制报文类型，低 4 位为标志位（特定位有含义，如 PUBLISH 的 DUP/QoS/RETAIN） 剩余长度（Remaining Length）：从字节 2 开始，用 变长编码（每字节低 7 位为值，最高位为继续位），表示可变报头 + 有效载荷的总字节数 在 Wireshark 中，固定报头被解析为

**Expected:** MQ Telemetry Transport Protocol, ...
    Header Flags: 0x... (类型和标志)
    Msg Len: 剩余长度数值

### analysis: 工业物联网智能网关数据分析（MQTT 协议 + PNG 宽高篡改 + LSB 隐写）

先分析 MQTT PUBLISH 消息，过滤语法 可以看到这些关键字的长度有明显异常 拼接 f + l + a + g 的 ZIP 数据得到压缩包 再用 d 的解压密码解压缩出图片 修改宽高拿到 <REDACTED_FLAG>

Documented artifact:
mqtt.hdrflags == 0x30

### analysis: 工业物联网智能网关数据分析（MQTT 协议 + PNG 宽高篡改 + LSB 隐写） (command 2)

先分析 MQTT PUBLISH 消息，过滤语法 可以看到这些关键字的长度有明显异常 拼接 f + l + a + g 的 ZIP 数据得到压缩包 再用 d 的解压密码解压缩出图片 修改宽高拿到 <REDACTED_FLAG>

Documented artifact:
f : ZIP 十六进制数据开头，payload 以 504B0304 开始
l : ZIP 中间碎片
a : ZIP 中间碎片
g : ZIP 十六进制数据结尾
d : ZIP 密码 pass_1s_ea4y

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-ics/MQTT 协议.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-ics/MQTT%20协议.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
