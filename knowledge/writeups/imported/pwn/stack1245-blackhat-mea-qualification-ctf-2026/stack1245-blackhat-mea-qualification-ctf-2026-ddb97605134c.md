# baiby-pwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-26BC851B57D1614B`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: pwn/baiby-pwn/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/baiby-pwn/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

음수 인덱스 쓰기와 glibc 파일 구조 악용을 결합해 원격 파일을 읽는 바이너리 익스플로잇 문제다.

## Concept

음수 인덱스 쓰기와 glibc 파일 구조 악용을 결합해 원격 파일을 읽는 바이너리 익스플로잇 문제다.

## Objective

Reproduce the documented solution for baiby-pwn and recover the flag.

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

음수 인덱스로 GOT 주변과 stdout 구조에 접근해 원시 쓰기와 주소 누출을 만든다. libc와 스택 기준 주소를 얻은 뒤 setcontext 기반 체인으로 디렉터리와 플래그 파일을 읽는다.

**Expected:** Protections: Partial RELRO, stack canary, NX, no PIE
Fault: unchecked negative arr[i]
Primitives: GOT write + stdout FSOP leak
Runtime: glibc 2.39
Endgame: setcontext -> open -> getdents -> read

### analysis: 풀이 및 재현

../solve.py는 보존된 libc와 ../instance.json의 TCP 주소를 사용해 전체 익스플로잇을 실행한다.

```bash
python solve.py
```

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `pwn/baiby-pwn/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/baiby-pwn/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
