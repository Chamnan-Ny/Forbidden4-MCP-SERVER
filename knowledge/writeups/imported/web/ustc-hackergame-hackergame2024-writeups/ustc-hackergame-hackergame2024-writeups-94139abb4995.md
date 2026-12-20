# GalaxySnail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F365869C9D5ED517`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/GalaxySnail/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/GalaxySnail/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

今年题目难度设置挺不错的。不过由于我知识和能力所限，今年的成绩不如前两年，得到了 4400 分、第 76 名。不过也还好，起码最后上榜了（

## Concept

今年题目难度设置挺不错的。不过由于我知识和能力所限，今年的成绩不如前两年，得到了 4400 分、第 76 名。不过也还好，起码最后上榜了（

## Objective

Reproduce the documented solution for GalaxySnail and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 第5题：每日论文太多了！
- 第6题：比大小王
- 第8题：不宽的宽字符
- 第9题：PowerfulShell

## Tools

curl, netcat, python, file, git, docker

## Phases

### analysis: 第5题：每日论文太多了！

没想到还能在论文 pdf 里面藏 flag，绝了.jpg 先在网页打开论文，用 CTRL-F 搜索 flag，发现定位到第 6 页的一张图上，尝试复制文字，发现这里写的是 flag here，那么 flag 肯定是藏在这里了，应该需要某种解析 pdf 的工具来找。然后我折腾了好半天，从之前在 ripgrep-all 听说的 poppler 里的 pdftotext，到之前在 av766981058 PDF里，到底都是些啥？这个视频学到的 mupdf 的 mutool clean -a -d，再到直接调用 PyMuPDF，也没找到什么线索。 然后在阅读 pymupdf 文档时发现可以导出 svg，于是打算导出成 svg 然后用 svg 编辑器（例如 inkscape）打开看看，发现其实 mutools 就可以转换： 把第 6 页转换成 svg，然后在 inkscape 中打开，点击藏有 flag 的那张图，右键，选择“图层与对象”： 然后发现是一个类似于浏览器审查元素的 UI，尝试隐藏一些对象，发现隐藏其中的 g668 即可去除 flag 的遮挡：

```bash
mutool convert -o foo.svg foo.pdf 6
```

### analysis: 第6题：比大小王

前端题，F12 阅读代码发现要比大小的数字存储在 state.values 当中，每个输入都会作为 "" 存储在一个数组里，并在结束时会把这个数组作为参数传递给 submit 函数提交结果。因此写几行代码自动完成这个工作即可： 直接粘贴到浏览器 console 中执行即可。不过需要等正式开始计时再运行，不然会“检测到时空穿越”。

```js
const inputs = []
for (const pair of state.values) {
    inputs.push(pair[0] > pair[1] ? ">" : "<")
}
console.log(inputs)
submit(inputs)
```

### analysis: 第8题：不宽的宽字符

官方题解也提到了，题目描述里有一句其实很不准确： 随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。 实际上这个代码基本不可能“随便找一个文件”就能测试无误的，绝大部分情况下都不能得到正确结果。 本题目是一个 Windows 程序，在 Windows 上的宽字符 wchar_t 编码总是小端序的 UTF-16，而窄字符 char 的编码则依赖于代码页（code page），比如在常见的简体中文系统上是 cp936，也就是 gbk 编码。因此本题目采用 wine 环境执行应该是为了获得一致的窄字符串编码。起初我还以为 wine 默认的 codepage 使用的窄字符编码是 latin-1，实际尝试了一下发现其实就是 UTF-8。 阅读代码，程序的逻辑其实并不复杂，就是从控制台读取一行窄字符串/字节串，然后把它当作 UTF-8 编码转换为宽字符，也就是转换为 UTF-16 编码，之后再把这个字符串直接当作窄字符串传递给 open 函数的文件名。这样的代码肯定是不能正常工作的，它把一串用 UTF-16 编码的缓冲区直接当作 UTF-8 来解释，这就是

