# Make a wish

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1AF814A2083A9544`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/Make a wish/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/Make%20a%20wish/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：400 题目链接：http://{target_ip}:10046/?token=<REDACTED_SECRET> 在 NetHack 中，许愿（Wish）是珍贵而难得的机会——你可以有机会得到几乎想要的任何东西，比如优质的装备（blessed greased +3 gray dragon scale mail），或是救急的物资（horn of plenty）。而 flag 也不例外——事实上，这也是获得 flag 的唯一方式，完成游戏（ascension）也并不能获得 flag。不过很明显，不能“套娃”也不能作弊：你不能许愿得到一个许愿魔杖（wand of wishing），也不能许愿得到剧情物品，比如祈祷烛台（Candelabrum of Invocation）。 尽管机会稀少，能获得愿望的方式还是很多的。除了直接挥动（z）许愿魔杖和用其刻字（E）之外，摩擦（#rub）神灯（magic lamp）、喝（q）喷泉（{）里的水、坐（#sit）上王座（\）也有一定概率获得愿望。 随机生成地图是 NetHack 的主要难度之一。为了应对这一点，你买通了炎多的法师（Wizard of Yendor），并让他在你进入地牢时始终以 0 作为随机数种子，进而生成固定的地图——经过反复练习，在固定的地图中获得愿望总不是什么难事吧。然而，进入地牢的你却发现这里早已被 Hackergame 势力渗透：99.9% 的许愿会被 Hackergame 委员会否决。 你已经没空思考为什么事情会变成这样，无论是被炎多的法师摆了一道，还是 Hackergame 委员会过于狡猾，事实都无

## Concept

题目分类：general 题目分值：400 题目链接：http://{target_ip}:10046/?token=<REDACTED_SECRET> 在 NetHack 中，许愿（Wish）是珍贵而难得的机会——你可以有机会得到几乎想要的任何东西，比如优质的装备（blessed greased +3 gray dragon scale mail），或是救急的物资（horn of plenty）。而 flag 也不例外——事实上，这也是获得 flag 的唯一方式，完成游戏（ascension）也并不能获得 flag。不过很明显，不能“套娃”也不能作弊：你不能许愿得到一个许愿魔杖（wand of wishing），也不能许愿得到剧情物品，比如祈祷烛台（Candelabrum of Invocation）。 尽管机会稀少，能获得愿望的方式还是很多的。除了直接挥动（z）许愿魔杖和用其刻字（E）之外，摩擦（#rub）神灯（magic lamp）、喝（q）喷泉（{）里的水、坐（#sit）上王座（\）也有一定概率获得愿望。 随机生成地图是 NetHack 的主要难度之一。为了应对这一点，你买通了炎多的法师（Wizard of Yendor），并让他在你进入地牢时始终以 0 作为随机数种子，进而生成固定的地图——经过反复练习，在固定的地图中获得愿望总不是什么难事吧。然而，进入地牢的你却发现这里早已被 Hackergame 势力渗透：99.9% 的许愿会被 Hackergame 委员会否决。 你已经没空思考为什么事情会变成这样，无论是被炎多的法师摆了一道，还是 Hackergame 委员会过于狡猾，事实都无

## Objective

Reproduce the documented solution for Make a wish and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 找到喷泉
- 遍历随机数
- 尾声

## Tools

netcat, python, file, git

## Phases

### analysis: 找到喷泉

首先通过人工控制找到靠墙的喷泉。因为自动化非常重要，希望能在人进行游戏时”录制“按键序列。NetHack 是比较依赖终端环境的，所以直接输入输出重定向会使得 NetHack 拒绝启动。一个解决方案是 PTY（Pseudo TTY），Python 的 pty 库就足够了。这里不讲解原理，只给出还算能用的代码。 part2.py 会开始游戏并将结果记录在 keylog2.txt 中。结束之后用 Vim 等较好的编辑器可以查看按键序列。手动删除找到喷泉后退出的几个字符（后面脚本要用），得到到喷泉为止的序列。以下是一个例子，将这段代码复制进开始（未选角色时）的游戏，可以看到 @ 已经站在喷泉上了。默认角色选择生成的地图在第一次就有靠墙的喷泉，因此我们甚至不需要走出第一层就能完成题目。

Documented artifact:
-----
                ---                                     ....|       -----
                |.                      -----------     |...|       |...|
                 .                      -.........|   ##....|`####  ....|
                |.                      |.........|   # |...-#####  |.(.|
                 .                      |.........-#### |...|#   #  |...|
                                        |.........|     -----    ###|..........$|
 |...@..|        ------------
 --------

