# JT/T 808 协议

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-25A8A4270DBB52E6`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-ics/JT T 808 协议.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-ics/JT%20T%20808%20协议.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hello CTF
**Difficulty:** 

## Description

JT/T 808 是交通运输行业标准《道路运输车辆卫星定位系统 北斗兼容车载终端通讯协议》，规定了车载终端与监控平台之间的数据通信格式 协议基于 TCP 或 UDP，采用大端字节序，报文整体以 0x7E 为帧边界，内部需经过转义处理

## Concept

JT/T 808 是交通运输行业标准《道路运输车辆卫星定位系统 北斗兼容车载终端通讯协议》，规定了车载终端与监控平台之间的数据通信格式 协议基于 TCP 或 UDP，采用大端字节序，报文整体以 0x7E 为帧边界，内部需经过转义处理

## Objective

Reproduce the documented solution for JT/T 808 协议 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 报文封装格式
- 消息头结构
- 消息流水号（2 字节，u16）
- 司机的身份（JT/T808 车载终端通信协议）

## Tools

python, strings, file

## Phases

### analysis: 报文封装格式

每个完整报文由标识位包裹，内部包含消息头、消息体和校验码 标识位：固定 0x7E，标识一帧的开始和结束 消息头：固定 12 字节（无分包）或 16 字节（有分包），包含消息 ID、属性、终端手机号、流水号等 消息体：长度由消息头中的 "消息体长度" 字段决定，内容取决于消息 ID 校验码：从消息头第一个字节到消息体最后一个字节，纯异或

Documented artifact:
+--------+--------+----------+--------+--------+
| 标识位 | 消息头 | 消息体   | 校验码 | 标识位 |
| 0x7e   | 变长   | 变长     | 1 byte | 0x7e   |
+--------+--------+----------+--------+--------+

### analysis: 消息头结构

消息头结构如下：

Documented artifact:
Offset: 0      2       4        10       12
        +------+-------+--------+--------+
        | 消息ID | 消息体属性 | 终端手机号 | 消息流水号 |
        +------+-------+--------+--------+
          u16    u16       u48       u16

### analysis: 消息流水号（2 字节，u16）

由发送方递增，从 0 开始循环，用于匹配应答 通用解题脚本

**Expected:** import argparse
import json
import os
import re
import socket
import struct
from collections import defaultdict

MSG_NAMES = {
    0x0001: "终端通用应答",
    0x0002: "终端心跳",
    0x0003: "终端注销",
    0x0100: "终端注册",
    0x0102: "终端鉴权",
    0x0104: "查询终端参数应答",
    0x0107: "查询终端属性应答",
    0x0200: "位置信息汇报",
    0x0201: "位置信息查询应答",
    0x0301: "事件报告",
    0x0302: "提问应答",
    0x0500: "车辆控制应答",
    0x0700: "行驶记录数据上传",
    0x0701: "电子运单上报",
    0x0702: "驾驶员身份信息采集上报",
    0x0704: "定位数据批量上传",
    0x0800: "多媒体事件信息上传",
    0x0801: "多媒体数据上传",
    0x0900: "数据上行透传",
    0x0A00: "终端RSA公钥",
    0x8001: "平台通用应答",
    0x8100: "终端注册应答",
    0x8103: "设置终端参数",
    0x8104: "查询终端参数",
    0x8105: "终端控制",
    0x8201: "位置信息查询",
    0x8202: "临时位置跟踪控制",
    0x8300: "文本信息下发",
    0x8400: "电话回拨",
    0x8500: "车辆控制",
    0x8600: "设置圆形区域",
    0x8602: "设置矩形区域",
    0x8604: "设置多边形区域",
    0x8606: "设置路线",
    0x8801: "摄像头立即拍摄命令",
    0x8900: "数据下行透传",
}

RESULT_NAMES = {
    0: "成功/确认",
    1: "失败",
    2: "消息有误",
    3: "不支持

### analysis: 司机的身份（JT/T808 车载终端通信协议）

打开流量包可以发现大量以 7e 开头、7e 结尾的 JT/T 808 帧 在 No.16 流量中，其中关键报文头 解析 0x0702 正好是驾驶员身份信息采集上报，消息体开头为 取出这 180 字节发现是 UTF-16BE。每两个字节对应一个汉字 完整取出来得到 用 "新约佛论禅 / 新佛曰" 解密，得到一串 Base64 连续 Base 解码得到 <REDACTED_FLAG>

Documented artifact:
消息 ID：0x0702
消息体属性：0x40eb
协议版本：0x01
终端号：00000000017770641211
流水号：0x0072
消息体长度：0x00eb = 235

**Expected:** 07 02 40 eb 01 00 00 00 00 01 77 70 64 12 11 00 72
...
諸隸僧降吽諸陀摩隸僧缽薩願皤耨皤眾劫阿我皤慧阿亦皤我哆兜降嚤祗愍皤迦闍眾皤陀亦聞宣咤迦劫薩囉愍聞須皤塞迦皤諦亦劫亦皤闍願皤咤修闍薩嚤宣皤我菩菩皤迦聞諦婆亦聞皤阿薩所願如空如如囑皤囑

### analysis: 司机的身份（JT/T808 车载终端通信协议） (command 2)

打开流量包可以发现大量以 7e 开头、7e 结尾的 JT/T 808 帧 在 No.16 流量中，其中关键报文头 解析 0x0702 正好是驾驶员身份信息采集上报，消息体开头为 取出这 180 字节发现是 UTF-16BE。每两个字节对应一个汉字 完整取出来得到 用 "新约佛论禅 / 新佛曰" 解密，得到一串 Base64 连续 Base 解码得到 <REDACTED_FLAG>

Documented artifact:
01                  状态：IC 卡插入
20 06 27 09 48 56   时间：2020-06-27 09:48:56
00                  IC 卡读取成功
b4                  驾驶员姓名长度：0xb4 = 180 字节

**Expected:** 07 02 40 eb 01 00 00 00 00 01 77 70 64 12 11 00 72
...
諸隸僧降吽諸陀摩隸僧缽薩願皤耨皤眾劫阿我皤慧阿亦皤我哆兜降嚤祗愍皤迦闍眾皤陀亦聞宣咤迦劫薩囉愍聞須皤塞迦皤諦亦劫亦皤闍願皤咤修闍薩嚤宣皤我菩菩皤迦聞諦婆亦聞皤阿薩所願如空如如囑皤囑

### analysis: 司机的身份（JT/T808 车载终端通信协议） (command 3)

打开流量包可以发现大量以 7e 开头、7e 结尾的 JT/T 808 帧 在 No.16 流量中，其中关键报文头 解析 0x0702 正好是驾驶员身份信息采集上报，消息体开头为 取出这 180 字节发现是 UTF-16BE。每两个字节对应一个汉字 完整取出来得到 用 "新约佛论禅 / 新佛曰" 解密，得到一串 Base64 连续 Base 解码得到 <REDACTED_FLAG>

Documented artifact:
8a f8 -> 諸
96 b8 -> 隸
50 e7 -> 僧
96 4d -> 降
54 3d -> 吽

**Expected:** 07 02 40 eb 01 00 00 00 00 01 77 70 64 12 11 00 72
...
諸隸僧降吽諸陀摩隸僧缽薩願皤耨皤眾劫阿我皤慧阿亦皤我哆兜降嚤祗愍皤迦闍眾皤陀亦聞宣咤迦劫薩囉愍聞須皤塞迦皤諦亦劫亦皤闍願皤咤修闍薩嚤宣皤我菩菩皤迦聞諦婆亦聞皤阿薩所願如空如如囑皤囑

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-ics/JT T 808 协议.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-ics/JT%20T%20808%20协议.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
