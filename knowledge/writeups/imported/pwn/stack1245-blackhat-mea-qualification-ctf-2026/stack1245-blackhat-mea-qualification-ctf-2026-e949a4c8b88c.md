# Teto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6719C992F45F3FB2`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: pwn/Teto/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/Teto/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

게임판의 음수 좌표 버그를 단일 비트 OR 쓰기와 주소 누출로 확장하는 복합 바이너리 익스플로잇 문제다.

## Concept

게임판의 음수 좌표 버그를 단일 비트 OR 쓰기와 주소 누출로 확장하는 복합 바이너리 익스플로잇 문제다.

## Objective

Reproduce the documented solution for Teto and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 핵심 분석
- 풀이 및 재현
- 결과

## Tools

python

## Phases

### analysis: 핵심 분석

음수 y 좌표로 인접 스택 바이트의 한 비트를 OR하고, 보드 폭을 바꿔 PIE, libc, 스택 주소를 누출한다. glibc 난수 순서를 예측해 여러 게임에 걸쳐 프레임을 수정하고 posix_spawn 경로로 셸을 실행한다.

**Expected:** Fault: set_cell accepts y == -1
Write primitive: one-bit OR
Leaks: PIE + libc + stack
Schedule source: deterministic glibc rand
Endgame: posix_spawn('/bin/sh')
Mitigations: IBT + SHSTK

### analysis: 풀이 및 재현

../solve.py는 검증된 스케줄 자산과 ../instance.json의 TCP 주소를 불러와 반복 연결을 자동화한다.

```bash
python solve.py
```

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `pwn/Teto/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/Teto/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
