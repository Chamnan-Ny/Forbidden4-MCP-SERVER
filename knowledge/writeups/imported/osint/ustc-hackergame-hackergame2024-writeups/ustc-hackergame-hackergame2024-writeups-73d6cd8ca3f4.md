# PowerfulShell

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DAADD6EA430AB139`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/PowerfulShell/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/PowerfulShell/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：200 即使贝壳早已破碎，也请你成为 PowerfulShell 之王。 完整题目附件下载 题目核心逻辑预览（点击展开） flag 位于根目录 / 下。你可以通过 nc {target_ip} 12554 来连接题目，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

## Concept

题目分类：general 题目分值：200 即使贝壳早已破碎，也请你成为 PowerfulShell 之王。 完整题目附件下载 题目核心逻辑预览（点击展开） flag 位于根目录 / 下。你可以通过 nc {target_ip} 12554 来连接题目，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

## Objective

Reproduce the documented solution for PowerfulShell and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目描述
- TL;DR
- TL;DR (command 2)

## Tools

netcat

## Phases

### analysis: 题目描述

题目分类：general 题目分值：200 即使贝壳早已破碎，也请你成为 PowerfulShell 之王。 完整题目附件下载 题目核心逻辑预览（点击展开） flag 位于根目录 / 下。你可以通过 nc {target_ip} 12554 来连接题目，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

```bash
#!/bin/bash

FORBIDDEN_CHARS="'\";,.%^*?!@#%^&()> '
        if ! read input; then
            echo "EOF detected, exiting..."
            break
        fi
        if [[ $input =~ [$FORBIDDEN_CHARS] ]]; then
            echo "Not Powerful Enough :)"
            exit
        else
            eval $input
        fi
    done
}

PowerfulShell
```

### analysis: TL;DR

注意到 Dockerfile 中用户的家目录做了相当麻烦的处理，且家目录中包含了 8 个不同字符，参考 Bash 手册 Tilde Expansion 一章或礼貌询问 GPT 可得知： Bash also performs tilde expansion on words satisfying the conditions of variable assignments (see Shell Parameters) when they appear as arguments to simple commands. Bash does not do this, except for the declaration commands listed above, when in POSIX mode. ~ 会被扩展为 $HOME 变量即家目录，所以我们可以将 ~ 赋值给符合 bash 命名规则（[_|a-z|A-Z]*）的变量，从而任意使用这 8 个字符。bash 变量的命令规则可以通过继续询问 GPT 得知。/players 可以拼凑出很多常见命令比如 ls、ps，参考 Shell Par

```bash
_1=~
# $_1 == /players
_2=$-
# $_2 == hB
${_1:7:1}${_2: -2:1}
# sh
```

### analysis: TL;DR (command 2)

注意到 Dockerfile 中用户的家目录做了相当麻烦的处理，且家目录中包含了 8 个不同字符，参考 Bash 手册 Tilde Expansion 一章或礼貌询问 GPT 可得知： Bash also performs tilde expansion on words satisfying the conditions of variable assignments (see Shell Parameters) when they appear as arguments to simple commands. Bash does not do this, except for the declaration commands listed above, when in POSIX mode. ~ 会被扩展为 $HOME 变量即家目录，所以我们可以将 ~ 赋值给符合 bash 命名规则（[_|a-z|A-Z]*）的变量，从而任意使用这 8 个字符。bash 变量的命令规则可以通过继续询问 GPT 得知。/players 可以拼凑出很多常见命令比如 ls、ps，参考 Shell Par

```bash
string=01234567890abcdefgh
echo ${string: -7:2}
bc
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/PowerfulShell/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/PowerfulShell/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
