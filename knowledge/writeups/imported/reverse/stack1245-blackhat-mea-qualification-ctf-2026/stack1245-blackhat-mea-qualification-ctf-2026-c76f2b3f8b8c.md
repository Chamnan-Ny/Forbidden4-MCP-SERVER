# extended-license

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7BE63259121D61B`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: reverse/extended-license/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/extended-license/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

다단계 SIGTRAP 셸코드, cBPF 선택기, 라이선스 기반 AES 복호를 추적하는 리버싱 문제다.

## Concept

다단계 SIGTRAP 셸코드, cBPF 선택기, 라이선스 기반 AES 복호를 추적하는 리버싱 문제다.

## Objective

Reproduce the documented solution for extended-license and recover the flag.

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

사용자명에서 PRNG와 Feistel 경로를 거쳐 선택기 값을 만들고, 라이선스 앞부분과 사용자명을 해시해 AES 키를 만든다. cBPF 프로그램이 선택한 페이로드 제약을 만족하면 내장 암호문을 복호화할 수 있다.

**Expected:** Binary: PIE ELF
Staging: SIGTRAP shellcode
Selector: static cBPF
License grammar: BHLCNS_ || payload || ! || extension
Key: SHA-256(license[:120] + username)
Cipher: AES-ECB

### analysis: 풀이 및 재현

../solve.py는 challenge/extended-license.tar.zip에서 실행 파일을 임시로 꺼내 분석하고 명시한 사용자명과 확장 바이트로 라이선스를 생성·검증한다. 현재 보존 자료만으로는 실제 제출 입력을 기본값으로 복원할 수 없으므로 해당 인자를 제공해야 한다.

```bash
python solve.py
```

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `reverse/extended-license/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/extended-license/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
