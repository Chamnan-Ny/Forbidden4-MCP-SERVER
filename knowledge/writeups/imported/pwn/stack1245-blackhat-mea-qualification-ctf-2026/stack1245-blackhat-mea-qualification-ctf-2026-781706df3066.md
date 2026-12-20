# Bug Where

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69F30A58CD36E599`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: pwn/Bug Where/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/Bug%20Where/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

io_uring 제공 버퍼의 수명 관리 오류를 커널 힙 재사용으로 연결하는 커널 익스플로잇 문제다.

## Concept

io_uring 제공 버퍼의 수명 관리 오류를 커널 힙 재사용으로 연결하는 커널 익스플로잇 문제다.

## Objective

Reproduce the documented solution for Bug Where and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 핵심 분석
- 풀이 및 재현
- 결과

## Tools

python, git

## Phases

### analysis: 핵심 분석

제공 버퍼 번들의 해제 뒤 남는 iovec 참조를 이용해 이중 해제 상태를 만든다. 해제된 객체를 pipe_buffer로 재점유하고 연산 테이블을 바꿔 커널 권한 상승 경로를 실행한다.

**Expected:** Kernel: Linux 7.2-rc3
Subsystem: io_uring provided-buffer bundles
Fault: dangling iovec -> double free
Reclaim: pipe_buffer
Hardening: CONFIG_KMALLOC_PARTITION_RANDOM
KASLR side channel: QEMU PREFETCH

### analysis: 풀이 및 재현

../solve.py는 빌드된 게스트 익스플로잇과 ../instance.json의 TCP 주소를 사용하고, 힙 파티션 충돌이 날 때까지 제한된 횟수로 재시도한다.

```bash
python solve.py
```

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `pwn/Bug Where/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/Bug%20Where/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
