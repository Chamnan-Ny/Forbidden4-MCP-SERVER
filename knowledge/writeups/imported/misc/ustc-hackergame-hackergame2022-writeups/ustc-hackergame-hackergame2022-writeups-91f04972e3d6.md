# HackerGame 2022 题解

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3F4B16EEDD70E4EB`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/atxy/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/atxy/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

LaTeX 对于字符的映射采用类别码机制，所以为了把特殊字符看作正常字母，需要使用一些混沌邪恶的类别码操作。这个思路类似于 LaTeX2e 提供的 \makeatother 宏，在其他同学的题解中有所体现。 当然，因为本人恰好搞过一些宏包开发，所以熟悉封装更完善的 LaTeX3 编程接口。其中的 str 数据类型可以将输入的类别码漂白，形成可供直接使用的字符串。 所以解答就是开启 LaTeX3 语法，读取文件到临时变量，转换成字符串输出。当然，不用 $$ 退出数学模式也能得到正确结果，只不过字母会显示为斜体。 对应的最小工作示例为

## Concept

LaTeX 对于字符的映射采用类别码机制，所以为了把特殊字符看作正常字母，需要使用一些混沌邪恶的类别码操作。这个思路类似于 LaTeX2e 提供的 \makeatother 宏，在其他同学的题解中有所体现。 当然，因为本人恰好搞过一些宏包开发，所以熟悉封装更完善的 LaTeX3 编程接口。其中的 str 数据类型可以将输入的类别码漂白，形成可供直接使用的字符串。 所以解答就是开启 LaTeX3 语法，读取文件到临时变量，转换成字符串输出。当然，不用 $$ 退出数学模式也能得到正确结果，只不过字母会显示为斜体。 对应的最小工作示例为

## Objective

Reproduce the documented solution for HackerGame 2022 题解 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- LaTeX 机器人
- LaTeX 机器人 (command 2)

## Phases

### analysis: LaTeX 机器人

LaTeX 对于字符的映射采用类别码机制，所以为了把特殊字符看作正常字母，需要使用一些混沌邪恶的类别码操作。这个思路类似于 LaTeX2e 提供的 \makeatother 宏，在其他同学的题解中有所体现。 当然，因为本人恰好搞过一些宏包开发，所以熟悉封装更完善的 LaTeX3 编程接口。其中的 str 数据类型可以将输入的类别码漂白，形成可供直接使用的字符串。 所以解答就是开启 LaTeX3 语法，读取文件到临时变量，转换成字符串输出。当然，不用 $$ 退出数学模式也能得到正确结果，只不过字母会显示为斜体。 对应的最小工作示例为

Documented artifact:
$$ \ExplSyntaxOn \file_get:nnN {/flag2} { } \l_tmpa_tl \tl_to_str:N \l_tmpa_tl $$

### analysis: LaTeX 机器人 (command 2)

LaTeX 对于字符的映射采用类别码机制，所以为了把特殊字符看作正常字母，需要使用一些混沌邪恶的类别码操作。这个思路类似于 LaTeX2e 提供的 \makeatother 宏，在其他同学的题解中有所体现。 当然，因为本人恰好搞过一些宏包开发，所以熟悉封装更完善的 LaTeX3 编程接口。其中的 str 数据类型可以将输入的类别码漂白，形成可供直接使用的字符串。 所以解答就是开启 LaTeX3 语法，读取文件到临时变量，转换成字符串输出。当然，不用 $$ 退出数学模式也能得到正确结果，只不过字母会显示为斜体。 对应的最小工作示例为

Documented artifact:
\<REDACTED_FLAG>
\<REDACTED_FLAG>
  \ExplSyntaxOn
  \file_get:nnN {/flag2} { } \l_tmpa_tl
  \tl_to_str:N \l_tmpa_tl
  % \ExplSyntaxOff
\<REDACTED_FLAG>

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/atxy/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/atxy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
