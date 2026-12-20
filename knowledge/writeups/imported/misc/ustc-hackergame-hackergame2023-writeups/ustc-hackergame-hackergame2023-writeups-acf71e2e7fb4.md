# meow exam

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F7A925EE7925ACB`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/yezhiyi9670/meow-exam/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/meow-exam/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

前两个问题的答案是非负整数。 西区图书馆是一个比较高的楼，但也不是太高，楼层数绝对不会超过 25。因此第一题经过简单枚举即可获得答案 12。 根据对物理常量的经验，第二题的答案也很难超过 120，同样采用枚举获得答案，为 23。

## Concept

前两个问题的答案是非负整数。 西区图书馆是一个比较高的楼，但也不是太高，楼层数绝对不会超过 25。因此第一题经过简单枚举即可获得答案 12。 根据对物理常量的经验，第二题的答案也很难超过 120，同样采用枚举获得答案，为 23。

## Objective

Reproduce the documented solution for meow exam and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 启用 TCP BBR 的内核编译选项

## Tools

python

## Phases

### analysis: 启用 TCP BBR 的内核编译选项

在网上搜索 Linux TCP BBR，很难找到答案。许多搜索结果都是指出在 Linux 发行版中如何启用 TCP BBR，而不是编译时如何启用。即使加入“内核 编译”关键词似乎也无济于事。 这种情况并非无解。一个非常可靠的方法是，直接前往 GitHub 搜索找到 Linux 内核源代码。在代码仓库内搜索“TCP BBR”，可以找到 net/ipv4/Makefile 文件内的线索： 这里的 CONFIG_TCP_CONG_BBR 就很可能是答案了。提交验证，确实是。

Documented artifact:
obj-$(CONFIG_INET_TCP_DIAG) += tcp_diag.o
obj-$(CONFIG_INET_UDP_DIAG) += udp_diag.o
obj-$(CONFIG_INET_RAW_DIAG) += raw_diag.o
obj-$(CONFIG_TCP_CONG_BBR) += tcp_bbr.o
obj-$(CONFIG_TCP_CONG_BIC) += tcp_bic.o
obj-$(CONFIG_TCP_CONG_CDG) += tcp_cdg.o
obj-$(CONFIG_TCP_CONG_CUBIC) += tcp_cubic.o

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/yezhiyi9670/meow-exam/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/meow-exam/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
