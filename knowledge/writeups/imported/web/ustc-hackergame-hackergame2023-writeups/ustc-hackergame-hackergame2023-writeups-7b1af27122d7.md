# Hackergame2023 个人题解/复盘

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B57BC5739316532B`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/Lysithea/readme.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Lysithea/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

flag2（我的P）非官方预期解 iptable和防火墙。挺喜欢的一个题，第一次让非科班出身的我认真学了一下TCP/IP报文协议和三次握手。 作为考底层网络协议的题，首先要找到趁手的工具，配置环境。BurpSuite原生不支持TCP协议抓包修改，有个插件好像是能做到这一点但是还是抓不到TCP包，折腾了很久放弃。期间我还查到一个用原生socket库手搓的改IP包的库，TCP包要自己手写，一看就不怎么靠谱。最后查到scapy这个框架可以拿来做底层网络的发包，当然是需要sudo权限的，使用也算便利，文档虽然写的不怎么样但是stackoverflow还是能搜到一些初级问题的答案。然后，我还用了wireshark辅助抓包，因为不太会用scapy，好像有些包的返回内容抓不到，但是wireshark可以全抓了。 然后需要读懂题目的要求，即iptable filter的配置。注意iptable里报文是相对于IP头的，而IP包的载荷是TCP头，TCP的载荷才是HTTP报文。第一问和第三问是strings模块，匹配对应字符串是否在报文中出现。第二问的u32语法则比较晦涩，在Claude和Google帮助下，我了解到这是一种基于四个字节固定位置匹配的语法，这一套连招可以精准读出IPV4包长度和TCP包长度，并精准匹配到HTTP报文的第一个字节。 flag1用strings匹配报文里不能含有【POST】。不需要知道TCP协议的细节，只需要知道各个协议层之间是解耦的就可以了。所谓的【粘包】【分包】的问题，即一个TCP包里可能只包含HTTP包的一部分，甚至一个包的结尾+第二个包的开头，甚至包的顺序还可以因

## Concept

flag2（我的P）非官方预期解 iptable和防火墙。挺喜欢的一个题，第一次让非科班出身的我认真学了一下TCP/IP报文协议和三次握手。 作为考底层网络协议的题，首先要找到趁手的工具，配置环境。BurpSuite原生不支持TCP协议抓包修改，有个插件好像是能做到这一点但是还是抓不到TCP包，折腾了很久放弃。期间我还查到一个用原生socket库手搓的改IP包的库，TCP包要自己手写，一看就不怎么靠谱。最后查到scapy这个框架可以拿来做底层网络的发包，当然是需要sudo权限的，使用也算便利，文档虽然写的不怎么样但是stackoverflow还是能搜到一些初级问题的答案。然后，我还用了wireshark辅助抓包，因为不太会用scapy，好像有些包的返回内容抓不到，但是wireshark可以全抓了。 然后需要读懂题目的要求，即iptable filter的配置。注意iptable里报文是相对于IP头的，而IP包的载荷是TCP头，TCP的载荷才是HTTP报文。第一问和第三问是strings模块，匹配对应字符串是否在报文中出现。第二问的u32语法则比较晦涩，在Claude和Google帮助下，我了解到这是一种基于四个字节固定位置匹配的语法，这一套连招可以精准读出IPV4包长度和TCP包长度，并精准匹配到HTTP报文的第一个字节。 flag1用strings匹配报文里不能含有【POST】。不需要知道TCP协议的细节，只需要知道各个协议层之间是解耦的就可以了。所谓的【粘包】【分包】的问题，即一个TCP包里可能只包含HTTP包的一部分，甚至一个包的结尾+第二个包的开头，甚至包的顺序还可以因

## Objective

Reproduce the documented solution for Hackergame2023 个人题解/复盘 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 网页XSS漏洞
- 网页XSS漏洞 (command 2)
- 跨域XSS + 结果返回
- 逆向工程不需要F5

## Tools

ghidra

## Phases

### analysis: 网页XSS漏洞

首先开始挖网站上的漏洞，做题页面没有东西，结果页面有个评论区功能，只能留25个字符，并且过滤了一大堆字符。本来想讲讲思路的，不过想来还是直接把我当时做的笔记直接放上来比较有节目效果（ 到这一步就有两个分支思路了： 利用反斜杠转义功能制造通用XSS。市面上能见到最短的有效载荷是这个：，但问题在于尖括号和圆括号被过滤了，尽管我们可以用\74svg/onload=eval\50name\51\76这样的8进制语法绕过，但很不幸还是太长了。 利用"+ +"结构截断字符串，注入JS代码。有很多有意思的变量可以用，比如document["cookie"]可以直接读出来放在页面上，比如name全局变量，可以在window.open时指定。location["hash"]变量，可以在URL的#后面插入内容来指定。只可惜这种方法里面调用函数是不行的，因为离开字符串环境就不能用反斜杠转义了，括号打不出来，也就没法用"+eval(name)+"这种手段执行代码了。 等下，如果我把两种方法结合起来用，阁下将如何应对？ 在评论区注入"+name+"， 在window.open创建漏洞网站的窗口时，指定name如

```js
- 按上一届，后台可能是uWSGI？
- 反斜杠可以转义
- 单个双引号会报错，说明整个是双引号括起来的？
    - "+"注入，后台不会eval了吧？
    - 1"*2+"2，会得到NaN2
    - "+url_for+"，会出现只有第二行加载中（运行时报错？）
    - "["__name__"]+" 出undefined
    - 23"||7+" 会去除前面的"你的评论"的提示
    - "+{a:12}+" 会出[object Object]，基本确定是js解释器，有window，document
        - 这好像是我自己的浏览器解释器啊？
        - 拿cookie payload: "+document["cookie"]+"
