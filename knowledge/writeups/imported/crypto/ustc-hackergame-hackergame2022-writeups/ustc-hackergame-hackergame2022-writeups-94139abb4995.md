# https://github.com/rclone/rclone/blob/v1.60.0/fs/config/obscure/obscure.go

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B46C7EDD179514B2`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/GalaxySnail/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/GalaxySnail/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

今年的题目体感上要更友好一些，比如猫咪问答、旅行照片都设置了难度梯度，整体题目的难度梯度设计也更均匀一些，感觉很不错（ 今年是我第三次参加 hacker game，在去年时间分配不合理的教训之后，今年我专门关注了题目的时间分配，加上发挥得也比较好，有幸做到了 4900 分、第 49 名，尤其是做出来了一些以前想都不敢想的题目，还挺有成就感的。

## Concept

今年的题目体感上要更友好一些，比如猫咪问答、旅行照片都设置了难度梯度，整体题目的难度梯度设计也更均匀一些，感觉很不错（ 今年是我第三次参加 hacker game，在去年时间分配不合理的教训之后，今年我专门关注了题目的时间分配，加上发挥得也比较好，有幸做到了 4900 分、第 49 名，尤其是做出来了一些以前想都不敢想的题目，还挺有成就感的。

## Objective

Reproduce the documented solution for https://github.com/rclone/rclone/blob/v1.60.0/fs/config/obscure/obscure.go and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 第1题：签到
- VS Code 里的 flag

## Tools

netcat, python, gdb, file, x64dbg, strace, git, docker, frida, pycryptodome

## Phases

### analysis: 第1题：签到

随便画几下，点击提交，发现年份是直接通过 URL 上的 param 来传递的，于是把链接改成： 即可。

Documented artifact:
http://{target_ip}:12022/?result=2022

### flag_recovery: VS Code 里的 flag

解压开文件后，用 grep 类工具搜索即可。官方题解中举了 grep 和 ripgrep 的例子，不过我更习惯使用 the silver searcher ag： $ ag -i --hidden '<REDACTED_FLAG>' from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

Documented artifact:
`-i` 表示不区分大小写，`--hidden` 表示搜索隐藏文件（否则默认会忽略点开头的文件和目录）。

### Rclone 里的 flag

这里和 rclone 有关的文件不多，很容易就能找到在 `user/.config/rclone/rclone.conf` 里存放着密码，不过很明显这个是经过加密的。于是在 GitHub 上的 rclone 源码仓库里搜索 `password`，不难找到 `cmd/obscure/obscure.go` 里包含了混淆和解混淆逻辑的命令行接口，而从 `import` 看出加密和解密的逻辑是在 [`fs/config/obscure.go`](https://github.com/rclone/rclone/blob/v1.60.0/fs/config/obscure/obscure.go) 当中实现的。

因为不熟悉 golang，我不打算修改Go语言代码并编译，而是阅读它的算法然后在 python 中实现。可以看出这里使用的是256位密钥的 AES-256 加密，在此前我对密码学也是零基础，不过往年就听说在 [CTF wiki](https://ctf-wiki.org/crypto/blockcipher/introduction/) 上有不错的资料，就去读了读。

补了一点基础知识后，看到这里使用的分组模式是 CTR 模式，于是就可以开写代码了。我用的是 python 生态中一个比较有名的密码学库 [cryptography](https://github.com/pyca/cryptography)，代码如下：

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/GalaxySnail/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/GalaxySnail/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
