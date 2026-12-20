# 异星歧途

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-715BB0F585A082C7`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/cvhc/异星歧途.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/cvhc/异星歧途.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

没玩过，瞎点很容易把图破坏了，得学习一下 Mindustry 基本操作。可以跑一下教学关。重要的操作有： 按题目提示打开“显示建筑状态”，方便判断建筑是否激活； 鼠标悬停在建筑物上看缺少的资源； 找到逻辑处理器（有个大的，还有个小的），左键点击后可以看到链接了哪些开关和建筑，还有个编辑图标点进去可以看程序逻辑。

## Concept

没玩过，瞎点很容易把图破坏了，得学习一下 Mindustry 基本操作。可以跑一下教学关。重要的操作有： 按题目提示打开“显示建筑状态”，方便判断建筑是否激活； 鼠标悬停在建筑物上看缺少的资源； 找到逻辑处理器（有个大的，还有个小的），左键点击后可以看到链接了哪些开关和建筑，还有个编辑图标点进去可以看程序逻辑。

## Objective

Reproduce the documented solution for 异星歧途 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 最左边的一排开关
- 左边第二排开关

## Phases

### analysis: 最左边的一排开关

这部分看起来需要启动下面的硫化物混合机，开始制造原料。找到处理器，查看程序代码，很容易看懂。翻译一下就是：

Documented artifact:
if not s1 or s2 or not s3 or s4 or s5 or not s6 or s7 or not s8:
    generator1.enabled = 0
else
    generator1.enabled = 1

### analysis: 左边第二排开关

要启动一个涡轮发电机。简单试一下会发现各种组合都反应。所以找到逻辑处理器，看一下代码。 这个代码略复杂，但也没有非常复杂。可以手动反编译一下，逻辑大概是： 所以需要 number 是个平方数，并且 sw1 和 sw3 要是 0。符合条件的是 11000100.

Documented artifact:
number = sw1 到 sw8 开关状态作为 bits 组成的 8 字节整数

for i in range(16):
    fl0 = i ** 2
    if fl0 != number:
        i += 1
        continue
        
if fl0 == number:
    en = 1

if sw1 or sw3:
    en = 0

generator.enabled = en

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/cvhc/异星歧途.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/cvhc/异星歧途.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
