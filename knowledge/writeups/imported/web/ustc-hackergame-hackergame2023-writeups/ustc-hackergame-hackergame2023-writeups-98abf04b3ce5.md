# Xzonn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-623ABEF16FA92F66`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/Xzonn/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Xzonn/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

/*! Title: 中国科学技术大学第十届信息安全大赛个人题解 Author: Xzonn Date: 2023-11-04 License: CC-BY-NC-SA 4.0 async function setMove(x, y) { if (board[x][y] != 0) { return; } if (frozen) { return; } let url = window.location.href; // 获取当前 URL let data = { x: x, y: y }; // 设置要发送的数据 return fetch(url, { method: "POST", // 设置方法为 POST headers: { "Content-Type": "application/json", // 设置内容类型为 JSON }, body: JSON.stringify(data), // 将数据转换为 JSON 格式 }).catch(errorHandler); // ==UserScript== // @name New Userscript // @namespace http://tampermonkey.net/ // @version 0.1 // @description try to take over the world! // @author You // @match http://{target_ip}:10021/ // @grant none // @require https://code.jquery.com/jquery-3.7.1.min.js // ==/UserScript== (function() { setInterval( () => $(".fakeqq-messagebubble span").each((a, b) => { if (b.innerText.match(/hack\[[a-z]+\]/)) { $(b).click(); } }), 100 ); POST / HTTP/1.1\r

## Concept

/*! Title: 中国科学技术大学第十届信息安全大赛个人题解 Author: Xzonn Date: 2023-11-04 License: CC-BY-NC-SA 4.0 async function setMove(x, y) { if (board[x][y] != 0) { return; } if (frozen) { return; } let url = window.location.href; // 获取当前 URL let data = { x: x, y: y }; // 设置要发送的数据 return fetch(url, { method: "POST", // 设置方法为 POST headers: { "Content-Type": "application/json", // 设置内容类型为 JSON }, body: JSON.stringify(data), // 将数据转换为 JSON 格式 }).catch(errorHandler); // ==UserScript== // @name New Userscript // @namespace http://tampermonkey.net/ // @version 0.1 // @description try to take over the world! // @author You // @match http://{target_ip}:10021/ // @grant none // @require https://code.jquery.com/jquery-3.7.1.min.js // ==/UserScript== (function() { setInterval( () => $(".fakeqq-messagebubble span").each((a, b) => { if (b.innerText.match(/hack\[[a-z]+\]/)) { $(b).click(); } }), 100 ); POST / HTTP/1.1\r

## Objective

Reproduce the documented solution for Xzonn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, pwntools, file, git, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
大佬太多了，不打算多写了没忍住，还是写了。[写都写了](https://xzonn.top/posts/Hackergame-2023-Writeups.html)，还是发出来吧。[“JSON ⊂ YAML?”](#json--yaml)（可能）是非预期解。

## Web
### Hackergame 启动
> [题面和官方题解](https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/master/official/Hackergame%20%E5%90%AF%E5%8A%A8/)

祖传题，打开页面之后随便录制一下然后提交，查看地址栏：

把“similarity=0”改成“similarity=100”，提交，得到flag。

### 更深更暗
> [题面和官方题解](https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/master/official/%E6%9B%B4%E6%B7%B1%E6%9B%B4%E6%9A%97/)

打开网页，直接Ctrl + A全选复制，然后粘贴到随便一个编辑框得到flag。

### 赛博井字棋
> [题面和官方题解](https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/master/official/%E8%B5%9B%E5%8D%9A%E4%BA%95%E5%AD%97%E6%A3%8B/)

打开链接发现是下井字棋，但是井字棋没有必胜策略，手动下了好几局都没赢过对方。被[GeekGame](https://xzonn.top/posts/PKU-Geek-Game-3rd-Writeups.html#emoji-wordle)影响，考虑到这题分类是“web”，猜测是要改Cookie，打开Cookie是类似于jwt的格式，可以Base64解码，但是编辑完之后会报错，应该是做了签名，所以行不通。

一个偶然的机会，我打开控制台，尝试点击对方已有的棋子，发现控制台报错。定位到相关的函数发现：

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
也就是说如果棋盘上的格子已经有棋子了，就不会发送请求。于是直接把第一个return注释掉，然后保存（Chrome的控制台已经这么智能了吗），再点一下，发现对方的棋子被我覆盖了？好家伙，这样就直接能连成一条线了，得到flag。

### 组委会模拟器
> [题面和官方题解](https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/master/official/%E7%BB%84%E5%A7%94%E4%BC%9A%E6%A8%A1%E6%8B%9F%E5%99%A8/)

点进去之后打开控制台，发现所有的消息都是一开始就已经获取的，只不过需要按照一定的延时显示出来，而每点击一次消息模拟撤回就会发送一条请求。懒得拿Python写了，直接上UserScript：

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
等消息跑完得到flag。

### HTTP 集邮册
> [题面和官方题解](https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/master/official/HTTP%20%E9%9B%86%E9%82%AE%E5%86%8C/)

#### Flag 1&Flag 3
这题很有意思，分别需要收集5种和12种HTTP状态码。虽然HTTP状态码很多，但是想要从一个默认配置的nginx服务器里面搞到这么多状态码就不是很容易了。收集完成后得到flag 1和flag 3。

##### 100 Continue
查找417的资料时发现的，添加“Expect: 100-continue”一行：

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** ##### 200 OK
最简单的状态码，只需要发送默认请求即可：

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** ##### 206 Partial Content
需要加“Range”头：

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** ##### 304 Not Modified
和缓存有关，从上面的200结果得到ETag和最后修改时间，然后放到请求里：

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/Xzonn/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Xzonn/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
