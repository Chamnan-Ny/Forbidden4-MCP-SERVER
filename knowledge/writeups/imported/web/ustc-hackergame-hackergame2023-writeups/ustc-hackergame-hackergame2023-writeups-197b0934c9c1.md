# 微积分计算小练习 2.0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86421DA4118AB2E4`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/微积分计算小练习 2.0/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/微积分计算小练习%202.0/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：web 题目分值：250 今年，小 X 第二次成为某门符号计算课程的助教。在去年，自己前后端分割（等等，是分割吗？还是分叉？切割？）的微积分计算小练习网站被一群参加了什么信息什么大赛的同学 XSS 得落花流水之后，小 X 认真总结了经验教训： 1. 出的题目不够难，甚至有人不用符号计算软件就能完成。如果题目足够难，那么就能让一部分人看到微积分计算式就困，然后关闭浏览器，从而减小被 XSS 的概率； 2. 自己太过信任来做题的同学们，结果往用户名和分数里面放啥的都有，然后前端把这些信息直接塞到页面里，导致了 XSS； 3. 手动复制练习成绩并提交这件事情，也颇受同学们的差评。好像据说前后端离心（算了不管是啥了）不是这么玩的。 于是今年，依旧，为了让大家熟悉符号计算软件的使用，他写了一个小网站：上面放着五道也许没那么简单的题目，只要输入题目答案，提交后就可以看到自己的分数。但是作为 2.0 版本，小 X 解决了一些已知问题，更新了若干功能： 1. 题目更难，很难手算答对； 2. 支持做完题目之后给小 X 留言，感谢您宝贵的时间——对了，小 X 特地添加了字符黑名单——毕竟正常人怎么可能起 这种名字嘛！留言的长度也做了限制，这样就算能 XSS，也只能弹个框，大概没啥实际危害吧。 3. 不再需要手动提交成绩，而且小 X 决定，在这个什么比赛结束之前，他绝对不会再去打开留言页面了——只要不去看，就不会被 XSS（大概）！但是小 X 在网上冲浪的时候，还是会忍不住看其他同学写的网页——不过应该不会出问题吧，至少小 X 本人是这么想的。 点击此链接访问练习网站 下面的 bot 模拟

## Concept

题目分类：web 题目分值：250 今年，小 X 第二次成为某门符号计算课程的助教。在去年，自己前后端分割（等等，是分割吗？还是分叉？切割？）的微积分计算小练习网站被一群参加了什么信息什么大赛的同学 XSS 得落花流水之后，小 X 认真总结了经验教训： 1. 出的题目不够难，甚至有人不用符号计算软件就能完成。如果题目足够难，那么就能让一部分人看到微积分计算式就困，然后关闭浏览器，从而减小被 XSS 的概率； 2. 自己太过信任来做题的同学们，结果往用户名和分数里面放啥的都有，然后前端把这些信息直接塞到页面里，导致了 XSS； 3. 手动复制练习成绩并提交这件事情，也颇受同学们的差评。好像据说前后端离心（算了不管是啥了）不是这么玩的。 于是今年，依旧，为了让大家熟悉符号计算软件的使用，他写了一个小网站：上面放着五道也许没那么简单的题目，只要输入题目答案，提交后就可以看到自己的分数。但是作为 2.0 版本，小 X 解决了一些已知问题，更新了若干功能： 1. 题目更难，很难手算答对； 2. 支持做完题目之后给小 X 留言，感谢您宝贵的时间——对了，小 X 特地添加了字符黑名单——毕竟正常人怎么可能起 这种名字嘛！留言的长度也做了限制，这样就算能 XSS，也只能弹个框，大概没啥实际危害吧。 3. 不再需要手动提交成绩，而且小 X 决定，在这个什么比赛结束之前，他绝对不会再去打开留言页面了——只要不去看，就不会被 XSS（大概）！但是小 X 在网上冲浪的时候，还是会忍不住看其他同学写的网页——不过应该不会出问题吧，至少小 X 本人是这么想的。 点击此链接访问练习网站 下面的 bot 模拟

## Objective

Reproduce the documented solution for 微积分计算小练习 2.0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- （出题时的预期）题解
- （出题时的预期）题解 (command 2)
- （出题时的预期）题解 (command 3)
- 更短的解答

## Tools

netcat, python, pwntools

## Phases

### analysis: （出题时的预期）题解

Idea 是 @zzh1996 看了一个推：，然后交给我来实现这道题。 有条件的话也可以参考 LiveOverflow 的视频（YouTube）。 首先这道题的限制是： 没有互联网连接，受害人只能访问一个没有访问日志的静态网站； 弹窗等 exception 的内容不会提供给攻击者； 唯一一个 XSS 注入点：留言，有相对严格的长度限制与黑名单，但是可以用 " 来逃出字符串。 不过也给了提示： Bot 会允许任意弹窗。 弹窗对应的 JavaScript 代码是： 其中第二个参数 target 会设置新的窗口的 window.name。我们可以来试一下： 保存成 HTML 文件，然后打开（也可以 python -m http.server 然后访问，对这个例子效果是一样的）。然后可以看到： 现代浏览器的默认行为是不允许弹窗。这里允许弹窗，那么就会新建一个标签页，可以在 console 里面看一下这个标签页的 name： 可以看到就是我们设置的 name。而如果是正常打开的网站，那么 name 就是空字符串。所以，我们可以让 bot 在跳转的同时，在 name 里面带上我们的信息，而这个信息

