---
id: challenge-knock-knock-a7b37a
name: Knock Knock (6f89b9)
description: 由于流量包较大，所以我们先对流量包的数据进行初步提取和研判 通过 文件 -> 导出对象 功能，我们可以先对流量中传输过的文件进行初步分析，在 FTP 协议中找到以下文件 然后查看文件内容 !/bin/bash
category: forensics
triggers: [knock knock, network_forensics, ctf 11, knock]
tools: [curl, wget, python, binwalk, wireshark, tshark, tcpdump, sherlock]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-38c15884e7fe
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Knock Knock

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-38c15884e7fe.json` (`TECH-918A3333AB73F095`)
**Source validation:** `imported`

## When to use

- Knock Knock
- network_forensics
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: 通过上面得到的信息，可以初步判断数据库主机的 ip 地址是 `{target_ip}`，并且请求的主机为 `{target_ip}`，这个请求的主机可以确定为攻击者的 ip 地址 ## Task 1 > 攻击者在枚举阶段发现了哪些端口是开放的？ 根据 tcp 协议所规定的端口相应的策略，可以通过检查 `SYN` 和 `ACK` 的响应值，来判断端口是否开放 对应的筛选器表达式为

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: 但是发现数据量过大，于是可以检查上面发现的数据库主机的 ip 对应的筛选器表达式为

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** 同时由于后期进行了其他会话，所以在 wireshark 中确认一下端口扫描发生的大致时间点，然后做进一步细分

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** 由于存在大量重复数据，所以直接使用 tshark + sort + uniq + sed 进行处理

### 6. Documented command 6

Run the documented command 6 and inspect its output.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
