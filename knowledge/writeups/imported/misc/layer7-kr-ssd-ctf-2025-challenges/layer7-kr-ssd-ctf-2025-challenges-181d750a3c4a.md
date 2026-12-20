# 술식전개

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E2CE3979848157AA`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: Programming/술식전개/description.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/술식전개/description.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

귀살대 창식이는 어느날 길을 걷던 중 무한성에 빠져버렸다. 창식이는 무한성을 탐색하던 중 저 멀리서 아카자가 오고있다는것을 알아차렸지만, 너무 큰 정신적 충격에 그만 발이 굳어버리고 말았다! 아카자는 그런 창식이를 잡으러 최대한 빨리 뛰어가려고 한다. 무한성은 $N$*$M$크기의 직사각형 모양을 띄고있으며, $N$*$M$개의 방들에는 각각 해당 방에서 얻을 수 있는 힘의 크기가 정해져있다. 아카자는 "술식전개"를 통해 창식이를 잡으러 간다. 아카자가 술식을 전개하면 그를 중심으로 3*3범위의 무한성 방들에 할당된 힘을 끌어모은다. 아카자는 끌어온 힘들의 합 $F$를 이용해 현재 위치에서 $F$개의 방만큼 떨어진 곳으로 이동할 수 있다. 예를 들어, 술식전개를 통해 4의 힘을 끌어왔을 때 아카자가 이동할 수 있는 방은 다음과 같다. 보락색 원이 아카자를, 초록색 원이 아카자가 이동할 수 있는 방을 나타낸다. 만약 아카자의 술식 범위가 무한성의 범위를 초과했을 때엔 무한성 범위 내에 있는 힘만을 끌어온다. 창식이는 현재 ($a$, $b$)에 있고, 아카자는 ($c$, $d$)에 있다. 또한 아카자가 ($a$, $b$)에 도달하면 창식이를 잡을 수 있다.

## Concept

귀살대 창식이는 어느날 길을 걷던 중 무한성에 빠져버렸다. 창식이는 무한성을 탐색하던 중 저 멀리서 아카자가 오고있다는것을 알아차렸지만, 너무 큰 정신적 충격에 그만 발이 굳어버리고 말았다! 아카자는 그런 창식이를 잡으러 최대한 빨리 뛰어가려고 한다. 무한성은 $N$*$M$크기의 직사각형 모양을 띄고있으며, $N$*$M$개의 방들에는 각각 해당 방에서 얻을 수 있는 힘의 크기가 정해져있다. 아카자는 "술식전개"를 통해 창식이를 잡으러 간다. 아카자가 술식을 전개하면 그를 중심으로 3*3범위의 무한성 방들에 할당된 힘을 끌어모은다. 아카자는 끌어온 힘들의 합 $F$를 이용해 현재 위치에서 $F$개의 방만큼 떨어진 곳으로 이동할 수 있다. 예를 들어, 술식전개를 통해 4의 힘을 끌어왔을 때 아카자가 이동할 수 있는 방은 다음과 같다. 보락색 원이 아카자를, 초록색 원이 아카자가 이동할 수 있는 방을 나타낸다. 만약 아카자의 술식 범위가 무한성의 범위를 초과했을 때엔 무한성 범위 내에 있는 힘만을 끌어온다. 창식이는 현재 ($a$, $b$)에 있고, 아카자는 ($c$, $d$)에 있다. 또한 아카자가 ($a$, $b$)에 도달하면 창식이를 잡을 수 있다.

## Objective

Reproduce the documented solution for 술식전개 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
6 6
1 2 6 5
1 0 1 0 1 0
0 1 0 1 0 1
1 0 1 0 1 0
0 1 0 1 0 1
1 0 1 0 1 0
0 1 0 1 0 1

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** 2

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
2 2
1 1 1 2
0 0
0 0

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** ;(

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `Programming/술식전개/description.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/술식전개/description.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
