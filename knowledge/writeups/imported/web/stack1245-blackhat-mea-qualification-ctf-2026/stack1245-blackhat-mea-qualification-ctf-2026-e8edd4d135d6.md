# Dead Drop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73457EE985A128D6`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: web/Dead Drop/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Dead%20Drop/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

CSS 검사기와 HTML 파서의 해석 차이를 이용해 비공개 픽업 로그를 유출하는 웹 문제다.

## Concept

CSS 검사기와 HTML 파서의 해석 차이를 이용해 비공개 픽업 로그를 유출하는 웹 문제다.

## Objective

Reproduce the documented solution for Dead Drop and recover the flag.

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

CSS 주석처럼 보이는 문자열이 HTML raw-text 종료 태그로 해석되게 만들어 새 스타일 블록을 삽입한다. 속성 선택자와 외부 배경 요청을 이용해 플래그 속성과 값을 접두사 단위로 복구한다.

**Expected:** Breakout: /*ATTACKER_CSS*/
Target: private pickup log
Discovery: CSS attribute selectors
Exfiltration: external background requests
Recovery: prefix oracle over the value attribute

### analysis: 풀이 및 재현

../solve.py는 ../instance.json의 HTTP 주소를 읽고 수집용 드롭 생성, 봇 신고, 속성 탐색, 값 복구를 자동화한다. 진행 상태는 output/에 기록한다.

```bash
python solve.py
```

**Expected:** output/에 기록한다.

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `web/Dead Drop/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Dead%20Drop/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
