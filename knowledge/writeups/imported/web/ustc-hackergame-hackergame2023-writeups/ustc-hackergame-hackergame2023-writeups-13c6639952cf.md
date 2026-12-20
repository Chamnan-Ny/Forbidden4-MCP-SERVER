# travel photo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3F7C542D8DBD54E`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/yezhiyi9670/travel-photo/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/travel-photo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

关键词：关键词搜索、Google 地图、学术旅行、爆破、街景图、图片搜索 本题的尝试中，网页搜索全部使用 Google。 这次的旅行照片非常有意思，是一份完整的旅行日记，三个 flag 的题目形式各不相同，却又有所关联。不妨大致看看题目整理一下思路。第一个题目显然是很简单的，看看图片 EXIF 就好了... 吗？ 这次图片甚至全都没有 EXIF 信息！ 但是，日期信息是非常关键的，要找的后面的活动、海报以及集合地点，显然都需要有日期作为筛选依据。仔细观察图片细节，并没有发现任何可以可靠确定日期的信息，除了…… 除了封面图上的飞机照片。飞机照片可以提供两个信息：一个是飞机所在地点，根据窗外的城市景观可以得知；还有一个是机翼上的航司图标。或许这些可以确定航班班次。 可是，你觉得我会去找航班吗？No！日期的数量是十分有限的。一旦确定问题 2 的答案，就可以通过合理自动化尝试获得日期。不过，知道这是什么地方还是有必要的，不然接下来要找的博物馆、广场、出站口等地点都是空谈。

## Concept

关键词：关键词搜索、Google 地图、学术旅行、爆破、街景图、图片搜索 本题的尝试中，网页搜索全部使用 Google。 这次的旅行照片非常有意思，是一份完整的旅行日记，三个 flag 的题目形式各不相同，却又有所关联。不妨大致看看题目整理一下思路。第一个题目显然是很简单的，看看图片 EXIF 就好了... 吗？ 这次图片甚至全都没有 EXIF 信息！ 但是，日期信息是非常关键的，要找的后面的活动、海报以及集合地点，显然都需要有日期作为筛选依据。仔细观察图片细节，并没有发现任何可以可靠确定日期的信息，除了…… 除了封面图上的飞机照片。飞机照片可以提供两个信息：一个是飞机所在地点，根据窗外的城市景观可以得知；还有一个是机翼上的航司图标。或许这些可以确定航班班次。 可是，你觉得我会去找航班吗？No！日期的数量是十分有限的。一旦确定问题 2 的答案，就可以通过合理自动化尝试获得日期。不过，知道这是什么地方还是有必要的，不然接下来要找的博物馆、广场、出站口等地点都是空谈。

## Objective

Reproduce the documented solution for travel photo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 日期呢？
- 日期呢？ (command 2)
- 日期呢？ (command 3)
- 这是什么活动？

## Phases

### analysis: 日期呢？

既然已经知道问题 2 的答案，日期就可以合理自动化尝试了。我们首先看一下答案是如何提交的。 这次的加载方式不是直接 Base64 编码请求 txt 文件了，不过大同小异，是 POST 文件名到后端。我们将看到的 Base64 文件名解码。 这样，就不难通过浏览器脚本实施自动化了。 不需要太多时间就能尝试到正确答案， 日期是 2023-08-10。

```js
atob('QW5zd2VyMT0yMDIyLTAxLTAxJkFuc3dlcjI9SUNSUg==')
```

### analysis: 日期呢？ (command 2)

既然已经知道问题 2 的答案，日期就可以合理自动化尝试了。我们首先看一下答案是如何提交的。 这次的加载方式不是直接 Base64 编码请求 txt 文件了，不过大同小异，是 POST 文件名到后端。我们将看到的 Base64 文件名解码。 这样，就不难通过浏览器脚本实施自动化了。 不需要太多时间就能尝试到正确答案， 日期是 2023-08-10。

Documented artifact:
Answer1=2022-01-01&Answer2=ICRR

### analysis: 日期呢？ (command 3)

