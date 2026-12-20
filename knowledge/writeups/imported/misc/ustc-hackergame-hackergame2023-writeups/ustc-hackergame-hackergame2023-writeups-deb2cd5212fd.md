# JSON ⊂ YAML?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2085FC3A809E5B99`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/JSON ⊂ YAML/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/JSON%20⊂%20YAML/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：JSON ⊄ YAML 1.1（100）+ JSON ⊄ YAML 1.2（100） 你知道吗？Hackergame 出题时，每道题都需要出题人用 YAML 格式写下题目的关键信息。然而，每年总有一些出题人在编写 YAML 文件时被复杂的语法规则弄得头疼不已。 这天小 Z 又找到小 W 说：「我昨天写 YAML 时，又花了半天研究 YAML 的规范，YAML 好难啊！」 小 W 惊讶道：「怎么会有人不会写 YAML 呢？只要你会写 JSON 就会写 YAML 呀，因为任何合法的 JSON 本身就是合法的 YAML。」 小 Z 听闻这番言论后当场表示怀疑，立刻说出了一个字符串，JSON 和 YAML 解析出的含义存在差异。小 W 研究了一番才发现，这是因为很多主流的 YAML 库仍然是 YAML 1.1 的，它没有这个性质。他不得不承认：「好吧，这个性质只适用于 YAML 1.2。」 小 Z 笑了：「别提 YAML 1.2 了，它遇到合法的 JSON 都有可能报错。」 下载题目源代码 你可以通过 nc {target_ip} 10096 来连接，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Concept

题目分类：general 题目分值：JSON ⊄ YAML 1.1（100）+ JSON ⊄ YAML 1.2（100） 你知道吗？Hackergame 出题时，每道题都需要出题人用 YAML 格式写下题目的关键信息。然而，每年总有一些出题人在编写 YAML 文件时被复杂的语法规则弄得头疼不已。 这天小 Z 又找到小 W 说：「我昨天写 YAML 时，又花了半天研究 YAML 的规范，YAML 好难啊！」 小 W 惊讶道：「怎么会有人不会写 YAML 呢？只要你会写 JSON 就会写 YAML 呀，因为任何合法的 JSON 本身就是合法的 YAML。」 小 Z 听闻这番言论后当场表示怀疑，立刻说出了一个字符串，JSON 和 YAML 解析出的含义存在差异。小 W 研究了一番才发现，这是因为很多主流的 YAML 库仍然是 YAML 1.1 的，它没有这个性质。他不得不承认：「好吧，这个性质只适用于 YAML 1.2。」 小 Z 笑了：「别提 YAML 1.2 了，它遇到合法的 JSON 都有可能报错。」 下载题目源代码 你可以通过 nc {target_ip} 10096 来连接，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Objective

Reproduce the documented solution for JSON ⊂ YAML? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- JSON ⊄ YAML 1.1

## Tools

netcat, python, strings, john

## Phases

### analysis: JSON ⊄ YAML 1.1

输入 1e2 可以拿到这个 flag。解题思路可以来自这个问题中提到的 12345e999，或者这篇文章中提到的 1e2。 JSON 的数字格式很清晰，网页上有一张图，可以翻译为这个正则表达式（为了增加可读性，我加了一些空格，下同）： 可以看出这个规则是比较严格的，不允许使用正号，不允许有前面的零（除非只有一个零），只要有小数点就必须有小数部分。 YAML 1.1 就没这么清晰了，实际上，你翻遍这个网页也不会找到任何关于数字格式的规定。因为 YAML 1.1 并没有规定未标注类型的文字该按什么规则确定类型，而是允许解析器自己实现一系列正则表达式，逐一尝试匹配。YAML 1.1 tag repository 提供了一些常见的类型，供解析器参考。其中，十进制浮点数的正则表达式是： 这个正则表达式极其宽松，这是一些它能匹配的情况：.、...、+0_0_..0..e+0。但是，它匹配不了 1e2，因为小数点是必须的。这么宽松的规则真的能用吗？它岂不是会导致 YAML 文档中的大量包含点的文字都被误认为是浮点数？实际上，PyYAML 库用的确实不是这个。从它的源代码中可以看到，它支持两种十进制浮

Documented artifact:
-?  (0|[1-9][0-9]*)  (\.[0-9]+)?  ([eE][-+]?[0-9]+)?

**Expected:** [-+]?  ([0-9][0-9_]*)?  \.  [0-9.]*  ([eE][-+][0-9]+)?
...
[-+]?  ([0-9][0-9_]*)   \.  [0-9_]*  ([eE][-+][0-9]+)?
                        \.  [0-9_]+  ([eE][-+][0-9]+)?

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/JSON ⊂ YAML/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/JSON%20⊂%20YAML/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
