# retract messages

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-079423DBDD22A5DF`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/yezhiyi9670/retract-messages/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/retract-messages/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

关键词：UserScript 这种手速游戏，最简单的处理方法就是浏览器脚本（UserScript）。具体细节不赘述。

## Concept

关键词：UserScript 这种手速游戏，最简单的处理方法就是浏览器脚本（UserScript）。具体细节不赘述。

## Objective

Reproduce the documented solution for retract messages and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 尝试与解决
- Flag

## Phases

### analysis: 尝试与解决

关键词：UserScript 这种手速游戏，最简单的处理方法就是浏览器脚本（UserScript）。具体细节不赘述。

```js
// ==UserScript==
// @name        HackerGame 2023 组委会模拟器
// @namespace   Violentmonkey Scripts
// @match       http://{target_ip}:10021/*
// @grant       none
// @version     1.0
// @author      -
// @description 2023/10/28 13:37:36
// @require     https://cdn.jsdelivr.net/npm/jquery@3.6.4/dist/jquery.min.js
// ==/UserScript==

setInterval(() => {
  $('.fakeqq-message__bubble').each(function() {
    const text = $(this).text()
    if(/hack\[(.*?)\]/.test(text)) {
      $(this).click()
    }
  })
}, 50)
```

### flag_recovery: Flag

Web programming is fun!

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/yezhiyi9670/retract-messages/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/retract-messages/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
