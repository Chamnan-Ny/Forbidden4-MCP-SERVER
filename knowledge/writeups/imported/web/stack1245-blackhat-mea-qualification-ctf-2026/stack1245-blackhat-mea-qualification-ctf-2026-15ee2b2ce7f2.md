# DeckForge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC22683A8AE58E5F`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: web/DeckForge/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/DeckForge/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

HTML 이미지 변환 기능에서 실행되는 JavaScript와 내부 ChromeDriver를 연결해 파일을 읽는 웹 문제다.

## Concept

HTML 이미지 변환 기능에서 실행되는 JavaScript와 내부 ChromeDriver를 연결해 파일을 읽는 웹 문제다.

## Objective

Reproduce the documented solution for DeckForge and recover the flag.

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

렌더러 안에서 내부 포트를 탐색해 WebDriver 세션을 만들고 더 높은 권한의 러너 컨텍스트를 얻는다. 로컬 디렉터리에서 플래그 파일명을 찾고 내용을 밝기 막대로 인코딩한 JPEG를 반환시켜 복호화한다.

**Expected:** Entry point: /html-to-image
Browser capabilities: JavaScript + file://
Internal service: ChromeDriver
Candidate ports: 38560..38567
Chrome option: --allowed-origins=*
Exfiltration: JPEG grayscale bars

### analysis: 풀이 및 재현

../solve.py는 ../instance.json의 HTTP 주소를 사용해 헬퍼 포트 식별, 세션 생성, 파일 탐색, 이미지 디코딩을 수행한다. 증거는 output/에 저장한다.

```bash
python solve.py
```

**Expected:** output/에 저장한다.

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `web/DeckForge/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/DeckForge/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
