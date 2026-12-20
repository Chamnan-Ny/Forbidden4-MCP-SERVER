# 012345678901234567890123

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40D2B07CA99499D6`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/GalaxySnail/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/GalaxySnail/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

这是我第四次参加 hacker game。今年的题目感觉相比往年难度两极化更严重一些，简单题很多，但再往上的难度又普遍很难，相对缺少中等难度的题。~~直观感觉就是很卷（）~~ 从排行榜来看，前百名做出来的题目都普遍集中，应该不是我一个人的错觉（ 本次参赛我大部分时间都不在榜上，还担心今年没法上榜，不过好在最后还是做到了 4750 分、第 44 名，其实有点意外（

## Concept

这是我第四次参加 hacker game。今年的题目感觉相比往年难度两极化更严重一些，简单题很多，但再往上的难度又普遍很难，相对缺少中等难度的题。~~直观感觉就是很卷（）~~ 从排行榜来看，前百名做出来的题目都普遍集中，应该不是我一个人的错觉（ 本次参赛我大部分时间都不在榜上，还担心今年没法上榜，不过好在最后还是做到了 4750 分、第 44 名，其实有点意外（

## Objective

Reproduce the documented solution for 012345678901234567890123 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 第5题：赛博井字棋
- 第6题：奶奶的睡前 flag 故事
- 第6题：奶奶的睡前 flag 故事 (command 2)
- 第6题：奶奶的睡前 flag 故事 (command 3)

## Tools

curl, python, file, tcpdump, hashcat, john, git, docker, sage

## Phases

### analysis: 第5题：赛博井字棋

如官方题解所说，这道题比较考验脑洞。打开浏览器 F12，在 Network 一栏可以看到落子时是向网站发送一个 POST 请求，带上坐标 x 和 y 的 json，然后服务器返回落子后的棋盘数组，这意味着对方落子的逻辑是在后端完成的。 阅读了前端源码，想了好半天还是没有头绪，去观察 jwt 并试图修改，发现这个 jwt 其实是安全的。后来想到能不能把棋子下在棋盘外面，尝试后发现不行。再之后突然脑子灵光一闪，想到能不能覆盖掉对方已经下过的棋子，于是成功。 在 console 中执行的代码是：

```js
await fetch(window.location.href, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({x: 0, y: 0})
})
```

### flag_recovery: 第6题：奶奶的睡前 flag 故事

又巧了，这题我听说过.jpg x2 之前就听说 Google 和微软这对“卧龙凤雏”一人搞了一个重大漏洞，都是编辑截图时直接在原文件上覆盖，导致旧文件数据没有清除，从而会泄露原始文件的数据。编辑了，但没完全编辑。甚至后来B站上也有一个视频介绍了这件事：av698750249。 其中 Google 这个漏洞是 CVE-2023-21036，当时也是上了 Hacker News 热门：Exploiting aCropalypse: Recovering truncated PNGs（原文地址）。 这篇文章中提到，这是由于一个 Android 中的极为逆天的 API 设计：不论是C语言还是常见的大多数编程语言中，打开文件的 open 函数可以传递各种打开模式，比如常见的写入打开是 "w"，这种写入模式下，在打开文件时首先会清空文件（也称为“截断”，truncate），这样写入的数据一定是干净的，文件中不会残留旧数据。而从 Android 10 开始，ParcelFileDescriptor.parseMode) 函数的 "w" 模式不再会清空文件，反而表现得像 "r+" 模式，写入的时候直接

Documented artifact:
就能获得恢复出的数据，拿到 flag。

## 第7题：组委会模拟器

打开 F12 的 Network 一栏，可以看到向 `/api/getMessages` 发送了一个 POST 请求，返回了每条消息的时间戳和内容。点击撤回一条消息，发现向 `/api/deleteMessage` 发送了一个 POST 请求，json 中带上了消息的 id，观察发现是消息在上面返回的数据中的数组索引。在最后结束后会向 `/api/getflag` 发送 POST 请求。其它都是在前端实现的，没有别的网络请求。

于是可以知道这是一道写脚本发送请求的题，只需要获取到每条消息，然后在指定的时间发送请求删掉被正则表达式 `hack\[\w+\]` 匹配的消息即可，最后获取 flag。伪代码如下：

**Expected:** 要注意这里 API 返回的每条消息的时间是相对于最开始的时间，而不是相对于上一条消息的时间。所以这里一个要点是实现 `sleep_until` 函数。比如：
...
我使用的是 python 异步库 [trio](https://trio.readthedocs.io/en/latest/)，这个库自身就提供了一个 `trio.sleep_until` 函数。

另外本题的 API 实际上还返回了一个服务器的开始时间，但因为本地和服务器时间可能没对准，比如我这里差了好几秒，所以就直接忽略了这个时间。因为收到 API 响应之后肯定已经在这个开始时间之后了，而本题撤回消息给了 3 秒的余量，所以完全没有问题。就是要注意 HTTP 需要支持 Keep-Alive，否则每次都重新建立 TCP 连接很容易超时。

另外，本题还有一个特殊的地方，可能是今年和往年不同，没法向题目发送带 `?token=...` 的请求来登录，只能从浏览器中复制 session cookie。

[点此查看完整代码](./src/q07_组委会模拟器.py)

## 第8题：虫

这题说使用了一种国际空间站使用的通过声音传输图片的方式。搜索 `international space station transfer picture via sound`，搜到了一个油管视频：[How to get pictures from the International Space Station via amateur radio](https://www.youtube.com/watch?v=HtC-BPcMruA)，视频中给出了一段音频，听上去和本题给的音频非常相似，那就没错了。视频中提到这种技术叫做 SSTV（	slow scan television），于是找一种 sstv 音频转图片的库或者应用程序就行了。

搜到了一个 [sstv-decoder-server](https://github.com/kuresaru/sstv-decoder-server)，不过这是个服务器。看到它是 fork 自[另一个仓库](https://github.com/colaclanth/sstv)，点进去发现刚好就是一个我们想要的脚本。于是按照 README 的指南用 pip 安装这个库，就可以解决了。
...
然后我们查看当前的提交对象：
...
这里的第一行就是仓库根目录的 tree 对象的哈希。我们接着查询它：
...
可以看到我们刚才提交的文件都在这里。`blob` 表示这是一个文件，`tree` 表示这是一个子目录，我们需要继续 `cat-file` 这个子目录才能看到子目录中引用的文件。
...
接着查询文件内容：
...
接下来提取所有 object 文件的 hash：
...
之后

### flag_recovery: 第6题：奶奶的睡前 flag 故事 (command 2)

又巧了，这题我听说过.jpg x2 之前就听说 Google 和微软这对“卧龙凤雏”一人搞了一个重大漏洞，都是编辑截图时直接在原文件上覆盖，导致旧文件数据没有清除，从而会泄露原始文件的数据。编辑了，但没完全编辑。甚至后来B站上也有一个视频介绍了这件事：av698750249。 其中 Google 这个漏洞是 CVE-2023-21036，当时也是上了 Hacker News 热门：Exploiting aCropalypse: Recovering truncated PNGs（原文地址）。 这篇文章中提到，这是由于一个 Android 中的极为逆天的 API 设计：不论是C语言还是常见的大多数编程语言中，打开文件的 open 函数可以传递各种打开模式，比如常见的写入打开是 "w"，这种写入模式下，在打开文件时首先会清空文件（也称为“截断”，truncate），这样写入的数据一定是干净的，文件中不会残留旧数据。而从 Android 10 开始，ParcelFileDescriptor.parseMode) 函数的 "w" 模式不再会清空文件，反而表现得像 "r+" 模式，写入的时候直接

Documented artifact:
## 第9题：JSON ⊂ YAML?

yaml 是我非常不喜欢的一个格式，甚至比 xml 更不喜欢。它字符串值省略引号的语法非常容易混淆，到处都是坑。而“json 是 yaml”的子集也是个流传甚广的谣言了。我之前就在 Hacker News 看过[一篇文章](https://news.ycombinator.com/item?id=31406473)（[原文链接](https://john-millikin.com/json-is-not-a-yaml-subset)），给出了明确的例子说 yaml 不是 json 的超集。

### JSON ⊄ YAML 1.1

上面的文章提到，yaml 1.1 与 json 解析浮点数的语法不同，直接把文章给出的例子 `{"a": 1e2}` 贴上去即可。

### JSON ⊄ YAML 1.2

这题费了我一番功夫。上面的文章并没有否定 yaml 1.2 是 json 超集的说法，只是说 yaml 解析器为了向后兼容性默认使用 yaml 1.1，除非开头注释说明了要用 yaml 1.2。Hacker News 的讨论里也没有对 yaml 1.2 兼容 json 提出异议。但本题目使用的 ruamel 解析器默认使用的就是 yaml 1.2。

于是我去搜搜 ruamel 的 issue，看看有没有人提到 ruamel 与 json 的不兼容性。搜到了一个 [Tab-indented JSON should be valid YAML with 1.2 spec](https://sourceforge.net/p/ruamel-yaml/tickets/447/)，但是它需要用到多行字符串，而本题目只接受单行。

尝试在一行中包含 `\t` 发现会让 yaml 1.1 报错，这才发现本题目要求让 yaml 1.2 报错的同时 yaml 1.1 不报错，这是个比较头疼的问题。我之后又搜了很多关于 yaml 1.2 与 json 之间不兼容性的资料，其中提到的比如键长度不能超过 1024 之类的，也都会在 yaml 1.1 上报错。

最后实在没有办法，我找了一个 json 的测试套件：[JSONTestSuite](https://github.com/nst/JSONT

**Expected:** 要注意这里 API 返回的每条消息的时间是相对于最开始的时间，而不是相对于上一条消息的时间。所以这里一个要点是实现 `sleep_until` 函数。比如：
...
我使用的是 python 异步库 [trio](https://trio.readthedocs.io/en/latest/)，这个库自身就提供了一个 `trio.sleep_until` 函数。

另外本题的 API 实际上还返回了一个服务器的开始时间，但因为本地和服务器时间可能没对准，比如我这里差了好几秒，所以就直接忽略了这个时间。因为收到 API 响应之后肯定已经在这个开始时间之后了，而本题撤回消息给了 3 秒的余量，所以完全没有问题。就是要注意 HTTP 需要支持 Keep-Alive，否则每次都重新建立 TCP 连接很容易超时。

另外，本题还有一个特殊的地方，可能是今年和往年不同，没法向题目发送带 `?token=...` 的请求来登录，只能从浏览器中复制 session cookie。

[点此查看完整代码](./src/q07_组委会模拟器.py)

## 第8题：虫

这题说使用了一种国际空间站使用的通过声音传输图片的方式。搜索 `international space station transfer picture via sound`，搜到了一个油管视频：[How to get pictures from the International Space Station via amateur radio](https://www.youtube.com/watch?v=HtC-BPcMruA)，视频中给出了一段音频，听上去和本题给的音频非常相似，那就没错了。视频中提到这种技术叫做 SSTV（	slow scan television），于是找一种 sstv 音频转图片的库或者应用程序就行了。

搜到了一个 [sstv-decoder-server](https://github.com/kuresaru/sstv-decoder-server)，不过这是个服务器。看到它是 fork 自[另一个仓库](https://github.com/colaclanth/sstv)，点进去发现刚好就是一个我们想要的脚本。于是按照 README 的指南用 pip 安装这个库，就可以解决了。
...
然后我们查看当前的提交对象：
...
这里的第一行就是仓库根目录的 tree 对象的哈希。我们接着查询它：
...
可以看到我们刚才提交的文件都在这里。`blob` 表示这是一个文件，`tree` 表示这是一个子目录，我们需要继续 `cat-file` 这个子目录才能看到子目录中引用的文件。
...
接着查询文件内容：
...
接下来提取所有 object 文件的 hash：
...
之后

### flag_recovery: 第6题：奶奶的睡前 flag 故事 (command 3)

又巧了，这题我听说过.jpg x2 之前就听说 Google 和微软这对“卧龙凤雏”一人搞了一个重大漏洞，都是编辑截图时直接在原文件上覆盖，导致旧文件数据没有清除，从而会泄露原始文件的数据。编辑了，但没完全编辑。甚至后来B站上也有一个视频介绍了这件事：av698750249。 其中 Google 这个漏洞是 CVE-2023-21036，当时也是上了 Hacker News 热门：Exploiting aCropalypse: Recovering truncated PNGs（原文地址）。 这篇文章中提到，这是由于一个 Android 中的极为逆天的 API 设计：不论是C语言还是常见的大多数编程语言中，打开文件的 open 函数可以传递各种打开模式，比如常见的写入打开是 "w"，这种写入模式下，在打开文件时首先会清空文件（也称为“截断”，truncate），这样写入的数据一定是干净的，文件中不会残留旧数据。而从 Android 10 开始，ParcelFileDescriptor.parseMode) 函数的 "w" 模式不再会清空文件，反而表现得像 "r+" 模式，写入的时候直接

Documented artifact:
另外我非常推荐看看这篇文章：[What is in that .git directory?](https://blog.meain.io/2023/what-is-in-dot-git/)

所以这就有了一个思路，遍历整个 git 仓库中所有 blob 类型的对象，即使一个对象没有被任何 tree 对象引用，这样搜索也能让它无处遁形。

不过，实际上还要稍微复杂一点。很明显，git 的这种存储方式效率较低，即使 git 实际存储的时候每个文件都被 deflate 算法压缩过，一旦一个较大的文件有小修改，也需要把整个文件重新存储一次。所以 git 中还有一种 pack 格式，用来将多个对象打包在一起，一起压缩，这样压缩算法能够利用多个文件之间的冗余，更有效地压缩。

本题目下发的 git 仓库就有这样的 pack 文件。所以我们首先需要把 pack 文件解包成常规的 object 文件，这样才能遍历。经搜索，[一个 StackOverflow 回答](https://stackoverflow.com/questions/16972031/how-to-unpack-all-objects-of-a-git-repository)中提到，git 有一个 [`git unpack-objects`](https://git-scm.com/docs/git-unpack-objects) 命令，正是我们需要的。

根据上面文档的说法，这个命令不会解包在 git 仓库中已存在的文件，所以我们需要把 pack 文件移动出来然后再解包：

**Expected:** 要注意这里 API 返回的每条消息的时间是相对于最开始的时间，而不是相对于上一条消息的时间。所以这里一个要点是实现 `sleep_until` 函数。比如：
...
我使用的是 python 异步库 [trio](https://trio.readthedocs.io/en/latest/)，这个库自身就提供了一个 `trio.sleep_until` 函数。

另外本题的 API 实际上还返回了一个服务器的开始时间，但因为本地和服务器时间可能没对准，比如我这里差了好几秒，所以就直接忽略了这个时间。因为收到 API 响应之后肯定已经在这个开始时间之后了，而本题撤回消息给了 3 秒的余量，所以完全没有问题。就是要注意 HTTP 需要支持 Keep-Alive，否则每次都重新建立 TCP 连接很容易超时。

另外，本题还有一个特殊的地方，可能是今年和往年不同，没法向题目发送带 `?token=...` 的请求来登录，只能从浏览器中复制 session cookie。

[点此查看完整代码](./src/q07_组委会模拟器.py)

## 第8题：虫

这题说使用了一种国际空间站使用的通过声音传输图片的方式。搜索 `international space station transfer picture via sound`，搜到了一个油管视频：[How to get pictures from the International Space Station via amateur radio](https://www.youtube.com/watch?v=HtC-BPcMruA)，视频中给出了一段音频，听上去和本题给的音频非常相似，那就没错了。视频中提到这种技术叫做 SSTV（	slow scan television），于是找一种 sstv 音频转图片的库或者应用程序就行了。

搜到了一个 [sstv-decoder-server](https://github.com/kuresaru/sstv-decoder-server)，不过这是个服务器。看到它是 fork 自[另一个仓库](https://github.com/colaclanth/sstv)，点进去发现刚好就是一个我们想要的脚本。于是按照 README 的指南用 pip 安装这个库，就可以解决了。
...
然后我们查看当前的提交对象：
...
这里的第一行就是仓库根目录的 tree 对象的哈希。我们接着查询它：
...
可以看到我们刚才提交的文件都在这里。`blob` 表示这是一个文件，`tree` 表示这是一个子目录，我们需要继续 `cat-file` 这个子目录才能看到子目录中引用的文件。
...
接着查询文件内容：
...
接下来提取所有 object 文件的 hash：
...
之后

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/GalaxySnail/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/GalaxySnail/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
