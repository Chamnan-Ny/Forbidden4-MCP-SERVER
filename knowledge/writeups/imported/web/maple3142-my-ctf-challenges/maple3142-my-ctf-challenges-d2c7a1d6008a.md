# Internal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D420D8F124CDD076`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 EOF 2024/Internal/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202024/Internal/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** AIS 3 EOF 2024
**Difficulty:** 

## Description

第一件事是 python re.match 只 match string 的開頭，所以只要前面 match 完之後後面隨便加東西都會過，而 url 又會被拿去當作 header，由於 BaseHTTPRequestHandler 沒有做額外保護所以是可以 CRLF Injection 的。 nginx 會接受一個特殊 header X-Accel-Redirect，它會在 nginx 內部做 redirect (對於外部來說看不出來) 也可以存取 internal 的資源，所以直接讓 nginx 用 X-Accel-Redirect: /flag 就行了。 不過後來才發現原來約 10 年前就有和這個幾乎相同的題目了...: writeup。

## Concept

第一件事是 python re.match 只 match string 的開頭，所以只要前面 match 完之後後面隨便加東西都會過，而 url 又會被拿去當作 header，由於 BaseHTTPRequestHandler 沒有做額外保護所以是可以 CRLF Injection 的。 nginx 會接受一個特殊 header X-Accel-Redirect，它會在 nginx 內部做 redirect (對於外部來說看不出來) 也可以存取 internal 的資源，所以直接讓 nginx 用 X-Accel-Redirect: /flag 就行了。 不過後來才發現原來約 10 年前就有和這個幾乎相同的題目了...: writeup。

## Objective

Reproduce the documented solution for Internal and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

curl, python

## Phases

### exploitation: Solution

第一件事是 python re.match 只 match string 的開頭，所以只要前面 match 完之後後面隨便加東西都會過，而 url 又會被拿去當作 header，由於 BaseHTTPRequestHandler 沒有做額外保護所以是可以 CRLF Injection 的。 nginx 會接受一個特殊 header X-Accel-Redirect，它會在 nginx 內部做 redirect (對於外部來說看不出來) 也可以存取 internal 的資源，所以直接讓 nginx 用 X-Accel-Redirect: /flag 就行了。 不過後來才發現原來約 10 年前就有和這個幾乎相同的題目了...: writeup。

```bash
curl -v 'http://.../' -G --data-urlencode $'redir=http://asd\r\nX-Accel-Redirect:/flag'
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 EOF 2024/Internal/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202024/Internal/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
