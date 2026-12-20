# 光与影

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02F5D68094125C8F`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/光与影/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/光与影/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：250 冒险，就要不断向前！ 在寂静的神秘星球上，继续前进，探寻 flag 的奥秘吧！ 提示：题目代码编译和场景渲染需要一段时间（取决于你的机器配置），请耐心等待。如果你看到 "Your WebGL context has lost." 的提示，则可能需要更换浏览器或环境。目前我们已知在 Linux 环境下，使用 Intel 核显的 Chrome/Chromium 用户可能无法正常渲染。

## Concept

题目分类：general 题目分值：250 冒险，就要不断向前！ 在寂静的神秘星球上，继续前进，探寻 flag 的奥秘吧！ 提示：题目代码编译和场景渲染需要一段时间（取决于你的机器配置），请耐心等待。如果你看到 "Your WebGL context has lost." 的提示，则可能需要更换浏览器或环境。目前我们已知在 Linux 环境下，使用 Intel 核显的 Chrome/Chromium 用户可能无法正常渲染。

## Objective

Reproduce the documented solution for 光与影 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法
- 解法 (command 2)

## Phases

### analysis: 解法

超级简单！原来的场景如图所示： 只要将网页引用的 Javascript 脚本 fragment-shader.js 中，sceneSDF 函数中 tmin 的计算由 改为 即可获得被遮挡的 flag，如图所示：

```javascript
float tmin = min(min(min(min(t1, t2), t3), t4), t5);
```

### analysis: 解法 (command 2)

超级简单！原来的场景如图所示： 只要将网页引用的 Javascript 脚本 fragment-shader.js 中，sceneSDF 函数中 tmin 的计算由 改为 即可获得被遮挡的 flag，如图所示：

```javascript
float tmin = min(min(min(t1, t2), t3), t4);
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/光与影/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/光与影/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
