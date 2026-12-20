# HTTP 集邮册

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-825F2B086255B52E`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/HTTP 集邮册/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/HTTP%20集邮册/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：web 题目分值：5 种状态码（150）+ 没有状态……哈？（150）+ 12 种状态码（200） 「HTTP 请求一瞬间就得到了响应，但是，HTTP 响应的 status line、header 和 body 都是确实存在的。如果将一个一个 HTTP 状态码收集起来，也许就能变成……变成……变成……」 「flag？」 「就能变成 flag！」 本题中，你可以向一个 nginx 服务器（对应的容器为默认配置下的 nginx:1.25.2-bookworm）发送 HTTP 请求。你需要获取到不同的 HTTP 响应状态码以获取 flag，其中： 获取第一个 flag 需要收集 5 种状态码； 获取第二个 flag 需要让 nginx 返回首行无状态码的响应（不计入收集的状态码中）； 获取第三个 flag 需要收集 12 种状态码。 关于无状态码的判断逻辑如下：

## Concept

题目分类：web 题目分值：5 种状态码（150）+ 没有状态……哈？（150）+ 12 种状态码（200） 「HTTP 请求一瞬间就得到了响应，但是，HTTP 响应的 status line、header 和 body 都是确实存在的。如果将一个一个 HTTP 状态码收集起来，也许就能变成……变成……变成……」 「flag？」 「就能变成 flag！」 本题中，你可以向一个 nginx 服务器（对应的容器为默认配置下的 nginx:1.25.2-bookworm）发送 HTTP 请求。你需要获取到不同的 HTTP 响应状态码以获取 flag，其中： 获取第一个 flag 需要收集 5 种状态码； 获取第二个 flag 需要让 nginx 返回首行无状态码的响应（不计入收集的状态码中）； 获取第三个 flag 需要收集 12 种状态码。 关于无状态码的判断逻辑如下：

## Objective

Reproduce the documented solution for HTTP 集邮册 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目描述
- 题解
- 其他

## Tools

python

## Phases

### analysis: 题目描述

题目分类：web 题目分值：5 种状态码（150）+ 没有状态……哈？（150）+ 12 种状态码（200） 「HTTP 请求一瞬间就得到了响应，但是，HTTP 响应的 status line、header 和 body 都是确实存在的。如果将一个一个 HTTP 状态码收集起来，也许就能变成……变成……变成……」 「flag？」 「就能变成 flag！」 本题中，你可以向一个 nginx 服务器（对应的容器为默认配置下的 nginx:1.25.2-bookworm）发送 HTTP 请求。你需要获取到不同的 HTTP 响应状态码以获取 flag，其中： 获取第一个 flag 需要收集 5 种状态码； 获取第二个 flag 需要让 nginx 返回首行无状态码的响应（不计入收集的状态码中）； 获取第三个 flag 需要收集 12 种状态码。 关于无状态码的判断逻辑如下：

```python
crlf = buf.find(b"\r\n")
if buf.strip() != b"":
    try:
        if crlf == -1:
            raise ValueError("No CRLF found")
        status_line = buf[:crlf]
        http_version, status_code, reason_phrase = status_line.split(b" ", 2)
        status_code = int(status_code)
    except ValueError:
        buf += "（无状态码）".encode()
        status_code = None
```

### analysis: 题解

@zzh1996 的 idea，还是我负责实现。 本题给了一个 Web 界面，用户可以用这个界面构造请求并向另一个 nginx 容器发送。赛时提供了无状态码的判断和用户输入的解析代码，但是完整的 web 代码没有开源。 因为没有全部包着 try...except，并且总的上传大小也有限制，所以这个 web 界面本身可能能触发 500 等错误，但是不算收集到的 HTTP 请求，因为 web 界面本身就负责收集工作，它没法收集自己导致的 HTTP code。 关于收集的状态码，可以去 MDN 逛一圈，MDN 对每个状态码的解释是很详细的。首先列出 5 个最容易拿到的状态码： 200 OK. 点击就送，代表请求成功。 GET / HTTP/1.1\r\n Host: example.com\r\n\r\n 404 Not Found. 修改路径到一个不存在的文件即可。 GET /x HTTP/1.1\r\n Host: example.com\r\n\r\n 400 Bad Request. 构造不符合格式的 HTTP 请求即可。 GET / aHTTP/1.1\r\n Host: exam

**Expected:** GET /\r\n

### analysis: 其他

截至比赛中途，状态码收集的统计如下： 另外这道题也玩了 mygo 梗，包括文案 之前的 quote（其实好像还不止 mygo 的梗），和第二小题的名字（rikki: 哈？）。

Documented artifact:
156             HTTP/1.1 501 Not Implemented
    563             HTTP/1.1 412 Precondition Failed
    595             HTTP/1.1 304 Not Modified
    616             HTTP/1.1 416 Requested Range Not Satisfiable
    642             HTTP/1.1 414 Request-URI Too Large
    823             HTTP/1.1 413 Request Entity Too Large
   1110             HTTP/1.1 206 Partial Content
   1346             HTTP/1.1 100 Continue
   3081             HTTP/1.1 505 HTTP Version Not Supported
  36830             HTTP/1.1 405 Not Allowed
 156961             HTTP/1.1 400 Bad Request
 272886             HTTP/1.1 200 OK
 628252             HTTP/1.1 404 Not Found

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/HTTP 集邮册/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/HTTP%20集邮册/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
