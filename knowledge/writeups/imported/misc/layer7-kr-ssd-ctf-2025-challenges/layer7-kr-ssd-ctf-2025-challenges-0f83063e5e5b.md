# 불멸의 검

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8D58B89881C94E4`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: Programming/불멸의_검/description.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/불멸의_검/description.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

승철은 불멸의 검이라는 게임을 하고 있다. 불멸의 검에는 N명의 플레이어가 있다. 각 플레이어는 일련번호가 매겨져 있다. 승철은 일련번호가 1이다. 불멸의 검에서는 매일 레이드가 열리는데, 레이드에서는 S랭크 증표, A랭크 증표, B랭크 증표를 각각 1, 2, 3개씩 뿌린다. 모든 사람은 매일 레이드에서 나오는 증표 중 단 한개만을 얻을 수 있다. 그리고 불멸의 검에 있는 모든 플레이어는 레이드에 참여한다. 시즌이 끝날 때 전체 순위는 S랭크 증표가 더 많은 사람이 더 높은 순위를 가지고, S랭크 증표가 같을 경우 A랭크 증표가 더 많은 사람이, 같다면 B랭크 증표가 더 많은 사람이, 같다면 플레이어의 번호가 낮은 사람이 더 높은 순위를 가지게 된다. 시즌이 끝나기까지 D일이 남았다. 각 플레이어의 일련번호와 현재 가지고 있는 S, A, B랭크 증표의 개수가 주어졌을 때 승철이 오늘부터 레이드에서 가장 좋은 결과를 얻더라도 기록할 수 있는 최저 등수를 구하는 프로그램을 작성하시오.

## Concept

승철은 불멸의 검이라는 게임을 하고 있다. 불멸의 검에는 N명의 플레이어가 있다. 각 플레이어는 일련번호가 매겨져 있다. 승철은 일련번호가 1이다. 불멸의 검에서는 매일 레이드가 열리는데, 레이드에서는 S랭크 증표, A랭크 증표, B랭크 증표를 각각 1, 2, 3개씩 뿌린다. 모든 사람은 매일 레이드에서 나오는 증표 중 단 한개만을 얻을 수 있다. 그리고 불멸의 검에 있는 모든 플레이어는 레이드에 참여한다. 시즌이 끝날 때 전체 순위는 S랭크 증표가 더 많은 사람이 더 높은 순위를 가지고, S랭크 증표가 같을 경우 A랭크 증표가 더 많은 사람이, 같다면 B랭크 증표가 더 많은 사람이, 같다면 플레이어의 번호가 낮은 사람이 더 높은 순위를 가지게 된다. 시즌이 끝나기까지 D일이 남았다. 각 플레이어의 일련번호와 현재 가지고 있는 S, A, B랭크 증표의 개수가 주어졌을 때 승철이 오늘부터 레이드에서 가장 좋은 결과를 얻더라도 기록할 수 있는 최저 등수를 구하는 프로그램을 작성하시오.

## Objective

Reproduce the documented solution for 불멸의 검 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
6 5
000001 5 10 10
000002 12 8 9
000003 10 7 5
000004 6 5 4
000005 4 2 3
000006 2 1 1

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** 3

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `Programming/불멸의_검/description.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/불멸의_검/description.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