既然已经知道问题 2 的答案，日期就可以合理自动化尝试了。我们首先看一下答案是如何提交的。 这次的加载方式不是直接 Base64 编码请求 txt 文件了，不过大同小异，是 POST 文件名到后端。我们将看到的 Base64 文件名解码。 这样，就不难通过浏览器脚本实施自动化了。 不需要太多时间就能尝试到正确答案， 日期是 2023-08-10。

```js
// ==UserScript==
// @name        HackerGame 2023 旅行照片 3.0
// @namespace   Violentmonkey Scripts
// @match       http://{target_ip}:12345/*
// @grant       none
// @version     1.0
// @author      -
// @description 2023/11/1 22:44:48
// ==/UserScript==

;(() => {
  window.sendAnswer = (ans) => new Promise((resolve, reject) => {
    $.ajax({
      url: 'http://{target_ip}:12345/',
      type: 'POST',
      dataType: 'text',
      data: btoa(ans) + '.txt',
      success: (data) => {
        resolve({success: true, data: data})
      },
      error: (_err) => {
        if(_err.status != 404) {
          reject("Unexpected response");
        }
        resolve({success: false, data: _err})
      }
    })
  })
  window.delay = (ms) => new Promise((resolve) => {
    setTimeout(() => resolve(), ms)
  })

  function buildBoomingData() {
    const ret = []
    for(let i = 2022; i  {
    const boomList = buildBoomingData()

    for(let i = 0; i < boomList.length; i++) {
      const entry = boomList[i]
      console.log(i, entry)
      const result = await sendAnswer(entry)
      if(result.success) {
        console.warn('Found answer', entry, result)
        break
      }
    }
  })()
})()
```

### analysis: 这是什么活动？

在博物馆对面举行的活动可能和博物馆有关，但是博物馆网站的日历上查不到什么有效的信息，说明活动可能并不是博物馆的。 不妨上网搜索上野公园当天的活动，“Ueno park event Aug 10 2023”，可以找到关于 National Plum Wine Festival 的信息，且日期是完全匹配的，大概就是了。继续搜索“National Plum Wine Festival 2023”，找到更详细的介绍页面，其文末有一段关于招募志愿者的公告： 【志愿者招募】 我们正在寻找420人！（人数到齐后结束。*先到先得） https://umeshu-matsuri.jp/tokyo_staff/ 点进去之后可以找到问卷链接：https://ws.formzu.net/dist/S495584522/ 问卷编号即为 S495584522。 中文搜索也是可以找到的：上野公园 活动 8月10日 2023* 结合两个答案提交验证，并尝试三种可能的博物馆票价，即可得到答案： 票价是 0 元。

Documented artifact:
Answer3=S495584522&Answer4=0

### analysis: 集合地点？

如果直接只搜索“Tokyo rainbow bridge night cruise”或者“Tokyo rainbow bridge night tour”，则只能找到一些公开的旅游路线信息，集合地点五花八门，且多数不是四个字。即使加上“August 2023”也无济于事。这看起来毫无头绪。 然而，仔细阅读文字，会发现反常的关键词：学长那天晚上将继续他的学术之旅。学术之旅，怎么会是乘船巡游观景呢？看来，这只能是某次学术集会（或夏令营）的旅游项目了。这样，就可以拟定出搜索关键词“Tokyo academic congress tour August”。这里关键词不用“August 10”，这是因为学术会议网站往往只会写日期范围，其中可能不包括“August 10”，但是几乎一定包含“August”。 找到的第一个符合日期范围的会议是 WTC 2023，其中 8 月 10 日包含一次 Tokyo night tour。然而，这里的 night tour 没有说是乘船，显得很可疑。文本提示集合地点在会址 Keio Plaza Hotel Tokyo，这附近并没有突出的地标建筑，反复尝试提交周围

Documented artifact:
Answer5=安田讲堂&Answer6=熊猫-秋田犬

### flag_recovery: Flags

How I wish I could win a nobel prize! Plum wine is really expensive. Until we meet again. Goodbye, senior!

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: Flags (command 2)

How I wish I could win a nobel prize! Plum wine is really expensive. Until we meet again. Goodbye, senior!

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: Flags (command 3)

How I wish I could win a nobel prize! Plum wine is really expensive. Until we meet again. Goodbye, senior!

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/yezhiyi9670/travel-photo/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/travel-photo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
