# 中国科学技术大学第十一届信息安全大赛非官方题解暨吐槽（Ishisashi 篇）

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8CB122CD97F7B02D`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Ishisashi/memo.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Ishisashi/memo.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

找到中国科学技术大学 NEBULA 战队的招新主页，然后可以直接看 JS。 两个 Flag 都是用 Base64 藏起来的，直接解就行。 也可以在网页上实操，但不能复制所以不太方便。

## Concept

找到中国科学技术大学 NEBULA 战队的招新主页，然后可以直接看 JS。 两个 Flag 都是用 Base64 藏起来的，直接解就行。 也可以在网页上实操，但不能复制所以不太方便。

## Objective

Reproduce the documented solution for 中国科学技术大学第十一届信息安全大赛非官方题解暨吐槽（Ishisashi 篇） and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- \[web\] 签到
- \[general\] 猫咪问答（Hackergame 十周年纪念版）
- \[general\] 打不开的盒
- \[general\] 每日论文太多了！

## Tools

python, file, z3

## Phases

### analysis: \[web\] 签到

直接传入 pass=true 即可。

Documented artifact:
<REDACTED_FLAG>

### analysis: \[general\] 猫咪问答（Hackergame 十周年纪念版）

1. 在 Hackergame 2015 比赛开始前一天晚上开展的赛前讲座是在哪个教室举行的？（30 分） 找到 LUG @ USTC 介绍 Hackergame 的网页，点进「第二届安全竞赛（存档）」： 2. 众所周知，Hackergame 共约 25 道题目。近五年（不含今年）举办的 Hackergame 中，题目数量最接近这个数字的那一届比赛里有多少人注册参加？（30 分） 2019、2020、2021、2022、2023 各有 28、31、31、33、29 道题，因此是 2019。 中国科学技术大学第六届信息安全大赛圆满结束 3. Hackergame 2018 让哪个热门检索词成为了科大图书馆当月热搜第一？（20 分） 查看 Hackergame 2018 的花絮。 4. 在今年的 USENIX Security 学术会议上中国科学技术大学发表了一篇关于电子邮件伪造攻击的论文，在论文中作者提出了 6 种攻击方法，并在多少个电子邮件服务提供商及客户端的组合上进行了实验？（10 分） 翻阅论文： 5. 10 月 18 日 Greg Kroah-Hartman 向 Linux 邮件

```python
from transformers import AutoTokenizer
tokenizer = AutoTokenizer.from_pretrained('Meta-Llama-3-70B')
with open('index.html', 'r', encoding = 'UTF-8') as file:
    print(len(tokenizer.tokenize(file.read())))
```

**Expected:** 10 月 17 日 周六晚上 19:30 3A204 网络攻防技巧讲座 10 月 18 日 周日上午 10:00 初赛 在线开展 10 月 24 日 周六凌晨 00:00 初赛结束 后续开展复赛
...
3A204
...
经统计，在本次比赛中，总共有 2682 人注册，1904 人至少完成了一题。比赛期间所有人合计提交了 17098 次 flag，其中约 57.44% 为正确的提交。
...
2682
...
“程序员的自我修养”已经成为了图书馆本月热搜词的第一名
...
程序员的自我修养
...
All 20 clients are configured as MUAs for all 16 providers via IMAP, resulting in 336 combinations (including 16 web interfaces of target providers).
...
336
...
6e90b6
...
1833

### analysis: \[general\] 打不开的盒

直接用 Blender 打开一顿乱切就行了。

Documented artifact:
<REDACTED_FLAG>

### analysis: \[general\] 每日论文太多了！

搜寻「flag」可以定位到 PDF 第 6 页（即全刊第 508 页）的左上角，把「Semantic Space」下的白框挪走即能看到 Flag。

Documented artifact:
<REDACTED_FLAG>

### analysis: \[web\] 比大小王

依旧是写油猴脚本，但把原函数也替换了。

```javascript
// ==UserScript==
// @name         比大小王
// @namespace    https://github.com/mrhso
// @version      0.1919810
// @description  想和 CT 进行一个大小的比
// @author       Ishisashi
// @match        http://{target_ip}:12122/*
// @grant        none
// ==/UserScript==

