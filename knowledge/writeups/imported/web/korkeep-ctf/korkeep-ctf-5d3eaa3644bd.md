# simple web request

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-895769F190FB1BDA`
> Repository: korkeep/CTF
> Original path: level1/simple-web-request/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/simple-web-request/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/830 STEP 1~2를 거쳐 FLAG 페이지에 도달하면 플래그가 출력됩니다. 플래그는 flag.txt 파일과 FLAG 변수에 있습니다.

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/830 STEP 1~2를 거쳐 FLAG 페이지에 도달하면 플래그가 출력됩니다. 플래그는 flag.txt 파일과 FLAG 변수에 있습니다.

## Objective

Reproduce the documented solution for simple web request and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

python

## Phases

### exploitation: Solve

1. app.py에 있는 코드 분석해서 step 1 통과 2. app.py에 있는 코드 분석해서 step 2 통과 3. flag 추출

```python
if prm1 == "getget" and prm2 == "rerequest":
    return redirect(url_for("step2", prev_step_num = step1_num))
```

### exploitation: Solve (command 2)

1. app.py에 있는 코드 분석해서 step 1 통과 2. app.py에 있는 코드 분석해서 step 2 통과 3. flag 추출

```python
if prm1 == "pooost" and prm2 == "requeeest":
    return render_template("flag.html", flag_txt=FLAG)
```

### exploitation: Solve (command 3)

1. app.py에 있는 코드 분석해서 step 1 통과 2. app.py에 있는 코드 분석해서 step 2 통과 3. flag 추출

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `korkeep/CTF`
- Path: `level1/simple-web-request/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/simple-web-request/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