```python
>>> b"theflag\0".decode("utf-16le")
'桴晥慬g'
>>> b"Z:\\theflag\0a".decode("utf-16le")
'㩚瑜敨汦条愀'
```

### exploitation: 第9题：PowerfulShell

很有趣的一道题，题目禁掉了大部分字符，而我们的目标就是通过这有限的字符来执行任意 shell 命令。先看看还有哪些字符能用，比如美元符号 $、下划线 _、加号减号 +-、等号 =、左右大括号和中括号 {}[]、反引号 、波浪符 ~，数字当中连数字 0 也禁了。 于是排列组合尝试一下这些字符能干些什么，我之前知道的有 $$ 能展开为 shell 的 pid，在本题环境中总是 7；$_ 能展开为上一条执行的命令，在本题中总是展开为 input。接下来经过尝试，发现了一些我以前不知道的，比如 $- 会展开为可用 set 命令来设置的选项，在题目中总是展开为 hB。另外本题环境中的 ~ 会展开为 /players。 然后我之前知道 shell 的 ${} 里面支持一些有趣的语法，比如 posix shell 就支持的 ${foo:-bar} 在变量为空的时候选择默认值之类的。经过一番尝试也没鼓捣出什么，就是发现 ${} 语法不能嵌套。搜索 bash 文档，搜到了一个字符串切片语法：${parameter:offset:length}，那就好了，如果可以切出 s 和 h 两个字母那么就能调用 s

```bash
__=~
${__: -1}${-: -2:-1}
cat /flag
```

### analysis: 窥视未知

阅读代码，发现有一个明显的 sql 注入，那么就注入一下看看能查询到些什么。因为能注入的语句用的是 fetchone 只返回查到的第一条结果，所以要看后面的就得加 LIMIT 1 OFFSET n 了。比如先看看 sqlite 数据库的 sqlite_master 表，看这个数据库里面有没有隐藏的表。在请求 URL 的 /view?conversation_id= 后面加上要注入的语句： 结果看到只有一个 messages 表： 不过这里有一个 shown 字段，题目代码里也能看到列出所有结果时限制了 where shown = true，那么就看看 shown = false 是什么结果： 第一眼没看出来有什么，于是再看看还有没有别的 shown = false 的条目，结果没有了，就这一条。然后才发现其实 flag 就在这个页面上了，只不过中间有一大堆空行，拉滚动条到最下面或者搜 flag 就行了。但是 F12 查看元素是不行的，因为太长了所以会折叠成省略号。 提交 flag 后，发现这个竟然是 flag2（

Documented artifact:
CREATE TABLE messages (id text primary key, title text, contents text, shown boolean)

**Expected:** foobar' UNION SELECT type, name FROM sqlite_master LIMIT 1 OFFSET 0; --
foobar' UNION SELECT name, sql FROM sqlite_master LIMIT 1 OFFSET 0; --

### analysis: 窥视未知 (command 2)

阅读代码，发现有一个明显的 sql 注入，那么就注入一下看看能查询到些什么。因为能注入的语句用的是 fetchone 只返回查到的第一条结果，所以要看后面的就得加 LIMIT 1 OFFSET n 了。比如先看看 sqlite 数据库的 sqlite_master 表，看这个数据库里面有没有隐藏的表。在请求 URL 的 /view?conversation_id= 后面加上要注入的语句： 结果看到只有一个 messages 表： 不过这里有一个 shown 字段，题目代码里也能看到列出所有结果时限制了 where shown = true，那么就看看 shown = false 是什么结果： 第一眼没看出来有什么，于是再看看还有没有别的 shown = false 的条目，结果没有了，就这一条。然后才发现其实 flag 就在这个页面上了，只不过中间有一大堆空行，拉滚动条到最下面或者搜 flag 就行了。但是 F12 查看元素是不行的，因为太长了所以会折叠成省略号。 提交 flag 后，发现这个竟然是 flag2（

