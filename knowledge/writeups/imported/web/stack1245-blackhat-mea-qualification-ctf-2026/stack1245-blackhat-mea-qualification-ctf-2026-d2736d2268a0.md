# Lumen

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-70CA417078942F9B`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: web/Lumen/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Lumen/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

중복 URL 디코딩과 PHP 입력 제한 경고를 이용해 CSP를 제거하고 관리자 봇의 저장 값을 빼내는 웹 문제다.

## Concept

중복 URL 디코딩과 PHP 입력 제한 경고를 이용해 CSP를 제거하고 관리자 봇의 저장 값을 빼내는 웹 문제다.

## Objective

Reproduce the documented solution for Lumen and recover the flag.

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

분할된 퍼센트 인코딩이 두 번 합쳐져 필터가 보지 못한 경로 문자를 만든다. 입력 변수 한도를 넘겨 헤더 설정 전에 경고 출력을 발생시키면 CSP가 적용되지 않고, 이미지 오류 이벤트에서 localStorage 값을 외부로 전송할 수 있다.

**Expected:** Bypass: split %3 + c... across double URL decoding
PHP limit: max_input_vars = 1000
Payload variables: 1001
Buffering: output_buffering = 0
Execution: img onerror
Source: localStorage.flag
Sink: /trace

### analysis: 풀이 및 재현

../solve.py는 ../instance.json의 HTTP 주소로 우회 URL을 만들고 봇을 호출한 뒤 추적 결과에서 플래그를 추출한다.

```bash
python solve.py
```

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `web/Lumen/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Lumen/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
