# Litter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8720DD70219E3AB`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/Litter/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Litter/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

一眼看去，在这次攻击中，哪种协议似乎是可疑的？ 在流量的后半段，发生了大量的 DNS 请求，这个与正常环境的 DNS 请求相比，存在很大的问题 DNS

## Concept

一眼看去，在这次攻击中，哪种协议似乎是可疑的？ 在流量的后半段，发生了大量的 DNS 请求，这个与正常环境的 DNS 请求相比，存在很大的问题 DNS

## Objective

Reproduce the documented solution for Litter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1
- Task 1 (command 2)
- Task 1 (command 3)

## Tools

python, wireshark, tshark, sherlock

## Phases

### analysis: Task 1

一眼看去，在这次攻击中，哪种协议似乎是可疑的？ 在流量的后半段，发生了大量的 DNS 请求，这个与正常环境的 DNS 请求相比，存在很大的问题 DNS

Documented artifact:
## Task 2

> 我们的主机和另一个主机之间有大量的流量，可疑主机的 IP 地址是什么？

使用 ` 统计 ` - ` 会话 `，在 ipv4，使用分组大小进行筛选，数量最大的即为目标对象

**Expected:** hex 解码后即可得到答案
...
解码得到
...
解码后得到
...
继续往下追踪的话，会发现其中没有任何文件
...
解码后得到

### analysis: Task 1 (command 2)

一眼看去，在这次攻击中，哪种协议似乎是可疑的？ 在流量的后半段，发生了大量的 DNS 请求，这个与正常环境的 DNS 请求相比，存在很大的问题 DNS

Documented artifact:
## Task 3

> 攻击者发送给客户端的第一个命令是什么？

:::note

接下来使用筛选器 `ip.src=={target_ip} || ip.dst=={target_ip}` 导出特定分组为新的 pcap 文件进行分析

:::

对 DNS 请求的数据进行提取

**Expected:** hex 解码后即可得到答案
...
解码得到
...
解码后得到
...
继续往下追踪的话，会发现其中没有任何文件
...
解码后得到

### analysis: Task 1 (command 3)

一眼看去，在这次攻击中，哪种协议似乎是可疑的？ 在流量的后半段，发生了大量的 DNS 请求，这个与正常环境的 DNS 请求相比，存在很大的问题 DNS

Documented artifact:
## Task 4

> 攻击者使用的 DNS 隧道工具版本是多少？

继续对受害者的返回数据进行解码研判，发现以下 DNS 请求数据

**Expected:** hex 解码后即可得到答案
...
解码得到
...
解码后得到
...
继续往下追踪的话，会发现其中没有任何文件
...
解码后得到

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/Litter/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Litter/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
