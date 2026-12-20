# The Biding of the Isaac

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F44A2F86660E543B`
> Repository: XDSEC/MoeCTF_2026
> Original path: challenges/game/以撒的出价/public/index.html
> Source: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/challenges/game/以撒的出价/public/index.html
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** MoeCTF 2026
**Difficulty:** 

## Description

一局由多个 Level（层）组成，每个 Level 包含若干个 Room（房间）。每个 Room 是一次竞拍回合。 系统每 10 分钟 自动开一局：不足 20 位人类玩家时，会自动用机器人补足到 20 人。

## Concept

一局由多个 Level（层）组成，每个 Level 包含若干个 Room（房间）。每个 Room 是一次竞拍回合。 系统每 10 分钟 自动开一局：不足 20 位人类玩家时，会自动用机器人补足到 20 人。

## Objective

Reproduce the documented solution for The Biding of the Isaac and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 得分公式

## Phases

### analysis: 得分公式

设本 Room 所有出价的平均值为 A： 目标值为： 单轮基础得分： 常量 C 和 σ 按房间量级决定： 出价越接近目标值，得分越高，上限 100 分；道具倍率、固定加分、Boss 双倍在此基础上叠加。每个参与出价的玩家至少获得 5 分保底，即使出价远离目标值也不会出现全员 0.x 分的情况。 ⚠️ 反转目标：若本房间标注「反转目标」，目标值会在镜像基准（出价上限与本层资金取小者）范围内翻转：T = min(出价上限, 本层资金) − (2/3 × A + C)。此时目标与平均值负相关——大家出价越低，目标反而越接近镜像基准。例如第 2 层（本层资金 500，上限 999）平均出价 100 时目标约 383；第 3 层（资金 1000 > 上限 999）平均出价 100 时目标约 882。看清标注再出价，别一律追低。

**Expected:** A = (所有出价之和) / 人数
...
T = 2/3 × A + C
...
score = 100 × e^(-|出价 - T| / σ)

## Source

- Repository: `XDSEC/MoeCTF_2026`
- Path: `challenges/game/以撒的出价/public/index.html`
- Commit: `2142bcfa264b78022aeb44c6eb187a6e2956c071`
- URL: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/challenges/game/以撒的出价/public/index.html

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
