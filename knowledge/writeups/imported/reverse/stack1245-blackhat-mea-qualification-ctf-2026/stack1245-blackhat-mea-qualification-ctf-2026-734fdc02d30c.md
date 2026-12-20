# upyx

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1C293C286B2EEB25`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: reverse/upyx/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/upyx/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

PyInstaller와 Cython으로 패키징된 Windows 프로그램의 자기변형 검증기를 동적 계측으로 푸는 문제다.

## Concept

PyInstaller와 Cython으로 패키징된 Windows 프로그램의 자기변형 검증기를 동적 계측으로 푸는 문제다.

## Objective

Reproduce the documented solution for upyx and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 핵심 분석
- 풀이 및 재현
- 결과

## Tools

python, frida

## Phases

### analysis: 핵심 분석

파일명 접미사가 시드를 결정하고 파이프를 통해 검증 프로세스가 시작된다. Python C API 호출을 후킹한 토큰 오라클로 입력을 점진적으로 복구하고 마지막 묶음을 확인한다.

**Expected:** Input: Challenge.exe
Packaging: PyInstaller + Cython
IPC: Windows named pipes
Instrumentation: Frida Python C API hook
Recovered length: 60 characters
Embedded verifier constant: 960 bytes

### analysis: 풀이 및 재현

../solve.py는 challenge/Challenge.exe를 임시 복사해 계측하고 복구한 값을 검증한다. 기본 성공 출력에는 플래그만 남는다.

```bash
python solve.py
```

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `reverse/upyx/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/upyx/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
