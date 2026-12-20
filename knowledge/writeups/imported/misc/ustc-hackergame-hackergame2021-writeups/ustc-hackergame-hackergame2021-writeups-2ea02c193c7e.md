# zxx

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8C6E06DB1E8E527`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/zxx/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/zxx/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

直接使用Mathpix Snipping Tool截图转文本(这个软件本来是用来将图片转LaTeX的，不过每个月只能用50次，希望能找个开源版本)，然后直接google“16进制转文本”。

## Concept

直接使用Mathpix Snipping Tool截图转文本(这个软件本来是用来将图片转LaTeX的，不过每个月只能用50次，希望能找个开源版本)，然后直接google“16进制转文本”。

## Objective

Reproduce the documented solution for zxx and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- FLAG 助力大红包
- 透明的文件

## Phases

### flag_recovery: FLAG 助力大红包

首先按照搭建网站的经验，直接在html里面看到hidden的文本框，修改文字即可修改前端。 然后按照提示，我需要知道后端是啥以及怎么伪造。那么知乎搜索“伪造IP地址 后端”找到如何向PHP伪造自己的ip？,于是找到某款Google extension(最后用的是X-Forwarded-For Header),好！这样我就可以手动伪造前后端了。 于是我就手动修改了10分钟，助力了大约100来位链接就过期了... 好家伙！看来这种提交可能需要点脚本来帮我点，毕竟我修改一次需要5-6秒，但是它还有10分钟。于是上网搜索到软件AutoHotKey ，学习第一个“脚本”的制作。(副产物：以后打LaTeX代码可以更快了) 不过就算是自动点击，修改一次也需要2秒多，中间的停止时间过短的话就会出现错误。在经过多次微调后(可能是20次左右吧)，终于成功提交了所有的IP地址(中间有251次，254次的，有点担心256次是不是0.999999998个Flag，中途还尝试修改JavaScript和本地时钟试图将时间延长) 代码如下： 中途的图如下：

Documented artifact:
#MaxThreadsPerHotkey 3
^j::  
#MaxThreadsPerHotkey 1
if KeepWinZRunning  
{
    KeepWinZRunning := false  
    return  
}
KeepWinZRunning := true
rand := 0
Loop
{
    MyNumber :=  rand . ".233.233.233"
    Click, 1751 91 1
    Sleep, 120
    Click, 74 74 2
    Sleep, 50	
    Send, %MyNumber%
    Sleep, 70	
    Click, 429 346 2
    Sleep, 80
    Send, %MyNumber%
    Sleep, 40
    Click, 587 747 1
    ;Click, 1073 31 1
    Send ^{Click 387 437 1}
    Sleep, 60	
    rand += 1
    if not KeepWinZRunning  
        break  
}
KeepWinZRunning := false  
return

### analysis: 透明的文件

一看是每个变量五个数据(并且后三个数据“光滑”变化)，猜后三个数据是颜色，前两个数据是坐标，于是用正则表达式 修改之后在Mathematica中把图画出来： 观察图片无解，明明所有的变量都用上了呀，难道是表示啥频谱信息？遂放弃。

Documented artifact:
.{0,100}(?=;\d{0,3};\d{0,3}m\n);(\d{0,3});(\d{0,3})m\n

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/zxx/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/zxx/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
