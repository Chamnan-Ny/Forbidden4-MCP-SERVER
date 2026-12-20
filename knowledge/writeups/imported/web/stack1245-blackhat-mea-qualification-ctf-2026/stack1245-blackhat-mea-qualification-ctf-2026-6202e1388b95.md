# Huddle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-711D5E50A96E6991`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: web/Huddle/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Huddle/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

접두사 MAC 길이 확장과 QuickTime 외부 데이터 참조를 이어 붙여 서버 파일을 읽는 웹 문제다.

## Concept

접두사 MAC 길이 확장과 QuickTime 외부 데이터 참조를 이어 붙여 서버 파일을 읽는 웹 문제다.

## Objective

Reproduce the documented solution for Huddle and recover the flag.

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

비밀 길이를 반영한 SHA-256 길이 확장으로 소유자 권한과 영상 기능을 활성화한다. 외부 데이터 참조를 가진 QuickTime 파일이 서버 파일을 프레임 데이터로 읽게 하고, 사용자 팔레트로 픽셀을 플래그 바이트에 매핑한다.

**Expected:** MAC: SHA-256(secret || message)
Secret length: 12 bytes
Privilege: owner + video enabled
Container: QuickTime dref external reference
Target: /flag.txt
Decode: custom palette over JPEG

### analysis: 풀이 및 재현

../solve.py는 ../instance.json의 HTTP 주소를 사용해 토큰 변조, 업로드, 썸네일 회수, 픽셀 복호화를 수행한다.

```bash
python solve.py
```

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `web/Huddle/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Huddle/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
