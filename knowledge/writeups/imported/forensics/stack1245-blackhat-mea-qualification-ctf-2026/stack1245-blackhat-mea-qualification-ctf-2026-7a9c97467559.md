# Qfact

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D06C3CC32482127C`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: forensics/Qfact/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/forensics/Qfact/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

Windows Defender 격리 저장소에서 악성 HTA와 암호화 파일의 복호 정보를 복구하는 포렌식 문제다.

## Concept

Windows Defender 격리 저장소에서 악성 HTA와 암호화 파일의 복호 정보를 복구하는 포렌식 문제다.

## Objective

Reproduce the documented solution for Qfact and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 핵심 분석
- 풀이 및 재현
- 결과

## Tools

python, file

## Phases

### analysis: 핵심 분석

Defender의 고정 RC4 계층을 해제해 HTA를 복원한다. 스크립트의 문자 코드 배열에서 AES 키를 만들고 호스트 정보에서 IV를 계산해 암호화 파일을 복호화한 뒤 Base64 값을 해석한다.

**Expected:** Input: Evidence.zip
Quarantine layer: fixed Microsoft Defender RC4 key
Payload: HTA
File cipher: AES-256-CBC
IV: MD5(computer_name + username)
Recovered encrypted files: 9

### analysis: 풀이 및 재현

../solve.py는 challenge/Evidence.zip을 읽고 결과를 output/에 기록한다. 성공 시 표준 출력에는 플래그만 기록된다.

```bash
python solve.py
```

**Expected:** output/에 기록한다.

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `forensics/Qfact/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/forensics/Qfact/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
