# 妈船

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E69D9D194AACB825`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/妈船/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/妈船/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

一开始我还想保存网页取出答案然后粘贴进去，发现禁止粘贴。 然后发现可以【等不及了，马上启动】，启动之后发现URL里有个pass=false，改为true直接跳转到成功页。

## Concept

一开始我还想保存网页取出答案然后粘贴进去，发现禁止粘贴。 然后发现可以【等不及了，马上启动】，启动之后发现URL里有个pass=false，改为true直接跳转到成功页。

## Objective

Reproduce the documented solution for 妈船 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PaoluGPT
- PaoluGPT (command 2)
- PaoluGPT (command 3)

## Phases

### analysis: PaoluGPT

观察代码，发现分为一个业务（main.py）和一个db操作（database.py）两个python文件，db里没有太多特殊逻辑，仅仅读写了一个sqlite文件，而业务里有两个SQL，其中一个能接受入参： 这里可以看出仅做了简单的拼接，而另一个SQL里有shown=true的查询条件，直接构造查询入参： 找到第二个flag。 既然flag在正文里，那第一个flag也好找了，直接用contents做like查询，再把刚才第二个flag的文章过滤掉：

Documented artifact:
"select title, contents from messages where id = '{conversation_id}'

### analysis: PaoluGPT (command 2)

观察代码，发现分为一个业务（main.py）和一个db操作（database.py）两个python文件，db里没有太多特殊逻辑，仅仅读写了一个sqlite文件，而业务里有两个SQL，其中一个能接受入参： 这里可以看出仅做了简单的拼接，而另一个SQL里有shown=true的查询条件，直接构造查询入参： 找到第二个flag。 既然flag在正文里，那第一个flag也好找了，直接用contents做like查询，再把刚才第二个flag的文章过滤掉：

Documented artifact:
' OR shown=false --

### analysis: PaoluGPT (command 3)

观察代码，发现分为一个业务（main.py）和一个db操作（database.py）两个python文件，db里没有太多特殊逻辑，仅仅读写了一个sqlite文件，而业务里有两个SQL，其中一个能接受入参： 这里可以看出仅做了简单的拼接，而另一个SQL里有shown=true的查询条件，直接构造查询入参： 找到第二个flag。 既然flag在正文里，那第一个flag也好找了，直接用contents做like查询，再把刚才第二个flag的文章过滤掉：

Documented artifact:
' OR contents like '%flag%' AND contents not like '%df9b340da4%' --

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/妈船/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/妈船/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
