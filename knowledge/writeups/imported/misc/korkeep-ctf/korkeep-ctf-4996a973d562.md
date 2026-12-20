# php7cmp4re

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C033F43115DEEA9`
> Repository: korkeep/CTF
> Original path: level1/php7cmp4re/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/php7cmp4re/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/1113 php 7.4로 작성된 페이지입니다. 알맞은 Input 값을 입력하고 플래그를 획득하세요.

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/1113 php 7.4로 작성된 페이지입니다. 알맞은 Input 값을 입력하고 플래그를 획득하세요.

## Objective

Reproduce the documented solution for php7cmp4re and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)

## Phases

### exploitation: Solve

1. 7.A 및 7.9의 ASCII 값 2. flag 추출

```bash
7.A: 55 46 65
7.9: 55 46 57
```

### exploitation: Solve (command 2)

1. 7.A 및 7.9의 ASCII 값 2. flag 추출

```bash
FLAG
<REDACTED_FLAG>
```

## Source

- Repository: `korkeep/CTF`
- Path: `level1/php7cmp4re/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/php7cmp4re/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
