# 喜欢做签到的 CTFer 你们好呀

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B6C7EBE163BE01E`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/喜欢做签到的 CTFer 你们好呀/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/喜欢做签到的%20CTFer%20你们好呀/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：web 题目分值：Checkin Again（50）+ Checkin Again & Again（50） 喜欢做签到的 CTFer 你们好呀，我是一道更典型的 checkin：有两个 flag 就藏在中国科学技术大学校内 CTF 战队的招新主页里！

## Concept

题目分类：web 题目分值：Checkin Again（50）+ Checkin Again & Again（50） 喜欢做签到的 CTFer 你们好呀，我是一道更典型的 checkin：有两个 flag 就藏在中国科学技术大学校内 CTF 战队的招新主页里！

## Objective

Reproduce the documented solution for 喜欢做签到的 CTFer 你们好呀 and recover the flag.

## Prerequisites

- 1. you must come from USTC; 2. you must be interested in security!

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法 1
- 解法 2
- 解法 2 (command 2)

## Tools

python

## Phases

### analysis: 解法 1

使用 Opt + Cmd + I 打开开发者工具，在 Sources 板块中可以找到页面的 js 源码，可以注意到如下代码： 可以使用 base64 解码得到两个 flag：

```javascript
// ...

return t.abrupt("return", "".concat(atob("ZmxhZ3swa18xNzVfYV9oMWRkM25fczNjM3J0X2YxNGdfX19wbGVhc2Vfam9pbl91c191c3RjX25lYnVsYV9hbkRfdHdvX21hSm9yX3JlcXVpcmVtZW50c19hUmVfc2hvd25fc29tZXdoZXJlX2Vsc2V9")));

// ...

return t.abrupt("return", "PWD=<REDACTED_SECRET>".concat(atob("RkxBRz1mbGFne2FjdHVhbGx5X3RoZXJlc19hbm90aGVyX2ZsYWdfaGVyZV90cllfdG9fZjFuRF8xdF95MHVyc2VsZl9fX2pvaW5fdXNfdXN0Y19uZWJ1bGF9"), "\nREQUIREMENTS=1. you must come from USTC; 2. you must be interested in security!\n"));
```

**Expected:** [ins] In [1]: import base64

[ins] In [2]: base64.b64decode(b"ZmxhZ3swa18xNzVfYV9oMWRkM25fczNjM3J0X2YxNGdfX19wbGVhc2Vfam9pbl91c191c3RjX25lYnVsYV9hbkRfdHdvX21hSm9yX3JlcXVpcmVtZW50c19hUmVfc2hvd25fc29tZXdoZ
         ...: XJlX2Vsc2V9")
Out[2]: b'<REDACTED_FLAG>'

[ins] In [3]: base64.b64decode(b"RkxBRz1mbGFne2FjdHVhbGx5X3RoZXJlc19hbm90aGVyX2ZsYWdfaGVyZV90cllfdG9fZjFuRF8xdF95MHVyc2VsZl9fX2pvaW5fdXNfdXN0Y19uZWJ1bGF9")
Out[3]: b'FLAG=<REDACTED_FLAG>'

### analysis: 解法 2

进入主页可以发现网站模拟了一个 Linux 终端，输入 help 指令可以列出所有命令，使用 [TAB] 键可以触发自动补全。 依次尝试 help 中列出的指令，可以发现列环境变量的命令 env 会输出第一个 flag： 接下来 ~~可以尝试 sudo 命令，可以获得系统管理员权限~~ 可以尝试 ls 命令列出当前目录，默认情况下 ls 不会输出以 . 开头的隐藏文件。使用 -a 参数可以列出当前目录下的所有文件，发现 .flag，于是可以用 cat 命令查看文件内容：

```bash
ctfer@ustc-nebula:$ ~ env
PWD=<REDACTED_SECRET>
ARCH=loong-arch
NAME=Nebula-Dedicated-High-Performance-Workstation
OS=NixOS❄️
FLAG=<REDACTED_FLAG>
REQUIREMENTS=1. you must come from USTC; 2. you must be interested in security!
```

### analysis: 解法 2 (command 2)

进入主页可以发现网站模拟了一个 Linux 终端，输入 help 指令可以列出所有命令，使用 [TAB] 键可以触发自动补全。 依次尝试 help 中列出的指令，可以发现列环境变量的命令 env 会输出第一个 flag： 接下来 ~~可以尝试 sudo 命令，可以获得系统管理员权限~~ 可以尝试 ls 命令列出当前目录，默认情况下 ls 不会输出以 . 开头的隐藏文件。使用 -a 参数可以列出当前目录下的所有文件，发现 .flag，于是可以用 cat 命令查看文件内容：

```bash
ctfer@ustc-nebula:$ ~ ls -al
.flag
.oh-you-found-it/
Awards
Members
Welcome-to-USTC-Nebula-s-Homepage/
and-We-are-Waiting-for-U/

ctfer@ustc-nebula:$ ~ cat .flag
<REDACTED_FLAG>
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/喜欢做签到的 CTFer 你们好呀/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/喜欢做签到的%20CTFer%20你们好呀/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
