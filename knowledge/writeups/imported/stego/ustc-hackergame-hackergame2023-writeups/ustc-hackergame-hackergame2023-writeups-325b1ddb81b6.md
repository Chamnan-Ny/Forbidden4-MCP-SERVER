# HackerGame 2023 Write up By WI

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D87E9AF5CAFB488`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/Libr/writeup.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Libr/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

第一题在USTC官网找 12 第二题Google一下，会发现一篇知乎的论文摘要 23 第三题...Google一下 CONFIG_TCP_CONG_BBR 第四题...~~因为网上找了篇~~ 遂一片一片试 ECOOP 答案是 12,23,CONFIG_TCP_CONG_BBR,ECOOP

## Concept

第一题在USTC官网找 12 第二题Google一下，会发现一篇知乎的论文摘要 23 第三题...Google一下 CONFIG_TCP_CONG_BBR 第四题...~~因为网上找了篇~~ 遂一片一片试 ECOOP 答案是 12,23,CONFIG_TCP_CONG_BBR,ECOOP

## Objective

Reproduce the documented solution for HackerGame 2023 Write up By WI and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 空状态
- LD_PRELOAD

## Tools

file, git, docker

## Phases

### analysis: 空状态

关于状态码的定义：在http/https请求中需要有状态码.... 那如果不是http请求呢...? 也可以去翻nginx的源代码http://ngx.su/src/http/ngx_http_header_filter_module.c#ngx_http_status_lines 12种状态如下

**Expected:** GET /\r\n

### analysis: LD_PRELOAD

gcc会将文件编译成动态库 然后交由ld执行，然后设置的LD_PRELOAD就会加载 如果我静态编译呢 编译命令gcc 1.cpp -o 1 -static

```c
#include
#include
int main(){
    freopen("/flag","r",stdin);
    char flag[1100];
    fgets(flag,1100,stdin);
    printf("%s",flag);
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/Libr/writeup.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Libr/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
