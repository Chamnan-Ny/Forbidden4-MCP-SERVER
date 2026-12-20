# 무시무시한 미로

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-159FB10A7DB2D8BF`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: Programming/무시무시한_미로/description.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/무시무시한_미로/description.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

SSD CTF에서 열심히 문제를 풀기 위해 낮잠으로 피곤함을 달래려한 동건이는 눈을 떠보니 알수없는 미로에 갇혀버렸다. 동건이를 미로에서 꺼내주자. N×M크기의 미로가 있다. 미로에서 1은 이동할 수 있는 칸을 나타내고, 0은 이동할 수 없는 칸을 나타낸다. 한 칸에서 인접한 다른 칸으로 이동할 때 시간이 1씩 경과한다. 미로에는 K개의 잠긴 문이 존재하며, 각 문은 잠금을 해제하는 데 걸리는 시간은 제각각이다. 미로의 a행 b열의 좌표는 (a, b)와 같이 표현한다. 만약 (i, j) 방에서 (p, q) 방으로 이동하는 경로에 잠긴 문이 존재한다면, 그 문을 해제하는 데 필요한 시간이 추가로 소요된다. 미로의 출발지이자 동건이가 현재 있는 위치는 (0,0)이며, 탈출구는 (N-1, M-1)이다.

## Concept

SSD CTF에서 열심히 문제를 풀기 위해 낮잠으로 피곤함을 달래려한 동건이는 눈을 떠보니 알수없는 미로에 갇혀버렸다. 동건이를 미로에서 꺼내주자. N×M크기의 미로가 있다. 미로에서 1은 이동할 수 있는 칸을 나타내고, 0은 이동할 수 없는 칸을 나타낸다. 한 칸에서 인접한 다른 칸으로 이동할 때 시간이 1씩 경과한다. 미로에는 K개의 잠긴 문이 존재하며, 각 문은 잠금을 해제하는 데 걸리는 시간은 제각각이다. 미로의 a행 b열의 좌표는 (a, b)와 같이 표현한다. 만약 (i, j) 방에서 (p, q) 방으로 이동하는 경로에 잠긴 문이 존재한다면, 그 문을 해제하는 데 필요한 시간이 추가로 소요된다. 미로의 출발지이자 동건이가 현재 있는 위치는 (0,0)이며, 탈출구는 (N-1, M-1)이다.

## Objective

Reproduce the documented solution for 무시무시한 미로 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
5 5 1
1 0 0 0 0
1 0 0 0 0
1 0 0 0 0
1 0 0 0 0
1 1 1 1 1
2 0 3 0 10

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** 18

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `Programming/무시무시한_미로/description.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/무시무시한_미로/description.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
