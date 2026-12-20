---
id: challenge-litter-ca0019
name: Litter
description: 一眼看去，在这次攻击中，哪种协议似乎是可疑的？ 在流量的后半段，发生了大量的 DNS 请求，这个与正常环境的 DNS 请求相比，存在很大的问题 DNS
category: crypto
triggers: [litter, general, ctf 11]
tools: [python, wireshark, tshark, sherlock]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-748ad3cd2dbe
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Litter

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-748ad3cd2dbe.json` (`TECH-F8720DD70219E3AB`)
**Source validation:** `imported`

## When to use

- Litter
- general
- CTF 11

## Steps

### 1. Task 1

一眼看去，在这次攻击中，哪种协议似乎是可疑的？ 在流量的后半段，发生了大量的 DNS 请求，这个与正常环境的 DNS 请求相比，存在很大的问题 DNS Documented artifact: ## Task 2 > 我们的主机和另一个主机之间有大量的流量，可疑主机的 IP 地址是什么？ 使用 ` 统计 ` - ` 会话 `，在 ipv4，使用分组大小进行筛选，数量最大的即为目标对象

**Expected:** hex 解码后即可得到答案 ... 解码得到 ... 解码后得到 ... 继续往下追踪的话，会发现其中没有任何文件 ... 解码后得到

### 2. Task 1 (command 2)

一眼看去，在这次攻击中，哪种协议似乎是可疑的？ 在流量的后半段，发生了大量的 DNS 请求，这个与正常环境的 DNS 请求相比，存在很大的问题 DNS Documented artifact: ## Task 3 > 攻击者发送给客户端的第一个命令是什么？ :::note 接下来使用筛选器 `ip.src=={target_ip} || ip.dst=={target_ip}` 导出特定分组为新的 pcap 文件进行分析 ::: 对 DNS 请求的数据进行提取

**Expected:** hex 解码后即可得到答案 ... 解码得到 ... 解码后得到 ... 继续往下追踪的话，会发现其中没有任何文件 ... 解码后得到

### 3. Task 1 (command 3)

一眼看去，在这次攻击中，哪种协议似乎是可疑的？ 在流量的后半段，发生了大量的 DNS 请求，这个与正常环境的 DNS 请求相比，存在很大的问题 DNS Documented artifact: ## Task 4 > 攻击者使用的 DNS 隧道工具版本是多少？ 继续对受害者的返回数据进行解码研判，发现以下 DNS 请求数据

**Expected:** hex 解码后即可得到答案 ... 解码得到 ... 解码后得到 ... 继续往下追踪的话，会发现其中没有任何文件 ... 解码后得到

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
