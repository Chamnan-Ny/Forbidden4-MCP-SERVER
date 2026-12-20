# 前言

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57B084224979FB95`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/Vifly/writeups.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Vifly/writeups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

首先从奖牌照片中的“Excoluisse per artes”文字经过 Google 搜索后得知这是诺贝尔奖，接着搜索“Nobel prize Koshiba”就能知道对应的是诺贝尔物理学奖得主 Masatoshi Koshiba（小柴昌俊），任职于东京大学，所以学长在东京大学读书。然后在东京大学校友列表里找到其他诺贝尔物理学奖得主，经过逐个确认后发现 Takaaki Kajita（梶田隆章）是出生最晚的，在其简介页面中看到得诺贝尔奖时在 Institute for Cosmic Ray Research（简称 ICRR）工作，故得到了第二小题的答案。然而第一小题令我很头痛，没有从照片上找到可以确认见面日期的信息，最后从题目提到的“今年暑假”得到灵感，直接暴力尝试今年七月到八月的所有日期，最后试出来答案是 2023-08-10。

## Concept

首先从奖牌照片中的“Excoluisse per artes”文字经过 Google 搜索后得知这是诺贝尔奖，接着搜索“Nobel prize Koshiba”就能知道对应的是诺贝尔物理学奖得主 Masatoshi Koshiba（小柴昌俊），任职于东京大学，所以学长在东京大学读书。然后在东京大学校友列表里找到其他诺贝尔物理学奖得主，经过逐个确认后发现 Takaaki Kajita（梶田隆章）是出生最晚的，在其简介页面中看到得诺贝尔奖时在 Institute for Cosmic Ray Research（简称 ICRR）工作，故得到了第二小题的答案。然而第一小题令我很头痛，没有从照片上找到可以确认见面日期的信息，最后从题目提到的“今年暑假”得到灵感，直接暴力尝试今年七月到八月的所有日期，最后试出来答案是 2023-08-10。

## Objective

Reproduce the documented solution for 前言 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 5 种状态码

## Tools

python, file, john, git, docker

## Phases

### analysis: 5 种状态码

什么都不改直接点“发送”即可拿到 200。 随便删点东西导致这个请求不合法以拿到 400。 尝试访问非默认的路径拿到了 404。 既然尝试了访问非默认的路径，不妨再试试用别的方法访问默认路径，于是拿到了 405。 最后，我记得 Nginx 默认配置下还没支持 HTTP 2.0，所以靠此拿到了 505。

**Expected:** GET HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET /test HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/2.0\r\n
Host: example.com\r\n\r\n

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/Vifly/writeups.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Vifly/writeups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
