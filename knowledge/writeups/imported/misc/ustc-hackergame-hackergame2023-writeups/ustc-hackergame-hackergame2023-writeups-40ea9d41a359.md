# HTTP 集邮册

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C13F6611C5D65E60`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/cvhc/HTTP_集邮册.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/cvhc/HTTP_集邮册.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

看 MDN 找各种 status code 的触发条件，以及特殊 client header 服务器要怎么处理。

## Concept

看 MDN 找各种 status code 的触发条件，以及特殊 client header 服务器要怎么处理。

## Objective

Reproduce the documented solution for HTTP 集邮册 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n
Expect: 100-continue\r\n\r\n

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=0-1023\r\n\r\n

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n
If-Modified-Since: Tue, 15 Aug 2023 17:03:04 GMT\r\n\r\n

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** GET / HTTP/0.1\r\n
Host: example.com\r\n\r\n

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** GET /404 HTTP/1.1\r\n
Host: example.com\r\n\r\n

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/cvhc/HTTP_集邮册.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/cvhc/HTTP_集邮册.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
