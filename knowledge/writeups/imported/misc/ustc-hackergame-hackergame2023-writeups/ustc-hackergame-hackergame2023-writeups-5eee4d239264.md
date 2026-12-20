# json in yaml

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F6908CD0CB9493DA`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/yezhiyi9670/json-in-yaml/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/json-in-yaml/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

关键词：规范文档、测试工程师、奇技淫巧 我们不妨搜索找出 YAML 和 JSON 的规范文档来了解相关内容。 JSON YAML 1.1 YAML 1.2 这里 YAML 的文档是按照规范的代码结构文档形式写的，比较晦涩难读，且需要消耗大量时间。但是 JSON 的文档则不然。JSON 文档直接用几张简洁明了的状态图表示，比如这个： 但先不急着开始尝试！JSON 是 YAML 的子集，这是许多人很自然会有的误区，网上很可能就会有警示！不妨网络搜索“is json subset of yaml”，不难得到这个答案： （也可以直接简化为 1e2，效果相同） 于是第一个 flag 就有了。 对于第二个 flag，同样上网搜索。但是，我们得到了一个坏消息——YAML 1.2 本来就是朝着兼容 JSON 的方向设计的。将 JSON 文档提到的各种结构都喂给 YAML 1.2 解析，果不其然，没有出现任何报错。看来，“正常的”JSON 并不能使 YAML 1.2 报错，必须是“如正常”的才行。 有什么“如正常”的 JSON 呢？我们注意到，YAML 不允许出现游离的 Tab 字符，因为 YAML 的语法依赖于缩进，但是 JSON 却允许。不妨构造一个含 Tab 缩进的 JSON，例如 [\t1]（\t 表示 Tab 字符）。 很意外的是，这是没用的！尽管 Python 程序在 YAML 1.1 的解析中使用了 safe_loads，但是包含 Tab 字符的字符串还是会导致其出错。 那么，还有什么“如正常”的 JSON 呢？作为 JavaScript 中衍生出的特性，JSON 是允许对象中的键

## Concept

关键词：规范文档、测试工程师、奇技淫巧 我们不妨搜索找出 YAML 和 JSON 的规范文档来了解相关内容。 JSON YAML 1.1 YAML 1.2 这里 YAML 的文档是按照规范的代码结构文档形式写的，比较晦涩难读，且需要消耗大量时间。但是 JSON 的文档则不然。JSON 文档直接用几张简洁明了的状态图表示，比如这个： 但先不急着开始尝试！JSON 是 YAML 的子集，这是许多人很自然会有的误区，网上很可能就会有警示！不妨网络搜索“is json subset of yaml”，不难得到这个答案： （也可以直接简化为 1e2，效果相同） 于是第一个 flag 就有了。 对于第二个 flag，同样上网搜索。但是，我们得到了一个坏消息——YAML 1.2 本来就是朝着兼容 JSON 的方向设计的。将 JSON 文档提到的各种结构都喂给 YAML 1.2 解析，果不其然，没有出现任何报错。看来，“正常的”JSON 并不能使 YAML 1.2 报错，必须是“如正常”的才行。 有什么“如正常”的 JSON 呢？我们注意到，YAML 不允许出现游离的 Tab 字符，因为 YAML 的语法依赖于缩进，但是 JSON 却允许。不妨构造一个含 Tab 缩进的 JSON，例如 [\t1]（\t 表示 Tab 字符）。 很意外的是，这是没用的！尽管 Python 程序在 YAML 1.1 的解析中使用了 safe_loads，但是包含 Tab 字符的字符串还是会导致其出错。 那么，还有什么“如正常”的 JSON 呢？作为 JavaScript 中衍生出的特性，JSON 是允许对象中的键

## Objective

Reproduce the documented solution for json in yaml and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/yezhiyi9670/json-in-yaml/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/json-in-yaml/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
