# 个人题解 第一部分

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC3F97222103E85A`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/yezhiyi9670/part-1/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/yezhiyi9670/part-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

喜欢做签到的 CTFer 你们好呀，我是一道更典型的 checkin：有两个 flag 就藏在中国科学技术大学校内 CTF 战队的招新主页里！

## Concept

喜欢做签到的 CTFer 你们好呀，我是一道更典型的 checkin：有两个 flag 就藏在中国科学技术大学校内 CTF 战队的招新主页里！

## Objective

Reproduce the documented solution for 个人题解 第一部分 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 做法
- 做法 (command 2)
- 做法 (command 3)
- Flag

## Tools

file

## Phases

### analysis: 做法

byd 小猿口算是吧？ 众所周知，各路仙人为小猿口算研制了各种脚本。不过，幸运的是，这题是 web 界面，想要自动化非常简单，没有必要去找别人写好的东西了。逻辑也很简单，看哪个数大，然后点按钮就行了。 但是这样还不能拿下。 仔细观察不难发现，输入答案后，这道题还会停留一段时间，而停留的时间已经超过 0.1s 了，看起来大概是 200ms。应该是用 setTimeout 实现的。先调包了。 果然，看到了 delay-time 200 的输出。把它直接换成 1ms。 看来太快了。 Win! 完整代码见此处

```js
$(() => {
  setInterval(() => {
    let v1 = +$('#value1').text()
    let v2 = +$('#value2').text()
    if(v1 < v2) {
      $('#less-than').click()
    } else {
      $('#greater-than').click()
    }
  }, 10)
})
```

### analysis: 做法 (command 2)

byd 小猿口算是吧？ 众所周知，各路仙人为小猿口算研制了各种脚本。不过，幸运的是，这题是 web 界面，想要自动化非常简单，没有必要去找别人写好的东西了。逻辑也很简单，看哪个数大，然后点按钮就行了。 但是这样还不能拿下。 仔细观察不难发现，输入答案后，这道题还会停留一段时间，而停留的时间已经超过 0.1s 了，看起来大概是 200ms。应该是用 setTimeout 实现的。先调包了。 果然，看到了 delay-time 200 的输出。把它直接换成 1ms。 看来太快了。 Win! 完整代码见此处

```js
;(() => {
  let setTimeout_1 = window.setTimeout
  window.setTimeout = function() {
    console.log('delay-time', arguments[1])
    setTimeout_1.apply(this, arguments)
  }
})()
```

### analysis: 做法 (command 3)

byd 小猿口算是吧？ 众所周知，各路仙人为小猿口算研制了各种脚本。不过，幸运的是，这题是 web 界面，想要自动化非常简单，没有必要去找别人写好的东西了。逻辑也很简单，看哪个数大，然后点按钮就行了。 但是这样还不能拿下。 仔细观察不难发现，输入答案后，这道题还会停留一段时间，而停留的时间已经超过 0.1s 了，看起来大概是 200ms。应该是用 setTimeout 实现的。先调包了。 果然，看到了 delay-time 200 的输出。把它直接换成 1ms。 看来太快了。 Win! 完整代码见此处

```js
;(() => {
  let setTimeout_1 = window.setTimeout
  window.setTimeout = function() {
    if(arguments[1] == 200) {
      arguments[1] = 1
    }
    setTimeout_1.apply(this, arguments)
  }
})()
```

### flag_recovery: Flag

I am the hacker king of comparing numbers | 2024

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: Flags

Subscribe to Leo Chain on Bilibili plz.\ 好的，已经关注了。 Details matter if reverse search is impossible.\ 雀食，要认出“六安园林”四个字可不太容易。 I can't continue the story anymore! Someone plz help!\ 我不到啊（ ~~我这里倒是有一些旅行照片~~ 总结：识图搜索

Documented artifact:
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/yezhiyi9670/part-1/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/yezhiyi9670/part-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
