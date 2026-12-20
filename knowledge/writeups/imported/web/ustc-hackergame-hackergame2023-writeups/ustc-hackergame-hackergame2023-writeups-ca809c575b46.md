# 414 Request-URI Too Large

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-50D83E1B49B7F530`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/yezhiyi9670/http-collecting/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/http-collecting/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

关键词：HTTP 格式、MDN 文档、HTTP 发展史 我的尝试过程实在太复杂了，因此这里只按照我的收集顺序列举各个状态码的思路。这些状态码是： 这里有所有通用 HTTP 状态代码的完整文档。

## Concept

关键词：HTTP 格式、MDN 文档、HTTP 发展史 我的尝试过程实在太复杂了，因此这里只按照我的收集顺序列举各个状态码的思路。这些状态码是： 这里有所有通用 HTTP 状态代码的完整文档。

## Objective

Reproduce the documented solution for 414 Request-URI Too Large and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 尝试与解决
- 200 - OK
- 400 - Bad Request
- 404 - Not Found

## Tools

python

## Phases

### analysis: 尝试与解决

关键词：HTTP 格式、MDN 文档、HTTP 发展史 我的尝试过程实在太复杂了，因此这里只按照我的收集顺序列举各个状态码的思路。这些状态码是： 这里有所有通用 HTTP 状态代码的完整文档。

**Expected:** [ 200, 400, 404, 505, null, 405, 206, 414, 100, 416, 304, 413, 412 ]

### analysis: 200 - OK

这是最简单的，只要将默认的请求内容发送出去就能得到。

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
\r\n

**Expected:** HTTP/1.1 200 OK
Server: nginx/1.25.2
Date: Sun, 29 Oct 2023 14:14:01 GMT
Content-Type: text/html
Content-Length: 615
Last-Modified: Tue, 15 Aug 2023 17:03:04 GMT
Connection: keep-alive
ETag: "64dbafc8-267"
Accept-Ranges: bytes

html

...

### analysis: 400 - Bad Request

表示服务器明知客户端发送的请求不符合规范，无法处理，因而不予处理。只要对请求做一些手脚使其不符合规范就行。

Documented artifact:
GET / NMSL/1.1\r\n
Host: example.com\r\n
\r\n

**Expected:** HTTP/1.1 400 Bad Request
Server: nginx/1.25.2
...

### analysis: 404 - Not Found

这是应该最常见的错误状态代码，访问一个不存在的文件就可以获得。

Documented artifact:
GET /1.txt HTTP/1.1\r\n
Host: example.com\r\n
\r\n

**Expected:** HTTP/1.1 404 Not Found
Server: nginx/1.25.2
...

### analysis: 505 - HTTP Version Not Supported

刚才对 HTTP/1.1 的前半部分动了手脚，不妨试试对后半部分也动动手脚。 表示客户端使用的 HTTP 版本不受支持。

Documented artifact:
GET / HTTP/114.514\r\n
Host: example.com\r\n
\r\n

**Expected:** HTTP/1.1 505 HTTP Version Not Supported
Server: nginx/1.25.2
...

### analysis: 无状态码

那如果干脆删掉 HTTP/1.1 呢？ 啊？于是第二个 flag 直接就到手了（说实话看到 flag 之前我都不知道有这个任务点）。flag 上写着：did you hear the HTTP packet from 1991? 你听到来自 1991 的 HTTP 数据包了吗？ 上网搜索，得知这是 1991 发布的初代 HTTP 格式标准（史称 HTTP/0.9），请求只有一行，就是 GET ，而响应没有状态码也没有标头，只有 HTML 文件内容。后来的 HTTP/1.0 就添加请求标头、状态码和响应标头。为了和之前的标准做区分，在 GET 行末尾添加了协议版本 HTTP/1.0。

Documented artifact:
GET /\r\n
Host: example.com\r\n
\r\n

### analysis: 无状态码 (command 2)

那如果干脆删掉 HTTP/1.1 呢？ 啊？于是第二个 flag 直接就到手了（说实话看到 flag 之前我都不知道有这个任务点）。flag 上写着：did you hear the HTTP packet from 1991? 你听到来自 1991 的 HTTP 数据包了吗？ 上网搜索，得知这是 1991 发布的初代 HTTP 格式标准（史称 HTTP/0.9），请求只有一行，就是 GET ，而响应没有状态码也没有标头，只有 HTML 文件内容。后来的 HTTP/1.0 就添加请求标头、状态码和响应标头。为了和之前的标准做区分，在 GET 行末尾添加了协议版本 HTTP/1.0。

Documented artifact:
html

...
（无状态码）

### analysis: 405 - Not Allowed

我们知道现在的 HTTP 不只有 GET 一个方法。如果换一个肯定不会被接受的方法呢？比如 DELETE，服务器总不会允许客户端删除上面的文件吧。 至此已经获得 5 个状态码，得到第一个 flag。

Documented artifact:
DELETE / HTTP/1.1\r\n
Host: example.com\r\n
\r\n

**Expected:** HTTP/1.1 405 Not Allowed
Server: nginx/1.25.2
...

### analysis: 206 - Partial Content

其实不只是 200，2xx 的代码都表示请求成功。例如，断点续传中，客户端需要通过 Range 标头向服务器请求文件的部分内容。此时如果服务器支持断点续传，就应该只返回这一部分内容，并且返回 206 状态码。由于 index.html 是静态文件，服务器是很可能支持断点续传的，之前服务器响应中的 Accept-Ranges: bytes 一行也提示了这一点。

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=0-1\r\n
\r\n

**Expected:** HTTP/1.1 206 Partial Content
Server: nginx/1.25.2
Date: Sun, 29 Oct 2023 14:17:13 GMT
Content-Type: text/html
Content-Length: 2
Last-Modified: Tue, 15 Aug 2023 17:03:04 GMT
Connection: keep-alive
ETag: "64dbafc8-267"
Content-Range: bytes 0-1/615

### analysis: 414 - Request-URI Too Large

如果经常搞~~野蛮的~~传统 Web 会知道，如果通过 query 参数传递大量信息，导致 query 参数过长（从而请求 URI 的总长过长），服务器难以接受，则会获得 414 状态码。这个长度限制通常为 2048~8192 bytes。因此，我们构造一个长度为 8192 的参数。 如果手打太累，可以用 Python 生成： 然后提交， 现在我们已经收集了 7 个常见或不常见的状态码了，没活了。要不去 MDN Web Docs 找找灵感？

```bash
python -c "print('a' * 8192)" > large_entity.txt
```

**Expected:** HTTP/1.1 414 Request-URI Too Large
Server: nginx/1.25.2
...

414 Request-URI Too Large

...
（连接被重置，已断开）

### analysis: 414 - Request-URI Too Large (command 2)

如果经常搞~~野蛮的~~传统 Web 会知道，如果通过 query 参数传递大量信息，导致 query 参数过长（从而请求 URI 的总长过长），服务器难以接受，则会获得 414 状态码。这个长度限制通常为 2048~8192 bytes。因此，我们构造一个长度为 8192 的参数。 如果手打太累，可以用 Python 生成： 然后提交， 现在我们已经收集了 7 个常见或不常见的状态码了，没活了。要不去 MDN Web Docs 找找灵感？

Documented artifact:
GET /?query=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa

**Expected:** HTTP/1.1 414 Request-URI Too Large
Server: nginx/1.25.2
...

414 Request-URI Too Large

...
（连接被重置，已断开）

### analysis: [100 - Continue](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/100)

映入眼帘的第一个状态码就是 100 Continue。这个状态码表示服务器已经收到部分请求，觉得不错，让客户端继续发送请求。只有客户端发送 Expect: 100-continue 时才会收到这样的响应。

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Expect: 100-continue\r\n
\r\n

**Expected:** HTTP/1.1 100 Continue

HTTP/1.1 200 OK
...

## Failed Approaches / Negative Results

- 文档指出，这种情况发生在非 GET/HEAD 请求中 If-Unmodified-Since 或 If-None-Match 条件无法满足的情况。看起来这是不可做到的，因为服务器不接受除 GET/HEAD 外的请求类型。 然而，文档正文部分则指出，If-Match 指定的条件不匹配，也可以触发这一状态码。

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/yezhiyi9670/http-collecting/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/http-collecting/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