```js
window.open(url, target, windowFeatures)
```

### analysis: （出题时的预期）题解 (command 2)

Idea 是 @zzh1996 看了一个推：，然后交给我来实现这道题。 有条件的话也可以参考 LiveOverflow 的视频（YouTube）。 首先这道题的限制是： 没有互联网连接，受害人只能访问一个没有访问日志的静态网站； 弹窗等 exception 的内容不会提供给攻击者； 唯一一个 XSS 注入点：留言，有相对严格的长度限制与黑名单，但是可以用 " 来逃出字符串。 不过也给了提示： Bot 会允许任意弹窗。 弹窗对应的 JavaScript 代码是： 其中第二个参数 target 会设置新的窗口的 window.name。我们可以来试一下： 保存成 HTML 文件，然后打开（也可以 python -m http.server 然后访问，对这个例子效果是一样的）。然后可以看到： 现代浏览器的默认行为是不允许弹窗。这里允许弹窗，那么就会新建一个标签页，可以在 console 里面看一下这个标签页的 name： 可以看到就是我们设置的 name。而如果是正常打开的网站，那么 name 就是空字符串。所以，我们可以让 bot 在跳转的同时，在 name 里面带上我们的信息，而这个信息

Documented artifact:
window.open("https://www.example.com", "test")

### analysis: （出题时的预期）题解 (command 3)

Idea 是 @zzh1996 看了一个推：，然后交给我来实现这道题。 有条件的话也可以参考 LiveOverflow 的视频（YouTube）。 首先这道题的限制是： 没有互联网连接，受害人只能访问一个没有访问日志的静态网站； 弹窗等 exception 的内容不会提供给攻击者； 唯一一个 XSS 注入点：留言，有相对严格的长度限制与黑名单，但是可以用 " 来逃出字符串。 不过也给了提示： Bot 会允许任意弹窗。 弹窗对应的 JavaScript 代码是： 其中第二个参数 target 会设置新的窗口的 window.name。我们可以来试一下： 保存成 HTML 文件，然后打开（也可以 python -m http.server 然后访问，对这个例子效果是一样的）。然后可以看到： 现代浏览器的默认行为是不允许弹窗。这里允许弹窗，那么就会新建一个标签页，可以在 console 里面看一下这个标签页的 name： 可以看到就是我们设置的 name。而如果是正常打开的网站，那么 name 就是空字符串。所以，我们可以让 bot 在跳转的同时，在 name 里面带上我们的信息，而这个信息

Documented artifact:
>> window.name
<- "test"

### analysis: 更短的解答

以下采用了 @xmcp 的解，在此表示感谢。 这道题的攻击面事实上比上面所描述的更大。因为 updateElement() 的实现是这样的： 是 innerHTML 而不是 textContent，因此也可以插入任意的 HTML（而不仅仅是任意执行 JS 代码）。 一个例子是： 其中 "\74" 是 ""，因此最后会变成： 反映到 HTML 里面就是 ，浏览器解析后即： 而 URL 可以这么写： 于是会变成： onfocus 里面就是任意的 JS 了，只有 URI 长度会限制（但是 payload 一般也不会那么长）。作为参考，@xmcp 的 payload 如下： 以上也可以换成 之类的。 结合以上所说的 name，甚至还有更简单的 payload： 然后 name 里面放 HTML 即可。

```javascript
function updateElement(selector, html) {
    document.querySelector(selector).innerHTML = html;
}
```

**Expected:** \74a "+location+"\76
...
"+name+"

### analysis: 更短的解答 (command 2)

以下采用了 @xmcp 的解，在此表示感谢。 这道题的攻击面事实上比上面所描述的更大。因为 updateElement() 的实现是这样的： 是 innerHTML 而不是 textContent，因此也可以插入任意的 HTML（而不仅仅是任意执行 JS 代码）。 一个例子是： 其中 "\74" 是 ""，因此最后会变成： 反映到 HTML 里面就是 ，浏览器解析后即： 而 URL 可以这么写： 于是会变成： onfocus 里面就是任意的 JS 了，只有 URI 长度会限制（但是 payload 一般也不会那么长）。作为参考，@xmcp 的 payload 如下： 以上也可以换成 之类的。 结合以上所说的 name，甚至还有更简单的 payload： 然后 name 里面放 HTML 即可。

```javascript
updateElement("#comment", "你留下的评论：\74a "+location+"\76");
```

**Expected:** \74a "+location+"\76
...
"+name+"

### analysis: 更短的解答 (command 3)

以下采用了 @xmcp 的解，在此表示感谢。 这道题的攻击面事实上比上面所描述的更大。因为 updateElement() 的实现是这样的： 是 innerHTML 而不是 textContent，因此也可以插入任意的 HTML（而不仅仅是任意执行 JS 代码）。 一个例子是： 其中 "\74" 是 ""，因此最后会变成： 反映到 HTML 里面就是 ，浏览器解析后即： 而 URL 可以这么写： 于是会变成： onfocus 里面就是任意的 JS 了，只有 URI 长度会限制（但是 payload 一般也不会那么长）。作为参考，@xmcp 的 payload 如下： 以上也可以换成 之类的。 结合以上所说的 name，甚至还有更简单的 payload： 然后 name 里面放 HTML 即可。

Documented artifact:

**Expected:** \74a "+location+"\76
...
"+name+"

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/微积分计算小练习 2.0/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/微积分计算小练习%202.0/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
