# MoeCTF 2026 SandBox Official Write Up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E72AE714A440B3F0`
> Repository: XDSEC/MoeCTF_2026
> Original path: official_writeups/misc/Writeup.md
> Source: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/official_writeups/misc/Writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** MoeCTF 2026
**Difficulty:** 

## Description

MISC入门指北 Tomato ez_BASE ez_LSB 星走路的旅程-level1 空白文档 Can_you_find_it? Pixel_Art Polyglot ez_BASE_revenge 一线生机 你会git吗？ 半部电台 星走路的旅程-level2 西复问答 霜雪千年 Wedge in the Wire ez_keyboard 一部电台 命运从未公平 星走路的黑历史 胡言乱语 kirakira 基米文件 星走路的旅程-level3 魔理沙偷走了重要的东西

## Concept

MISC入门指北 Tomato ez_BASE ez_LSB 星走路的旅程-level1 空白文档 Can_you_find_it? Pixel_Art Polyglot ez_BASE_revenge 一线生机 你会git吗？ 半部电台 星走路的旅程-level2 西复问答 霜雪千年 Wedge in the Wire ez_keyboard 一部电台 命运从未公平 星走路的黑历史 胡言乱语 kirakira 基米文件 星走路的旅程-level3 魔理沙偷走了重要的东西

## Objective

Reproduce the documented solution for MoeCTF 2026 SandBox Official Write Up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Explain

## Tools

python, file, binwalk, zsteg, wireshark, tshark, cyberchef, git, docker

## Phases

### analysis: Explain

如题目名所说，这是一个polyglot，我们需要做的是确认有什么语言，并且对应进行运行 首先含有 perl 和 ruby ，这二者可以通过shebang看出来 bash比较显然，echo命令摆在那里 python也能从exex和chr函数看出来 awk可以从BEGIN紧接着花括号看出 再之后，我们能看出，文件中间有一大段留白，我们xxd一手，发现不止空格还存在着tab制表符，那么可以看出，文件还加入了whitespace 然后就是注释，#| |#是scheme的注释特征，我们这就找到了七种语言，分别运行我们得到了下面的结果，其中需要注意的是perl需要通过 perl -x 进行运行，用于跳过前文，直到遇到 perl 的 shebang 才开始执行 得到的输出，我们需要从上往下，从左往右读，即可得到正确flag 这里稍微解释一下Whitespace只给了一个链接的原因 对于源码的解析，由于没有特别合适的工具，大多会在遇到三个换行——停机指令后继续解析，导致不能运行，所以我们用Try It Online进行运行，能直接在命令行也不是不可以，我们采取如下指令 简短解释一下指令含义 1. ws

```bash
tr -cd ' \t\n' < polyglot.txt | sed '/^$/{n;/^$/q}' | wsc /dev/stdin
```

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `XDSEC/MoeCTF_2026`
- Path: `official_writeups/misc/Writeup.md`
- Commit: `2142bcfa264b78022aeb44c6eb187a6e2956c071`
- URL: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/official_writeups/misc/Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
