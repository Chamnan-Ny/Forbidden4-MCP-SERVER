# 家目录里的秘密

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D50045EE4503FE8`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/cvhc/家目录里的秘密.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/cvhc/家目录里的秘密.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

FTP 协议非常简单，没有加密，密码也是明文传的。可以真的跑一下 rclone 然后抓包看看密码明文。 我本地有 rclone，把配置复制到 ~/.config/rclone/rclone.conf，然后 host 改成一个能连接的 FTP server： 然后一边用 tcpdump port ftp 抓包，另一边运行 rclone ls flag2:，观察抓到的 FTP 指令就行了：

## Concept

FTP 协议非常简单，没有加密，密码也是明文传的。可以真的跑一下 rclone 然后抓包看看密码明文。 我本地有 rclone，把配置复制到 ~/.config/rclone/rclone.conf，然后 host 改成一个能连接的 FTP server： 然后一边用 tcpdump port ftp 抓包，另一边运行 rclone ls flag2:，观察抓到的 FTP 指令就行了：

## Objective

Reproduce the documented solution for 家目录里的秘密 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Rclone 里的 flag

## Tools

tcpdump

## Phases

### flag_recovery: Rclone 里的 flag

FTP 协议非常简单，没有加密，密码也是明文传的。可以真的跑一下 rclone 然后抓包看看密码明文。 我本地有 rclone，把配置复制到 ~/.config/rclone/rclone.conf，然后 host 改成一个能连接的 FTP server： 然后一边用 tcpdump port ftp 抓包，另一边运行 rclone ls flag2:，观察抓到的 FTP 指令就行了：

Documented artifact:
12:17:16.920244 IP {target_ip}.33374 > home.ustc.edu.cn.ftp: Flags [P.], seq 12:65, ack 517, win 501, options [nop,nop,TS val 598774568 ecr 2375416912], length 53: FTP: PASS <REDACTED_FLAG>

**Expected:** [flag2]
type = ftp
host = home.ustc.edu.cn
user = user
pass = tqqTq4tmQRDZ0sT_leJr7-WtCiHVXSMrVN49dWELPH1uce-5DPiuDtjBUN3EI38zvewgN5JaZqAirNnLlsQ

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/cvhc/家目录里的秘密.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/cvhc/家目录里的秘密.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