Documented artifact:
foobar' or shown = false --

**Expected:** foobar' UNION SELECT type, name FROM sqlite_master LIMIT 1 OFFSET 0; --
foobar' UNION SELECT name, sql FROM sqlite_master LIMIT 1 OFFSET 0; --

### analysis: 千里挑一

查询一下 messages 表可见总共就是有 1000 条： 因此猜测 flag 应该是在某一个条目中，因此写一个脚本去遍历一遍搜索 flag。 点此查看代码

**Expected:** foobar' union select 1, sum(1) from messages --

### analysis: 题目 A

这个题很简单，手动补全就行了。我提及这个题主要是想说一下我用的工具，实际上就是 vim，但是开了一个配置，set list 来启用空白字符的高亮，我当时启用这个就是为了高亮行尾空格。不过默认情况下制表符会变成 \t，失去对齐了，所以还需要配置一下 listchars，我的配置如下： 这里的语法详见 vim 文档。 效果如下：

Documented artifact:
set list
set listchars=tab:→\ ,trail:\ ,extends:>,precedes:<,nbsp:⎵

### analysis: 14 - Easy

要获得这个 flag 只需要构造 pi - 2 和 pi - 8/3 的情况，题目已经给出了 pi - 2 的例子 4 * ((1-x2)(1/2) - (1-x))，它实际上相当于一个四分之一圆和一个一次函数： 在中学就学过一个平凡的包含 π 的定积分，就是在单位圆上从 0 到 1/2 的积分，它的值是 pi/12 + 3(1/2)/8，然后构造一个过 (1/2, √3/2) 点的一次函数，二者相减就可以了。 因为题目是在 0 到 1 区间上的积分，接着在 x 轴上缩放 2 倍，即可得到一个带有 pi/6 的表达式，再乘 6 即可。最终的答案是：

**Expected:** 6*((1-(x/2)**2)**(1/2) - 8/9 + (8/9-3**(1/2)/2)*x)

### analysis: 第15题：无法获得的秘密

很有趣的一道题，看各位参赛者各显神通太好玩了（ 本题只能通过键盘鼠标输入，那么很容易想到模拟键盘输入 base64 来传输文件；只能通过画面获得输出，我第一想到的是之前听说过一个比 QR code 效率更高的通过彩色视频传输数据的编码方案：cimbar，称能达到约 106 KB/s 的速率。不过看了一眼 README，它依赖 opencv，那就算了，还是 qrcode 吧。 先看看题目环境，F12 看到这个 noVNC 元素实际上是个 iframe，于是我干脆直接访问这个 iframe 的地址 http://{target_ip}:12010/static/noVNC/vnc.html 来操作。我以前还没用过 noVNC，先熟悉了一下操作，看到左边的设置里有个日志等级，那就把它开到 debug 级别。操作过程中能看到它打开了一个 websocket 连接，然后通过它来发送和接收数据，且在 F12 的 network 一栏能看到许多 jpg 图片，可见画面是通过 jpeg 编码发送来的。题目环境是个 xfce 桌面，有终端模拟器，可以用来执行命令以及看输出。按下键盘的时候 conso

```bash
mitmproxy --mode reverse:http://{target_ip}:12010/
```

### analysis: 第15题：无法获得的秘密 (command 2)

很有趣的一道题，看各位参赛者各显神通太好玩了（ 本题只能通过键盘鼠标输入，那么很容易想到模拟键盘输入 base64 来传输文件；只能通过画面获得输出，我第一想到的是之前听说过一个比 QR code 效率更高的通过彩色视频传输数据的编码方案：cimbar，称能达到约 106 KB/s 的速率。不过看了一眼 README，它依赖 opencv，那就算了，还是 qrcode 吧。 先看看题目环境，F12 看到这个 noVNC 元素实际上是个 iframe，于是我干脆直接访问这个 iframe 的地址 http://{target_ip}:12010/static/noVNC/vnc.html 来操作。我以前还没用过 noVNC，先熟悉了一下操作，看到左边的设置里有个日志等级，那就把它开到 debug 级别。操作过程中能看到它打开了一个 websocket 连接，然后通过它来发送和接收数据，且在 F12 的 network 一栏能看到许多 jpg 图片，可见画面是通过 jpeg 编码发送来的。题目环境是个 xfce 桌面，有终端模拟器，可以用来执行命令以及看输出。按下键盘的时候 conso

