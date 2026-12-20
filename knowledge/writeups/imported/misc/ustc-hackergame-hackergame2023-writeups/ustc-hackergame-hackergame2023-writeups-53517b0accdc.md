# grandma story

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9624065713D587F5`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/yezhiyi9670/grandma-story/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/grandma-story/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

关键词：关键词、漏洞利用、本世纪最弱智 bug 这题看起来似乎毫无头绪，除了这张图之外，再也没有别的信息，题面中也没有隐写什么白色文字。唯一的手段，似乎就是从这张截图中还原 flag 信息。这张截图是一张裁剪后的截图，flag 应当在截图的最下方，可是裁剪过的图怎么可能恢复呢？ 然而，题面中给出了几个不寻常的关键词——谷歌的『亲儿子』、连系统都没心思升级、截图。这几个关键词给出了重要的信息： 连系统都没心思升级意味着旧版系统有漏洞。 截图意味着漏洞与截图有关，或许是这个漏洞导致裁剪后的截图能够恢复。 谷歌的『亲儿子』，指的是 Pixel 手机。这个漏洞或许是 Pixel 手机的系统所独有。 这时就可以启动搜索引擎了。关键词：Pixel 截图裁剪 漏洞。很快就可以找到漏洞——Pixel 中的截图标注工具有问题，导致裁剪的截图可以部分还原。甚至有人做了一个在线工具，叫 aCropalypse。不妨把截图交给这个工具看看。 工具恰好还原出了图片的最下面部分。于是 flag 就来了。

## Concept

关键词：关键词、漏洞利用、本世纪最弱智 bug 这题看起来似乎毫无头绪，除了这张图之外，再也没有别的信息，题面中也没有隐写什么白色文字。唯一的手段，似乎就是从这张截图中还原 flag 信息。这张截图是一张裁剪后的截图，flag 应当在截图的最下方，可是裁剪过的图怎么可能恢复呢？ 然而，题面中给出了几个不寻常的关键词——谷歌的『亲儿子』、连系统都没心思升级、截图。这几个关键词给出了重要的信息： 连系统都没心思升级意味着旧版系统有漏洞。 截图意味着漏洞与截图有关，或许是这个漏洞导致裁剪后的截图能够恢复。 谷歌的『亲儿子』，指的是 Pixel 手机。这个漏洞或许是 Pixel 手机的系统所独有。 这时就可以启动搜索引擎了。关键词：Pixel 截图裁剪 漏洞。很快就可以找到漏洞——Pixel 中的截图标注工具有问题，导致裁剪的截图可以部分还原。甚至有人做了一个在线工具，叫 aCropalypse。不妨把截图交给这个工具看看。 工具恰好还原出了图片的最下面部分。于是 flag 就来了。

## Objective

Reproduce the documented solution for grandma story and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/yezhiyi9670/grandma-story/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/grandma-story/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
