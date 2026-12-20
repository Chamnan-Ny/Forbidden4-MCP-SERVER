# Jackeyzzz12138

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8B6CAAB09A143F32`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Jackeyzzz12138/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jackeyzzz12138/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

My blog 当前分数：1500， 总排名：416 / 2460 AI：0 ， binary：0 ， general：850 ， math：0 ， web：650 有点进步，但进步不大hh 今年没有太多的时间打比赛了，但是确实感兴趣，还是抽了点时间做了一下，再加上刚刚结束了一段旅程，所以今天把WP补一下，也分享一下自己在做题时候的一些奇技淫巧。

## Concept

My blog 当前分数：1500， 总排名：416 / 2460 AI：0 ， binary：0 ， general：850 ， math：0 ， web：650 有点进步，但进步不大hh 今年没有太多的时间打比赛了，但是确实感兴趣，还是抽了点时间做了一下，再加上刚刚结束了一段旅程，所以今天把WP补一下，也分享一下自己在做题时候的一些奇技淫巧。

## Objective

Reproduce the documented solution for Jackeyzzz12138 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 签到
- 比大小王
- 比大小王 (command 2)

## Tools

burpsuite, python

## Phases

### analysis: 签到

进入题目，感受到一股浓烈的沙威玛+suno味儿。这个完全不像是60秒就完成的任务嘛，等他失败看会怎么样。果然，link中有

Documented artifact:
http://xxx.xx.xx.xxx:12024/?pass=false

### analysis: 比大小王

感觉和去年的点击flag撤回那道题很像，所以我感觉思路还是写JS，然后在console执行。 在Claude的帮助下写了几个自动化点击的脚本，发现无论如何都比小孩哥慢。(看了官方题解，原来是限制了输入频率，可以直接修改setTimeout的时间) 我当时的思路是，用模拟键盘输入可能更快？它post里的state.Input和state.stopUpdate进行修改后可能可以解除一些输入限制？结果确实速度变快了，而且得到了flag，原因可能也是这样？希望有个有缘人来进行探讨。 function simulateKeyPress(key) { const event = new KeyboardEvent('keydown', { key: key, code: key, charCode: key.charCodeAt(0), keyCode: key.charCodeAt(0), which: key.charCodeAt(0), bubbles: true, cancelable: true }); document.dispatchEvent(event); } var count

Documented artifact:
### 旅行照片4.0

写在前面：随着移动互联网的发展，很多常用的移动软件也拥有了非常丰富的地理位置数据，解题中用到了一些相关的app请看具体题解。

#### 1-2

把图片放到百度去搜索可以很容易得到具体的位置。  

ACG相关内容很容易link到哔哩哔哩，于是你会顺藤摸瓜找到科大ACG的官方运营账号，翻看他的动态。  

#### 3-4
第一张图，放在搜索引擎搜图大概率得不到什么有价值的信息，但你可以在右下角的垃圾桶上看到 `六安xx`，好的已经确定城市了。可以在**小红书**直接搜索六安公园相关的内容就行了，也可以通过路上的彩色线条来缩小范围。

第二张图，放在搜索引擎中可以搜到一个大致的内容，大概在三峡的一个景观，但是不知道具体在那个景点，而且这个石头好像叫截流石。小红书上继续深入查询，我看到的好像是一个大叔发的视频，知道了这个景点名字。

#### 5-6
首先通过题目可以得知关键信息“四编组动车”, Google it, 可以发现一个[link](https://www.china-emu.cn/EN/Trains/Model/Detail-26012-201-S.html),很清楚的标出了这个第六题的答案。

解答第五题之前你需要先知道这个列车也叫做怀密号，还有它的行驶路线（用互联网搜索），从图中可以看出密集的铁轨大概率就是车站，那么就通过卫星地图对每个站点进行搜索，比对就行了。
> 车站附近的医院也没那么多，或许试错成本也不太高？

### PaoluGPT
> 使用工具：Hackbar

**basic**  (鸣谢Hello-ctf，探姬老师)
  

下载题目源码后发现，其实是一道SQL注入题，而且用的还是SQLite（有些数据库有自己的语言写法）。所以两个flag应该可以一起得到。  
从题目得知flag应该有两个且就在聊天记录中，随机点进一个聊天记录可以看到url此时是这种类型

**Expected:** 联想到源代码中的
...
利用单引号的闭合可以很快构造一些SQL语句来利用，譬如
...
上面的是一种常规思路吧，其实题目源代码很多都有不需要通过注入得到，那么接下来一把梭。

### analysis: 比大小王 (command 2)

感觉和去年的点击flag撤回那道题很像，所以我感觉思路还是写JS，然后在console执行。 在Claude的帮助下写了几个自动化点击的脚本，发现无论如何都比小孩哥慢。(看了官方题解，原来是限制了输入频率，可以直接修改setTimeout的时间) 我当时的思路是，用模拟键盘输入可能更快？它post里的state.Input和state.stopUpdate进行修改后可能可以解除一些输入限制？结果确实速度变快了，而且得到了flag，原因可能也是这样？希望有个有缘人来进行探讨。 function simulateKeyPress(key) { const event = new KeyboardEvent('keydown', { key: key, code: key, charCode: key.charCodeAt(0), keyCode: key.charCodeAt(0), which: key.charCodeAt(0), bubbles: true, cancelable: true }); document.dispatchEvent(event); } var count

Documented artifact:
从messages中取出contents列的所有内容，这时你的浏览器应该回了很多内容，这时ctrl+f寻找吧。

## 后记
如有错误，欢迎指正，也欢迎探讨各种Geek things。

**Expected:** 联想到源代码中的
...
利用单引号的闭合可以很快构造一些SQL语句来利用，譬如
...
上面的是一种常规思路吧，其实题目源代码很多都有不需要通过注入得到，那么接下来一把梭。

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Jackeyzzz12138/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jackeyzzz12138/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
