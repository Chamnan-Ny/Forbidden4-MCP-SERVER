# Whisper

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6ED174ABCE868712`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: forensics/Whisper/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/forensics/Whisper/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

Ollama 사용 흔적과 삭제된 스크립트에서 암호화 세션의 비밀번호를 재구성하는 포렌식 문제다.

## Concept

Ollama 사용 흔적과 삭제된 스크립트에서 암호화 세션의 비밀번호를 재구성하는 포렌식 문제다.

## Objective

Reproduce the documented solution for Whisper and recover the flag.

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

대화 기록에서 스크립트가 입력받은 문구를 확인하고 삭제된 코드의 BLAKE2b 파생 방식을 재현한다. 얻은 비밀번호로 WinZip AES 세션을 열고 내부 CSV의 Base64 값을 해석한다.

**Expected:** Input: whisper_evidence.tar.zip
History: .ollama/history
Deleted script: cache_mgr.py
Derivation: BLAKE2b
Container: WinZip AES session.zip
Recovered record: internal_api_keys.csv -> master_vault

### analysis: 풀이 및 재현

../solve.py는 challenge/whisper_evidence.tar.zip을 읽고 중간 결과를 output/ 아래에 저장할 수 있다. 기본 성공 출력은 플래그뿐이다.

```bash
python solve.py
```

**Expected:** output/ 아래에 저장할 수 있다.

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `forensics/Whisper/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/forensics/Whisper/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
