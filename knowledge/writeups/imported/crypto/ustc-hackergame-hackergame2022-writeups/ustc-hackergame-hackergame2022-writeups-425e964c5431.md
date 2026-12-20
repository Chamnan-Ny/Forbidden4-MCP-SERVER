# 量子藏宝图

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A536626534BA10DD`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/量子藏宝图/pdf/writeup.pdf
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/量子藏宝图/pdf/writeup.pdf
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类： math 题目分值： 300 相传， 伯恩斯坦 曾到访过一个叫做「坎瑞亚」的古国。游历期间，他发明了一种基于量子计算的密码算 法，这种算法可以利用量子计算机进行快速运算。然而，时光荏苒，时过境迁，这种算法竟遗失在了历 史长河里。这天，旅行者（你）在游历提瓦特大陆时，收到了一封神秘的匿名邮件。据邮件所说，旅行 者若是能够重新解密这一算法，便能获得一个名为

## Concept

题目分类： math 题目分值： 300 相传， 伯恩斯坦 曾到访过一个叫做「坎瑞亚」的古国。游历期间，他发明了一种基于量子计算的密码算 法，这种算法可以利用量子计算机进行快速运算。然而，时光荏苒，时过境迁，这种算法竟遗失在了历 史长河里。这天，旅行者（你）在游历提瓦特大陆时，收到了一封神秘的匿名邮件。据邮件所说，旅行 者若是能够重新解密这一算法，便能获得一个名为

## Objective

Reproduce the documented solution for 量子藏宝图 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- BB84
- ASCII

## Phases

### analysis: BB84

协议中充当 Alice 的角色。我们需要首先制备 “ 随机 ” 的基底和量子态。考虑到 Bob 有 1/2 的概率会选择错误的测量基，我们尽可能输入长度超过 的基底和量子态。 为了简单起见，我们制备全部量子态为 0 ，全部制备基底为 + 。 我们接收到来自 Bob 的随机测量基底为： 我们发现其中有 148 个 ''+' ，和我们的制备基底一致。对应的密钥保留，最终安全密钥是长度为 148 的 '0...' 字符串。

**Expected:** 1
+x+x++x+x+xxx++++xx++xxx+x++xxx+xx++x+++x+xx+xx++x+x++++xxxx++++++++xx++++xxx
xxx+++x+xx++xxxxxx+x+++x+++xx+x++x++xx++xxx+x++x+xxxxxxxx+x+x++x++x+++xx+x+xx
+++x+++xxx+x++x+xx+xxxx+++x+x+x+xxxxx+x+xxx++x++xxxxx++xxx+++xx++++x++xx+xx+x
xx+xxxx++xxx+x+x+x+xx+x+++++xx++++xxx++x+x+x+x+++x+x++xx+xx+x+x+x+x++

### analysis: ASCII

查表，得到 flag ： 注意， 对应了首个比特， 对应了末位比特。

**Expected:** 1
<REDACTED_FLAG>

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/量子藏宝图/pdf/writeup.pdf`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/量子藏宝图/pdf/writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
