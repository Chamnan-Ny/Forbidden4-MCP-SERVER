# Rainy's Writeup of Hackergame 2024

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-812390A2CC22CAD0`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Rainy/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Rainy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

直接启动！观察到URL带上了?pass=false，改为true即可拿到flag <REDACTED_FLAG>

## Concept

直接启动！观察到URL带上了?pass=false，改为true即可拿到flag <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Rainy's Writeup of Hackergame 2024 and recover the flag.

## Prerequisites

- 1. you must come from USTC; 2. you must be interested in security!

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 喜欢做签到的 CTFer 你们好呀
- 比大小王
- 比大小王 (command 2)
- 比大小王 (command 3)

## Tools

curl, python, git

## Phases

### analysis: 喜欢做签到的 CTFer 你们好呀

从Hackergame首页下拉，在承办单位处找到 NEBULA战队，进入题目说的招新主页 这是一个Shell风格的网页，先打help看下可用命令，把~~sudo（奶龙😀）~~、about、env什么的先试一遍 执行env后发现一个flag PWD=<REDACTED_SECRET> ARCH=loong-arch NAME=Nebula-Dedicated-High-Performance-Workstation OS=NixOS❄️ FLAG=<REDACTED_FLAG> REQUIREMENTS=1. you must come from USTC; 2. you must be interested in security! fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded', }, body: q1=3A

Documented artifact:
👀这不是base64吗，把`atob(……)`这段放到浏览器控制台执行，解码后得到第二个flag

`<REDACTED_FLAG>`

## 猫咪问答（Hackergame 十周年纪念版）

1. 在 Hackergame 2015 比赛开始前一天晚上开展的赛前讲座是在哪个教室举行的？

    Hackergame从2014开始举办，2015是第二届，在[活动记录](https://lug.ustc.edu.cn/wiki/lug/events/hackergame/)找到第二届的[存档](https://lug.ustc.edu.cn/wiki/sec/contest.html)，可知3A204

2. 众所周知，Hackergame 共约 25 道题目。近五年（不含今年）举办的 Hackergame 中，题目数量最接近这个数字的那一届比赛里有多少人注册参加？

    一年一年试，到2019年，可知2682

3. Hackergame 2018 让哪个热门检索词成为了科大图书馆当月热搜第一？

    找[Hackergame 2018 猫咪问答题解](https://github.com/ustclug/hackergame2018-writeups/blob/master/official/ustcquiz/README.md)，可知程序员的自我修养

5. 10 月 18 日 Greg Kroah-Hartman 向 Linux 邮件列表提交的一个 patch 把大量开发者从 MAINTAINERS 文件中移除。这个 patch 被合并进 Linux mainline 的 commit id 是多少？

    先跳第5题（感觉好找一点），直接搜索就可以找到对应的[Github Commit](https://github.com/torvalds/linux/commit/6e90b675cf942e50c70e8394dfb5862975c3b3b2)，可知6e90b6

4. 在今年的 USENIX Security 学术会议上中国科学技术大学发表了一篇关于电子邮件伪造攻击的论文，在论文中作者提出了 6 种攻击方法，并在多少个电子邮件服务提供商及客户端的组合上进行了实验？

    在浏览器控制台执行：

**Expected:** 然后尝试正常`ls`列出目录（一开始还没往隐藏文件去想），还去搜了NixOS啥的，发现好像与本题无太大关系😂

再尝试下源代码审计，在`index-5c589ff418560b46.js`中检索flag，在第2个flag结果附近，注意到

### analysis: 比大小王

Web的事情就让Web来解决吧~ 在浏览器控制台执行： let newinputs = [] function newsubmit(inputs) { fetch('/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', }, body: JSON.stringify({ inputs }), }) .then(response => response.json()) .then(data => { console.log(data.message)//输出包含flag的消息 state.stopUpdate = true document.getElementById('dialog').textContent = data.message document.getElementById('dialog').style.display = 'flex' }) .catch(error => { console.log(error) }) } function go() { let value

Documented artifact:
可以得到：

`<REDACTED_FLAG>`

## 旅行照片 4.0

1. 照片拍摄的位置距离中科大的哪个校门更近？

    东西南北都人工试一试，可知东校区西门

2. 话说 Leo 酱上次出现在桁架上是……科大今年的 ACG 音乐会？活动日期我没记错的话是？

    搜索“中科大2024ACG音乐会”，可知20240519

`<REDACTED_FLAG>`

3. 这个公园的名称是什么？（不需要填写公园所在市区等信息）

    把图片放大，注意到垃圾桶上面有**六安**字样，搜索发现是城市名，再尝试搜这个城市有的公园，对照跑道样式，可知中央森林公园

4. 这个景观所在的景点的名字是？（三个汉字）

    搜图，结合题目三个汉字的要求，确定坛子岭

`<REDACTED_FLAG>`

5. 距离拍摄地最近的医院是？（无需包含院区、地名信息，格式：XXX医院）

    对准中间两个车间搜图，确定为[北京北动车所](http://tech.chinadaily.com.cn/a/201909/06/WS5d7197d6a31099ab995de441.html)，在地图上搜附近的医院，可知积水潭医院

6. 左下角的动车组型号是？

    搜索四编组动车型号，试出CRH6F-A

`<REDACTED_FLAG>`

## Node.js is Web Scale

注意到：

**Expected:** 执行
...
生成`./sudoku_js/sudoku.wasm`，将其移至当前目录下便于后面操作

解出数独，根据`sudoku.circom`的格式要求，新建并编辑`input.json`
...
执行
...
生成`proof.json`和`public.json`

`proof.json`
...
`public.json`
...
执行

### analysis: 比大小王 (command 2)

Web的事情就让Web来解决吧~ 在浏览器控制台执行： let newinputs = [] function newsubmit(inputs) { fetch('/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', }, body: JSON.stringify({ inputs }), }) .then(response => response.json()) .then(data => { console.log(data.message)//输出包含flag的消息 state.stopUpdate = true document.getElementById('dialog').textContent = data.message document.getElementById('dialog').style.display = 'flex' }) .catch(error => { console.log(error) }) } function go() { let value

Documented artifact:
推测原型链污染

输入 key: `__proto__.t`, value: `cat /flag`
再访问`/execute?cmd=t`

`<REDACTED_FLAG>`

## PaoluGPT

### 千里挑一

Web的事情就让Web来解决吧~ +1

进入查看聊天记录页面，在浏览器控制台执行：

**Expected:** 执行
...
生成`./sudoku_js/sudoku.wasm`，将其移至当前目录下便于后面操作

解出数独，根据`sudoku.circom`的格式要求，新建并编辑`input.json`
...
执行
...
生成`proof.json`和`public.json`

`proof.json`
...
`public.json`
...
执行

### analysis: 比大小王 (command 3)

Web的事情就让Web来解决吧~ 在浏览器控制台执行： let newinputs = [] function newsubmit(inputs) { fetch('/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', }, body: JSON.stringify({ inputs }), }) .then(response => response.json()) .then(data => { console.log(data.message)//输出包含flag的消息 state.stopUpdate = true document.getElementById('dialog').textContent = data.message document.getElementById('dialog').style.display = 'flex' }) .catch(error => { console.log(error) }) } function go() { let value

Documented artifact:
稍等一会，得到：

`<REDACTED_FLAG>`

### 窥视未知

查看Python源码，注意到：

**Expected:** 执行
...
生成`./sudoku_js/sudoku.wasm`，将其移至当前目录下便于后面操作

解出数独，根据`sudoku.circom`的格式要求，新建并编辑`input.json`
...
执行
...
生成`proof.json`和`public.json`

`proof.json`
...
`public.json`
...
执行

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Rainy/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Rainy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