- md破案了，模板是：
updateElement("#comment", "你留下的评论：{{input}}");
```

### analysis: 网页XSS漏洞 (command 2)

首先开始挖网站上的漏洞，做题页面没有东西，结果页面有个评论区功能，只能留25个字符，并且过滤了一大堆字符。本来想讲讲思路的，不过想来还是直接把我当时做的笔记直接放上来比较有节目效果（ 到这一步就有两个分支思路了： 利用反斜杠转义功能制造通用XSS。市面上能见到最短的有效载荷是这个：，但问题在于尖括号和圆括号被过滤了，尽管我们可以用\74svg/onload=eval\50name\51\76这样的8进制语法绕过，但很不幸还是太长了。 利用"+ +"结构截断字符串，注入JS代码。有很多有意思的变量可以用，比如document["cookie"]可以直接读出来放在页面上，比如name全局变量，可以在window.open时指定。location["hash"]变量，可以在URL的#后面插入内容来指定。只可惜这种方法里面调用函数是不行的，因为离开字符串环境就不能用反斜杠转义了，括号打不出来，也就没法用"+eval(name)+"这种手段执行代码了。 等下，如果我把两种方法结合起来用，阁下将如何应对？ 在评论区注入"+name+"， 在window.open创建漏洞网站的窗口时，指定name如

### analysis: 跨域XSS + 结果返回

接下来还有两大难点需要解决： 漏洞网站在web上，而我们的网页挂载在localhost上，两者处于不同的源。因此基于浏览器的同源安全策略，不能用window, iframe等直接访问对方DOM内容，用fetch/XHR访问时不能携带cookie 本题的bot没有回显，没有外网，唯一的输出通道就是漏洞网站本身，而bot和我们处于不同的session，它对网站的修改我们是看不到的（甚至于一开始我都不知道bot的session是不是真的和我们不一样，也许id参数会给它一样的session也说不定呢） 首先解决跨域的问题。跨域通信有很多奇技淫巧，但是最正统的方法应该还是postMessageAPI，可以向对方发送一段字符串，对方可以监听message事件后用一个回调函数处理这个发送的字符串。这个通信是双向的，父窗口可以用window.open返回对象访问子窗口，而子窗口也可以用window.opener返回父窗口。为了方便调试，我实现了一个shell的功能，子窗口直接eval父窗口的命令，然后把结果返回去。因为后续命令会包含fetch等异步函数，所以这个shell也必须是一个异步的。我的实现如

```js
// 把回车缩进去掉变成一行塞到URL的#后面
w=window.opener;
window.addEventListener("message",(e)=>{
    console.log(e.data);
    eval("async ()=>{"+e.data+"}")().then(
        m=>w.postMessage(m, "*")
    )});
w.postMessage("OK:web","*");
```

### analysis: 逆向工程不需要F5

标题是假的，F5还是用的，只是不能只用F5（ghidra用户表示F5是什么？）。 附件解压出来16个dll已经感觉非常重量级了，把main.exe拖进ghidra看着反编译的代码，大脑原地死机 与之相对，程序执行流程非常简单，只有一次输入（容易找到是个vscanf），输入长度是0x26并满足flag格式要求（第一个if之前的两个函数，还是可以勉强看懂的，后面就看不懂了） 直接硬上是非常愚蠢的行为，这个程序很明显用了控制流平坦化的混淆思想，把程序拆到16个DLL里去运行。所以接下来开始去平坦化，我的思路非常简单粗暴，就是把汇编复制出来（具体来说我是直接复制python byte strings然后让pwntools帮我反汇编），加上跳转label并修改掉跳转目标，然后把所有的CALL替换成对应的代码（把CALL, ret和导入CALL地址的几个指令去掉）。整个过程持续3个小时，极其折磨，这是我的成果。如果程序再复杂点，我可能就得考虑写自动化工具了（不过不懂DLL要怎么取符号表和偏移，pwntools对windows支持不好，也是一种折磨）。 成形的程序直接dump进二进制文件里，再丢进g

```c
for (local_160 = 0; local_160 > 0x40,0) + uVar1 * ((longlong)uVar4 >> 0x3f) + uVar2 * uVar4;
    }
  }
```

### analysis: O(1)用户登录系统

因为题目背景设定比较有趣所以做起来不困的一个math/Crypto（？） 从没听过merkle tree，仔细读了一遍源码直呼思路巧妙。这实际上是一个二叉树，对于所有输入条目，在二叉树的所有叶子节点存储hash值，然后每个父节点由两个子节点的hash值按序排列后hash得到，直到根节点，然后记录根节点，把每个用户到根节点一路所有兄弟节点的hash连起来作为key返回。验证的时候，如果明文和hash是一致的，那么对明文取hash之后，按key的hash一路hash过去，一定能得到根节点hash。（当然我觉得这个是假的O(1)，毕竟用户越多树也越长，计算散列的时间是O(logN)的） 这种基于hash的安全系统，最怕的就是碰撞攻击，也就是两个不同的数据得到相同的hash。具体到这个题，我们会发现一个漏洞：这个树并没有验证我们token的长度是否相同，即我们可以给出高度和树不同的hash。所以如果我们要伪造一个不存在于用户列表的admin用户，无非就是两种思路：向上伪造，向下伪造。 向上伪造：找到两个合法的用户名密码串A,B，使得$H(A).H(B)$是一个合法的用户名:密码串，且用户名为a

**Expected:** admin:Lysithea5a76f79c775b11eea0b19c29762f6781
admin:Lysitheae8f590aa775b11eea53a9c29762f6781

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/Lysithea/readme.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Lysithea/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