```js
const keysyms = (await import("/static/noVNC/core/input/keysym.js")).default
const keymap = {
    "A": keysyms.XK_A,
    ...
    "a": keysyms.XK_a,
    ...
    "0": keysyms.XK_0,
    ...
    "+": keysyms.XK_plus,
    "/": keysyms.XK_slash,
    "=": keysyms.XK_equal,
    "\n": keysyms.XK_Return,
    " ": keysyms.XK_space,
    ".": keysyms.XK_period,
    ">": keysyms.XK_greater,
    "-": keysyms.XK_minus,
}
const qrcode_pyz_zst = `\
KLUv/aRnewEARGAB+tKkKFTgUEScA/AP8oUhAImMY7BQBjbMgwJsmAMGMaMBgghIqqEtk7AtslJP
...
+bNpmTgzmCFlnzEiLsksazyQ4J3IFYz63ZKE+UlIu7EwsGr6Ul6xpUSAXHCAaG4EXQoAyf4L
`
async function sleep(ms) {
    await new Promise(resolve => setTimeout(resolve, ms))
}
async function press_key(c) {
    document.rfb.sendKey(keymap[c], null, true)
    await sleep(1)
    document.rfb.sendKey(keymap[c], null, false)
}
async function press_EOF() {
    document.rfb.sendKey(keysyms.XK_Control_L, null, true)
    await sleep(10)
    await press_key("d")
    await sleep(10)
    document.rfb.sendKey(keysyms.XK_Control_L, null, false)
}
async function type_string(str) {
    let count = 0
    for (const c of str) {
        await press_key(c)
        await sleep(1)
        if (c === "\n") {
            count += 1
            console.log(count)
        }
    }
}
await type_string("time cat >foo\n")
await sleep(500)
await type_string(qrcode_pyz_zst)
await sleep(500)
await press_EOF()
await sleep(500)
await type_string("base64 -d foo > qrcode.pyz.zst\n")
await sleep(500)
await type_string("unzstd qrcode.pyz.zst\n")
await sleep(500)
```

### analysis: 第15题：无法获得的秘密 (command 3)

很有趣的一道题，看各位参赛者各显神通太好玩了（ 本题只能通过键盘鼠标输入，那么很容易想到模拟键盘输入 base64 来传输文件；只能通过画面获得输出，我第一想到的是之前听说过一个比 QR code 效率更高的通过彩色视频传输数据的编码方案：cimbar，称能达到约 106 KB/s 的速率。不过看了一眼 README，它依赖 opencv，那就算了，还是 qrcode 吧。 先看看题目环境，F12 看到这个 noVNC 元素实际上是个 iframe，于是我干脆直接访问这个 iframe 的地址 http://{target_ip}:12010/static/noVNC/vnc.html 来操作。我以前还没用过 noVNC，先熟悉了一下操作，看到左边的设置里有个日志等级，那就把它开到 debug 级别。操作过程中能看到它打开了一个 websocket 连接，然后通过它来发送和接收数据，且在 F12 的 network 一栏能看到许多 jpg 图片，可见画面是通过 jpeg 编码发送来的。题目环境是个 xfce 桌面，有终端模拟器，可以用来执行命令以及看输出。按下键盘的时候 conso

```js
await type_string("split -b 2953 -d -a 3 /secret\n")
await sleep(500)
await type_string("ls\n")
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/GalaxySnail/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/GalaxySnail/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