(function() {
    'use strict';

    let observer = new MutationObserver(() => {
        if (state.value1  state.value2) {
            chooseAnswer('>');
        };
    });

    observer.observe(document.getElementById('answer').parentNode, { attributes: true, childList: true, subtree: true });

    const oldUpdateTimer = updateTimer;
    updateTimer = () => {
        if (state.value1  state.value2) {
            chooseAnswer('>');
        };
        oldUpdateTimer();
    };

    chooseAnswer = (choice) => {
        if (!state.allowInput) {
            return;
        };
        state.inputs.push(choice);
        let correct;
        if (state.value1  state.value2 && choice === '>') {
            correct = true;
            state.score1++;
            document.getElementById('answer').style.backgroundColor = '#5e5';
        } else {
            correct = false;
            document.getElementById('answer').style.backgroundColor = '#e55';
        };
        document.getElementById('answer').textContent = choice;
        document.getElementById('score1').textContent = state.score1;
        document.getElementById('progress1').style.width = `${state.score1}%`;
        state.allowInput = false;
        (() => {
            if (state.score1 === 100) {
                submit(state.inputs);
            } else if (correct) {
                state.value1 = state.values[state.score1][0];
                state.value2 = state.values[state.score1][1];
                state.allowInput = true;
                document.getElementById('value1').textContent = state.value1;
                document.getElementById('value2').textContent = state.value2;
                document.getElementById('answer').textContent = '?';
                document.getElementById('answer').style.backgroundColor = '#fff';
            } else {
                state.allowInput = false;
                state.stopUpdate = true;
                document.getElementById('dialog').textContent = '你选错了，挑战失败！';
                document.getElementById('dialog').style.display = 'flex';
            };
        })();
    };
})();
```

### analysis: \[web\] 比大小王 (command 2)

依旧是写油猴脚本，但把原函数也替换了。

Documented artifact:
挑战成功！<REDACTED_FLAG>

### flag_recovery: \[Flag 1\] LEO_CHAN?

你们的生活到底真的假的呀？每天要么就是看漫展看偶像看 live 喝酒吃烧烤，要么就是这里那里旅游。阵容一宣，说冲就冲，群一拉，机票一买，钱就像大风刮来的，时间好像一直有。c\*\*4 你们也去，mu\*\*ca 你们也去，m\*\*o 你们也去，to\*ea\*i 你们也去。我怎么一天到晚都在上班啊，你们那到底是怎么弄的呀？教教我行不行 ……mu\*\*ca 是 Ave Mujica，m\*\*o 是 MyGO!!!!!，to\*ea\*i 是トゲナシトゲアリ——那 c\*\*4 是甚么？ 问题 1: 照片拍摄的位置距离中科大的哪个校门更近？（格式：X校区Y门，均为一个汉字） 直接在地图上找。 问题 2: 话说 Leo 酱上次出现在桁架上是……科大今年的 ACG 音乐会？活动日期我没记错的话是？（格式：YYYYMMDD） 【中国科大2024ACG音乐会单品】君の知らない物語

Documented artifact:
FLAG 为 <REDACTED_FLAG>。

**Expected:** 东校区西门
...
2024年5月19日 中国科大 第三届 ACG音乐会
...
20240519

### flag_recovery: \[Flag 2\] FULL_RECALL

问题 3: 这个公园的名称是什么？（不需要填写公园所在市区等信息） 垃圾桶有「六安」字样。搜寻「六安彩虹路公园」： 问题 4: 这个景观所在的景点的名字是？（三个汉字） 识图知该石为三峡大坝截流石，位于坛子岭。

Documented artifact:
FLAG 为 <REDACTED_FLAG>。

**Expected:** 中央公园
...
坛子岭

### flag_recovery: \[Flag 3\] OMINOUS_BELL

不过，这个照片确实有趣，似乎有辆很标志性的……四编组动车？ 搜寻「粉红色 四编组动车」就能找到怀密线的相关报道。 问题 6: 左下角的动车组型号是？ 问题 5: 距离拍摄地最近的医院是？（无需包含院区、地名信息，格式：XXX医院） 因为有着这样的建筑所以应该离市区不远。那就从北京北站出发，顺着路线找。GeekGame 2024 介绍的网站就派上了用场。 其实这个建筑物正属于北京积水潭医院新龙泽院区，所以医院的答案就出来了。

Documented artifact:
FLAG 为 <REDACTED_FLAG>。

**Expected:** 穿梭在北京怀柔与密云之间的“怀密号”
使用的是CRH6F-A型电力动车组
...
CRH6F-A
...
北京北→清华园→清河→沙河→昌平→昌平北→官高→兴寿→平义分→北宅→雁栖湖→怀柔北→小水峪→黑山寺→石塘路→燕落→兵马营→下河→古北口
...
积水潭医院

### analysis: \[general\] 不宽的宽字符

……？这题我莫名其妙过的，而且过了之后更不理解了。 大致思路是强制转换出来的数据其实还是 UTF-16LE，所以只要喂 UTF-16LE 的 0x5A3A5C746865666C616700 就行了。末尾还缺一块，条件反射地补个 0x4E——毕竟众所周知「一丁丂七」。

Documented artifact:
Enter filename. I'll append 'you_cant_get_the_flag' to it:
㩚瑜敨汦条一
The flag is: <REDACTED_FLAG>. Congratulations!

### exploitation: \[general\] PowerfulShell

……这 FORBIDDEN_CHARS 是不是把 % 和 ^ 写了两次？ 还有 23 个能用的 ASCII 可见字符： 可以用 $[] 实现计算。

Documented artifact:
$+-123456789:=[]_`{|}~

### exploitation: \[general\] PowerfulShell (command 2)

……这 FORBIDDEN_CHARS 是不是把 % 和 ^ 写了两次？ 还有 23 个能用的 ASCII 可见字符： 可以用 $[] 实现计算。

Documented artifact:
PowerfulShell@hackergame> ~
/players/PowerfulShell.sh: line 16: /players: Is a directory
PowerfulShell@hackergame> ${~:1:1}
/players/PowerfulShell.sh: line 16: ${~:1:1}: bad substitution

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Ishisashi/memo.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Ishisashi/memo.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
