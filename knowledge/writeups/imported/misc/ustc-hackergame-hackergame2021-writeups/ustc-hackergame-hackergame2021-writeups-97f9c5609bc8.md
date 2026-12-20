# 赛博厨房

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE9E13EE5D471D08`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/monad/12-赛博厨房_Lv0-2.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/monad/12-赛博厨房_Lv0-2.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

写 4 个程序，针对不同菜谱执行不同程序即可。 自行修改 x, y = 1 or 2 来控制不同菜谱即可。

## Concept

写 4 个程序，针对不同菜谱执行不同程序即可。 自行修改 x, y = 1 or 2 来控制不同菜谱即可。

## Objective

Reproduce the documented solution for 赛博厨房 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Level 0
- Level 1

## Phases

### analysis: Level 0

写 4 个程序，针对不同菜谱执行不同程序即可。 自行修改 x, y = 1 or 2 来控制不同菜谱即可。

Documented artifact:
向右 x 步
拿起 1 个物品
向下 1 步
向左 x 步
放下 1 个物品
向上 1 步
向右 y 步
拿起 1 个物品
向下 1 步
向左 y 步
放下 1 个物品

### analysis: Level 1

写个简单循环，把物品不断放到锅中即可。

Documented artifact:
向右 1 步
拿起 100 个物品
向下 1 步
向左 1 步
放下 1 个物品
如果手上的物品大于等于 1 向上跳转 1 行

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/monad/12-赛博厨房_Lv0-2.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/monad/12-赛博厨房_Lv0-2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
