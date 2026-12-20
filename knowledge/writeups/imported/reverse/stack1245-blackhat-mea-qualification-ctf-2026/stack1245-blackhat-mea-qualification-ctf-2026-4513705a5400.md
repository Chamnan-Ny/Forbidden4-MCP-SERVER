# free-agentic-tool

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F58E1071BAABCF9`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: reverse/free-agentic-tool/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/free-agentic-tool/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

Go로 작성된 Windows 실행 파일과 PCAP에서 결정적 X25519 세션과 최종 암호문을 복원하는 문제다.

## Concept

Go로 작성된 Windows 실행 파일과 PCAP에서 결정적 X25519 세션과 최종 암호문을 복원하는 문제다.

## Objective

Reproduce the documented solution for free-agentic-tool and recover the flag.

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

내장 AES-CBC 키로 디버그 자료를 열어 사용자명과 호스트명을 얻는다. 이 값에서 결정적 X25519 개인키를 만들고 세션 패킷을 복호화하며, 캡처에 종속된 최종 스트림으로 Base64 평문을 복원한다.

**Expected:** Input: dist.zip
Executable: Go 1.20.5 PE
Debug archive: AES-CBC
Key agreement: deterministic X25519(username + '_' + hostname)
Capture: init/session packets
Final t7 recovery: embedded capture-specific T7_STREAM

### analysis: 풀이 및 재현

../solve.py는 challenge/dist.zip을 직접 읽어 전체 복구 경로를 수행한다. 성공 출력은 플래그만 남기고 상세 값은 명시적 verbose 옵션에서만 표시한다.

```bash
python solve.py
```

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `reverse/free-agentic-tool/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/free-agentic-tool/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
