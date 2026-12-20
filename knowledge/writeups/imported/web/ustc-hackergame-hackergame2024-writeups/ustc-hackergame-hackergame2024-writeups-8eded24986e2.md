# ThrRip's Hackergame 2024 Write-ups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8F42AAB366D9F396`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/ThrRip/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/ThrRip/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

第一次打 CTF，也是第一次玩 Hackergame。不是学计算机的，不是理科生，也不是工科生，所以有技术含量的题目就全部跳过了💦（也就是为什么只写了「无法获得的秘密」的题解）。题目最终完成度如下：

## Concept

第一次打 CTF，也是第一次玩 Hackergame。不是学计算机的，不是理科生，也不是工科生，所以有技术含量的题目就全部跳过了💦（也就是为什么只写了「无法获得的秘密」的题解）。题目最终完成度如下：

## Objective

Reproduce the documented solution for ThrRip's Hackergame 2024 Write-ups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 发送端
- 发送端 (command 2)
- 发送端 (command 3)

## Tools

netcat

## Phases

### analysis: 发送端

首先在新标签页中打开 VNC 控制台，然后把远端主机的屏幕分辨率调整为 1920x1200，以获得最多的有效像素。 打开终端。可以用 Ctrl+- 缩小字符以进一步提高数据密度。用以下命令确认终端的行列数量。 找到小于 $(tput cols) 的最大的 8 的倍数，作为数据显示区域的宽。用 $(($(tput lines) - 1)) 作为数据显示区域的高（留一行用于显示当前传输的块的编号）。把这两个数填入 encode.sh 中的 _vw 和 _vh 变量，然后运行。当然也可以不保存为脚本文件，直接输入每一行命令并运行。 其中，用 split 把 secret 分成文件名为 secret.000、secret.001、……的块。 然后用 basenc 把每块转为用 0 和 1 表示的二进制位，用 sed 把 0 替换为空格，把 1 替换为 █，转换后保存为 secret.000.txt、secret.001.txt 等文件。 使用 send.sh 在一个绝对的时间点开始发送（显示），并按设置的固定间隔切换到下一块。在接收端也使用同样的设置，就可以实时发送和接收。

```bash
tput cols
tput lines
```

**Expected:** # The second in the current minute to start
_s=$1
# Interval (seconds) between chunks
_i=$2

[ $_s -gt $((10#$(date +%S))) ] && sleep $(($_s - $((10#$(date +%S))) - 1)).$((1000 - 10#$(date +%N | head -c 3)))

for c in secret.*.txt; do clear; cat $c; echo -n $c; sleep $_i; done

### analysis: 发送端 (command 2)

首先在新标签页中打开 VNC 控制台，然后把远端主机的屏幕分辨率调整为 1920x1200，以获得最多的有效像素。 打开终端。可以用 Ctrl+- 缩小字符以进一步提高数据密度。用以下命令确认终端的行列数量。 找到小于 $(tput cols) 的最大的 8 的倍数，作为数据显示区域的宽。用 $(($(tput lines) - 1)) 作为数据显示区域的高（留一行用于显示当前传输的块的编号）。把这两个数填入 encode.sh 中的 _vw 和 _vh 变量，然后运行。当然也可以不保存为脚本文件，直接输入每一行命令并运行。 其中，用 split 把 secret 分成文件名为 secret.000、secret.001、……的块。 然后用 basenc 把每块转为用 0 和 1 表示的二进制位，用 sed 把 0 替换为空格，把 1 替换为 █，转换后保存为 secret.000.txt、secret.001.txt 等文件。 使用 send.sh 在一个绝对的时间点开始发送（显示），并按设置的固定间隔切换到下一块。在接收端也使用同样的设置，就可以实时发送和接收。

```bash
split -a 3 -b $(($_vw * $_vh / 8)) -d secret secret.
```

**Expected:** # The second in the current minute to start
_s=$1
# Interval (seconds) between chunks
_i=$2

[ $_s -gt $((10#$(date +%S))) ] && sleep $(($_s - $((10#$(date +%S))) - 1)).$((1000 - 10#$(date +%N | head -c 3)))

for c in secret.*.txt; do clear; cat $c; echo -n $c; sleep $_i; done

### analysis: 发送端 (command 3)

首先在新标签页中打开 VNC 控制台，然后把远端主机的屏幕分辨率调整为 1920x1200，以获得最多的有效像素。 打开终端。可以用 Ctrl+- 缩小字符以进一步提高数据密度。用以下命令确认终端的行列数量。 找到小于 $(tput cols) 的最大的 8 的倍数，作为数据显示区域的宽。用 $(($(tput lines) - 1)) 作为数据显示区域的高（留一行用于显示当前传输的块的编号）。把这两个数填入 encode.sh 中的 _vw 和 _vh 变量，然后运行。当然也可以不保存为脚本文件，直接输入每一行命令并运行。 其中，用 split 把 secret 分成文件名为 secret.000、secret.001、……的块。 然后用 basenc 把每块转为用 0 和 1 表示的二进制位，用 sed 把 0 替换为空格，把 1 替换为 █，转换后保存为 secret.000.txt、secret.001.txt 等文件。 使用 send.sh 在一个绝对的时间点开始发送（显示），并按设置的固定间隔切换到下一块。在接收端也使用同样的设置，就可以实时发送和接收。

```bash
for c in secret.*; do basenc --base2msbf -w $_vw $c | sed -E 's/0/ /g; s/1/█/g' > $c.txt; done
```

**Expected:** # The second in the current minute to start
_s=$1
# Interval (seconds) between chunks
_i=$2

[ $_s -gt $((10#$(date +%S))) ] && sleep $(($_s - $((10#$(date +%S))) - 1)).$((1000 - 10#$(date +%N | head -c 3)))

for c in secret.*.txt; do clear; cat $c; echo -n $c; sleep $_i; done

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/ThrRip/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/ThrRip/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
