# cookie

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3E85E01E8499ABA1`
> Repository: korkeep/CTF
> Original path: level1/cookie/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/cookie/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/6 자바스크립트는 document.cookie 속성을 이용하여 쿠키를 create, delete할 수 있음

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/6 자바스크립트는 document.cookie 속성을 이용하여 쿠키를 create, delete할 수 있음

## Objective

Reproduce the documented solution for cookie and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```js
// 쿠키 스트링: name=user, value=admin
// 속성값: path, expires
let currentDate = new Date();
currentDate.setHours(currentDate.getHours() + 1);
let expires = currentDate.toUTCString();
document.cookie = "user=admin; expires="+expires+"; path=/";
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```js
// 만료 기간을 과거로 바꾸면 쿠키 만료되어 소멸
// 이때 속성값인 path를 확인해서 맞추어야 함
document.cookie = "user=admin; path=/; expires=Thu, 01 Jan 1970 00:00:00 UTC;";
```

## Source

- Repository: `korkeep/CTF`
- Path: `level1/cookie/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/cookie/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
