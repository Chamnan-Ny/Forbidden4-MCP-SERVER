# Reduce, Reuse, Recycle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE7F935C8B511CEE`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: crypto/Reduce, Reuse, Recycle/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Reduce,%20Reuse,%20Recycle/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

같은 키와 nonce를 재사용한 AES-GCM 및 부분 태그 노출을 결합해 키 재료를 복구하는 문제다.

## Concept

같은 키와 nonce를 재사용한 AES-GCM 및 부분 태그 노출을 결합해 키 재료를 복구하는 문제다.

## Objective

Reproduce the documented solution for Reduce, Reuse, Recycle and recover the flag.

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

선택 평문의 길이를 바꿔 GHASH 식의 미지수를 제한하고 첫 번째 키의 해시 서브키를 복원한다. 완전한 태그를 재구성한 뒤 두 번째 키로 처리되는 nonce 질의에 필요한 값을 구한다.

**Expected:** Primitive: AES-GCM
Fault: identical nonce reused across alternating keys
Leak: alternating authentication-tag nibbles
Chosen UTF-8 lengths: 47, 48, 49, 50
Recovery: GF(2) equations -> GHASH H -> full tags -> nonce value

### analysis: 풀이 및 재현

../solve.py는 ../instance.json의 TCP 주소를 사용한다. 기본 실행은 기존 원격 풀이 경로이며, 자체 검사는 별도 옵션으로 유지했다.

```bash
python solve.py
```

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `crypto/Reduce, Reuse, Recycle/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Reduce,%20Reuse,%20Recycle/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
