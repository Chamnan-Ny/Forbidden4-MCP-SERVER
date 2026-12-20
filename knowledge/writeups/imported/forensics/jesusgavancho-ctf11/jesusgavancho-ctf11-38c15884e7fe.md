# Knock Knock

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-918A3333AB73F095`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/Knock-Knock/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Knock-Knock/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CTF 11
**Difficulty:** 

## Description

由于流量包较大，所以我们先对流量包的数据进行初步提取和研判 通过 文件 -> 导出对象 功能，我们可以先对流量中传输过的文件进行初步分析，在 FTP 协议中找到以下文件 然后查看文件内容 !/bin/bash

## Concept

由于流量包较大，所以我们先对流量包的数据进行初步提取和研判 通过 文件 -> 导出对象 功能，我们可以先对流量中传输过的文件进行初步分析，在 FTP 协议中找到以下文件 然后查看文件内容 !/bin/bash

## Objective

Reproduce the documented solution for Knock Knock and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

curl, wget, python, binwalk, wireshark, tshark, tcpdump, sherlock

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
通过上面得到的信息，可以初步判断数据库主机的 ip 地址是 `{target_ip}`，并且请求的主机为 `{target_ip}`，这个请求的主机可以确定为攻击者的 ip 地址

## Task 1

> 攻击者在枚举阶段发现了哪些端口是开放的？

根据 tcp 协议所规定的端口相应的策略，可以通过检查 `SYN` 和 `ACK` 的响应值，来判断端口是否开放

对应的筛选器表达式为

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:

但是发现数据量过大，于是可以检查上面发现的数据库主机的 ip

对应的筛选器表达式为

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** 同时由于后期进行了其他会话，所以在 wireshark 中确认一下端口扫描发生的大致时间点，然后做进一步细分

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** 由于存在大量重复数据，所以直接使用 tshark + sort + uniq + sed 进行处理

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/Knock-Knock/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Knock-Knock/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
