# 签到

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E2A2D4A818DAD9FC`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/签到/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/签到/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：web 题目分值：50 让我们说……各种语言，开始今年的冒险！ 提示：完成题目遇到困难？你可以参考 2018 年签到题题解、2019 年签到题题解、2020 年签到题题解、2021 年签到题题解、2022 年签到题题解 和 2023 年签到题题解。 打开/下载题目

## Concept

题目分类：web 题目分值：50 让我们说……各种语言，开始今年的冒险！ 提示：完成题目遇到困难？你可以参考 2018 年签到题题解、2019 年签到题题解、2020 年签到题题解、2021 年签到题题解、2022 年签到题题解 和 2023 年签到题题解。 打开/下载题目

## Objective

Reproduce the documented solution for 签到 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 使用 AI 解题
- 注明

## Phases

### analysis: 使用 AI 解题

在网页中右键查看源代码，复制后粘贴到比较厉害的大语言模型中，并询问「如何通过」，即可获得多种解法，比如一种解法是直接在控制台中输入这段代码，将正确答案直接填入： 效果： 最后提交即可得到 flag。

```javascript
document.querySelectorAll('.input-box').forEach(input => {
    input.value = answers[input.id];  // 自动填入所有正确答案
});
```

### analysis: 注明

本题的音乐、歌词基于游戏《沙威玛传奇（Shawarma Legend）》中文主题曲改编，由 Suno AI 制作。 音乐文件：Hackergame.mp3 歌词：

**Expected:** [Verse]
Hackergame 哦 Hackergame 哦 Hackergame
有了你 生活美好 没烦恼
Hackergame传奇 奇妙至极
最棒比赛 人人赞叹你

[Chorus]
嗯嗯嗯嗯嗯 Hackergame比赛 群英齐聚
Hackergame称霸 思路不止
最棒比赛 最妙体验
欢呼此时！

[Verse 2]
如果卡关 那可不对
今晚没拿 flag 我就会吼叫
无论白天 还是夜晚
Hackergame的挑战 让头脑清醒

[Chorus]
嗯嗯嗯嗯嗯 Hackergame比赛 群英齐聚
Hackergame称霸 思路不止
最棒比赛 最妙体验
欢呼此时！

[Bridge]
在酷暑或寒冬 Hackergame的魅力
让热情浓 让热情浓
解题如梦 像中大奖的狂喜

[Chorus]
嗯嗯嗯嗯嗯 Hackergame哦 Hackergame哦 Hackergame
最棒比赛 最妙体验
欢呼此时！

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/签到/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/签到/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