Hacker the Digger          St:11 Dx:9 Co:17 In:13 Wi:15 Ch:10  Lawful
Dlvl:1  $:0  HP:6(15) Pw:1(1) AC:9  Exp:1

**Expected:** y  jHHjHohHHkHHhhHhhHjjjohhhhhhHhHklKKkkkhHbhjjjhhjjhhhjhlh

### analysis: 遍历随机数

下一步比较困难。 最基本的想法是，反复运行 NetHack 并遍历撞墙次数，但这需要的遍历量大概是 150000，看似不大，但如果只是用 pty 和 NetHack 交互，当撞墙次数增大时，NetHack 的处理时间会线性增加。如果尝试一下，可以发现想在后期将每次尝试的时间压到 1 s 以下都是比较困难的，那么运行完整遍历需要一天以上。NetHack 是开源游戏，最好的方法是阅读并魔改代码，节省遍历的时间。 首先，可以让 NetHack 每次把生成的随机数输出到 stderr，这样走到喷泉上方时随机数的状态就可以知道。而喝喷泉的代码（src/fountain.c，drinkfountain()）中，产生水怪的随机数是 23。如果不仔细分析，能直接预测的就到此为止了，从水怪产生到许愿，需要消耗数量不确定的随机数（makemon()），这部分代码不易看懂。但至少，这个 23 是可以写个小程序“直接”解出的，也就是到了 NetHack 中，每次尝试至少会产生水怪，这就将搜索量降到了 1 / 30，约 5000。当然，你需要大致阅读随机数生成的代码。 对于交互，我们可以加一个命令行参数，表示撞

Documented artifact:
src/zap.c makewish()
src/fountain.c drinkfountain()
src/rnd.c RND()
src/hacklib.c setrandom()

### analysis: 尾声

不得不说我的脚本写得实在非常差，并且看了一遍无力重构，就只好直接放在这里了。如果要运行的话，各个文件头部的命令基本都要根据情况调整一下（只运行 part4.py 得到 flag 应该不需要太多更改）。如果运行中有任何哪怕很小的问题，欢迎提出 issue。 如果你看到这里那么疑问一定不少，我争取说明一下。 首先，如果你稍微写了本题自动化相关的内容，那透明的文件基本就白给了。那篇 write-up 说这里会讲如何抓取 VT100 控制序列，答案是请看 Python 官网 pty 的文档，或我的代码。至于原理，以及为什么需要把终端设置成 raw 模式才能正常游戏，留到之后有机会再仔细讲讲。 关于为什么喝喷泉，其实这不是一个太好的选择，因为生成水怪的过程我没分析出来。如果稍微研究一下游戏技巧，在前几层找到一个王座，或是干脆找到真的许愿魔杖。这二者的愿望流程应该比较直接，不涉及怪的产生与湮灭，进而随机数使用也非常可控，这样有可能只要“离线”遍历随机数，不需要反复运行游戏就可以得到愿望了。 关于撞墙，这个似乎没有其他显然的替代方法，因为任何游戏操作，即使是原地休息，都会引发大量随机数使用，比如周围

**Expected:** y  jHHjHohHHkHHhhbhbHjjohHHjjBHklKKyhyYHbBhhhj

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/Make a wish/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/Make%20a%20wish/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
