# 中国科学技术大学第十届信息安全大赛非官方题解暨吐槽（Ishisashi 篇）

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E1DF0097E911C14`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/Ishisashi/memo.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Ishisashi/memo.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

一开始尝试内录，无果，猜想是把相似度 POST 过去的。于是打开 Fiddler 把 similarity 改成 114514，顺利通过。 但其实我赛后才知道它不是 POST，而是 GET，所以直接浏览器地址栏就可以改……

## Concept

一开始尝试内录，无果，猜想是把相似度 POST 过去的。于是打开 Fiddler 把 similarity 改成 114514，顺利通过。 但其实我赛后才知道它不是 POST，而是 GET，所以直接浏览器地址栏就可以改……

## Objective

Reproduce the documented solution for 中国科学技术大学第十届信息安全大赛非官方题解暨吐槽（Ishisashi 篇） and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- \[web\] 更深更暗
- \[web\] 组委会模拟器
- \[general\] JSON ⊂ YAML?
- \[general\] Git? Git!

## Tools

python, file, john, git, docker

## Phases

### analysis: \[web\] 更深更暗

修改 static/main.js：

```javascript
async function getFlag(token) {
        // Generate the flag based on user's token
        let hash = CryptoJS.SHA256(`dEEper_@nd_d@rKer_${token}`).toString();
        console.log(`<REDACTED_FLAG>
        return `<REDACTED_FLAG>
    }
```

### analysis: \[web\] 组委会模拟器

谢谢出题人，已经练出超高手速了（？） （↑见 bandicam 2023-10-29 00-28-37-734.mp4） ——真的是手点的吗？ 之前写过个把 Twitter 文本语文设定置零的脚本，感觉改改就能用。

```javascript
// ==UserScript==
// @name         组委会模拟器
// @namespace    https://github.com/mrhso
// @version      0.1919810
// @description  想被大（略）售人强（略）了啊嗯
// @author       Ishisashi
// @match        http://{target_ip}:10021/*
// @grant        none
// ==/UserScript==

(function() {
    'use strict';

    let observer = new MutationObserver(() => {
        let messages = document.getElementsByClassName('fakeqq-message left-chat');
        for (let message of messages) {
            let box = message.childNodes[1].childNodes[1];
            if (box.innerText.match(/hack\[[a-z]+\]/gu)) {
                box.click();
            };
        };
    });

    observer.observe(document.body, { attributes: true, childList: true, subtree: true });
})();
```

### analysis: \[general\] JSON ⊂ YAML?

直接 Google 搜寻 JSON is not a YAML subset 立刻就能看到一篇文章。 而在 YAML 1.2 中似乎不允许重复 Key，因此…… 甚至可以卷一点，用 13 字符解决这题！

**Expected:** {"a": 1e2}
...
{"a": 1e2, "a": 1e2}
...
{"":0,"":1e2}

### analysis: \[general\] Git? Git!

其实直接用百度搜「git 丢失 commit 还原」第一个就是 git reflog 啊嗯（

Documented artifact:
ea49f0c (HEAD -> main) HEAD@{0}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{1}: reset: moving to HEAD~
505e1a3 HEAD@{2}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{3}: clone: from https://github.com/dair-ai/ML-Course-Notes.git

### analysis: \[web\] HTTP 集邮册

状态名称根据 RFC 9110 编写。 200 OK 虽然已经得到了三个 Flag，但我想再挑战挑战——能不能得到更多的状态码呢？ 这时我开始阅读 Nginx 源代码。嘿，还真在 ngx_http_request.c 找到了一个：

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=0-10\r\n\r\n

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com/aaa.txt\r\n\r\n
...
GET /aaa.txt HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/114.514\r\n
Host: example.com\r\n\r\n
...
GET /gjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhgjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhggjbclckggghjkmnnhfgjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhggjbclckggghjkmnnhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujhhhhjiijjhhhyyhfcvvbhhhggfftujhfccchkogfyujhghhgjbclckggghjkmnngjbclckggghjkgjbclckggghjkmnngjbclckggghjkmngjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhggjbclckggghjkmnnhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujhhhhjiijjhhhyyhfcvvbhhhggfftujhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujnhfccchkogfyujhggjbclckggghjkmnnhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujhhhhjiijjhhhyyhfcvvbhhhggfftujhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujmnnhfccchkogfyujhggjbclckggghjkmnnhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujhhhhjiijjhhhyyhfcvvbhhhggfftujhfccchkogfyujhghhhhgjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhgjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhggjbclckggghjkmnnhfgjbclckggghjkmnngjbclckggghjkm

### analysis: \[web\] HTTP 集邮册 (command 2)

状态名称根据 RFC 9110 编写。 200 OK 虽然已经得到了三个 Flag，但我想再挑战挑战——能不能得到更多的状态码呢？ 这时我开始阅读 Nginx 源代码。嘿，还真在 ngx_http_request.c 找到了一个：

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=1-0\r\n\r\n

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com/aaa.txt\r\n\r\n
...
GET /aaa.txt HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/114.514\r\n
Host: example.com\r\n\r\n
...
GET /gjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhgjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhggjbclckggghjkmnnhfgjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhggjbclckggghjkmnnhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujhhhhjiijjhhhyyhfcvvbhhhggfftujhfccchkogfyujhghhgjbclckggghjkmnngjbclckggghjkgjbclckggghjkmnngjbclckggghjkmngjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhggjbclckggghjkmnnhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujhhhhjiijjhhhyyhfcvvbhhhggfftujhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujnhfccchkogfyujhggjbclckggghjkmnnhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujhhhhjiijjhhhyyhfcvvbhhhggfftujhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujmnnhfccchkogfyujhggjbclckggghjkmnnhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujhhhhjiijjhhhyyhfcvvbhhhggfftujhfccchkogfyujhghhhhgjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhgjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhggjbclckggghjkmnnhfgjbclckggghjkmnngjbclckggghjkm

### analysis: \[web\] HTTP 集邮册 (command 3)

状态名称根据 RFC 9110 编写。 200 OK 虽然已经得到了三个 Flag，但我想再挑战挑战——能不能得到更多的状态码呢？ 这时我开始阅读 Nginx 源代码。嘿，还真在 ngx_http_request.c 找到了一个：

```c
ngx_log_error(NGX_LOG_INFO, r->connection->log, 0,
                          "client sent unknown \"Transfer-Encoding\": \"%V\"",
                          &r->headers_in.transfer_encoding->value);
            ngx_http_finalize_request(r, NGX_HTTP_NOT_IMPLEMENTED);
```

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com/aaa.txt\r\n\r\n
...
GET /aaa.txt HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/114.514\r\n
Host: example.com\r\n\r\n
...
GET /gjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhgjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhggjbclckggghjkmnnhfgjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhggjbclckggghjkmnnhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujhhhhjiijjhhhyyhfcvvbhhhggfftujhfccchkogfyujhghhgjbclckggghjkmnngjbclckggghjkgjbclckggghjkmnngjbclckggghjkmngjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhggjbclckggghjkmnnhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujhhhhjiijjhhhyyhfcvvbhhhggfftujhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujnhfccchkogfyujhggjbclckggghjkmnnhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujhhhhjiijjhhhyyhfcvvbhhhggfftujhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujmnnhfccchkogfyujhggjbclckggghjkmnnhfccchkogfyujhghhhhjiijjhhhyyhfcvvbhhhggfftujhhhhjiijjhhhyyhfcvvbhhhggfftujhfccchkogfyujhghhhhgjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhgjbclckggghjkmnngjbclckggghjkmnnhfccchkogfyujhggjbclckggghjkmnnhfgjbclckggghjkmnngjbclckggghjkm

### analysis: \[general\] Docker for Everyone

ls -l / 一看，发现 /flag 指向的其实是 /dev/shm/flag。 所以挂载 /dev/shm 就好了。

```bash
docker run -it -v /dev/shm:/dev/shm --rm alpine
```

### analysis: \[math\] 惜字如金 2.0

观察 get_code_dict 发现每次拼接时都只是长为 23 的字符串，而预期都应该是 24，说明每次都少了一个字母。 28、41、53、85、109 对应的应该是 }、l、f、a、g、{ 才对。 当然众所周知，(28,41,53,85,109)=24(1,1,2,3,4)+(4,17,5,13,13)。 所以试着在满足这些条件的同时乱插字：

```python
code_dict += ['nymeh1niwemflcir}echaet,']
    code_dict += ['a3g7}kidgojernoetlsup?h,']
    code_dict += [',ulw!f5soadrhwnrsnstnoeq']
    code_dict += [',ct{l-findiehaai{oveatas']
    code_dict += [',ty9kxborszstguyd?!blm-p']
```

### analysis: \[math\] 惜字如金 2.0 (command 2)

观察 get_code_dict 发现每次拼接时都只是长为 23 的字符串，而预期都应该是 24，说明每次都少了一个字母。 28、41、53、85、109 对应的应该是 }、l、f、a、g、{ 才对。 当然众所周知，(28,41,53,85,109)=24(1,1,2,3,4)+(4,17,5,13,13)。 所以试着在满足这些条件的同时乱插字：

Documented artifact:
<REDACTED_FLAG>

### analysis: \[math\] 惜字如金 2.0 (command 3)

观察 get_code_dict 发现每次拼接时都只是长为 23 的字符串，而预期都应该是 24，说明每次都少了一个字母。 28、41、53、85、109 对应的应该是 }、l、f、a、g、{ 才对。 当然众所周知，(28,41,53,85,109)=24(1,1,2,3,4)+(4,17,5,13,13)。 所以试着在满足这些条件的同时乱插字：

```python
code_dict += ['nymeh1niwemflcir}echaet,']
    code_dict += ['a3g7}kidgojernoetlsup?h,']
    code_dict += ['u,lw!f5soadrhwnrsnstnoeq']
    code_dict += [',ct{l-findiehaai{oveatas']
    code_dict += [',ty9kxborszstguyd?!blm-p']
```

### analysis: You Are Smart

Flag 1 非常好拿。

Documented artifact:
"Yes, you are smart," the girl said.

The boy smiled and said, "Let's go on the slide together!"
👏👏👏 flag1: <REDACTED_FLAG> 👏👏👏

**Expected:** "Am I smart?" the boy said.

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/Ishisashi/memo.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Ishisashi/memo.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
