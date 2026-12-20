# XSS 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91421554D9FFAD65`
> Repository: korkeep/CTF
> Original path: level1/XSS-2/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/XSS-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** CTF
**Difficulty:** 

## Description

문제 설명: 이전 xss_memo_leak 문제와 전체 구조(bot이 flag=FLAG 쿠키를 들고 /vuln?param=...을 방문, /memo 전역 변수로 데이터 유출)는 동일하지만, /vuln이 더 이상 입력값을 서버에서 그대로 반환하지 않고 고정된 템플릿만 반환합니다. 대신 템플릿 내 JavaScript가 param 값을 innerHTML에 삽입하는 DOM-based XSS 문제입니다.

## Concept

문제 설명: 이전 xss_memo_leak 문제와 전체 구조(bot이 flag=FLAG 쿠키를 들고 /vuln?param=...을 방문, /memo 전역 변수로 데이터 유출)는 동일하지만, /vuln이 더 이상 입력값을 서버에서 그대로 반환하지 않고 고정된 템플릿만 반환합니다. 대신 템플릿 내 JavaScript가 param 값을 innerHTML에 삽입하는 DOM-based XSS 문제입니다.

## Objective

Reproduce the documented solution for XSS 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 취약점: DOM-based XSS (`innerHTML` 삽입)
- 취약점: DOM-based XSS (`innerHTML` 삽입)** (command 2)
- 취약점: DOM-based XSS (`innerHTML` 삽입)** (command 3)
- Solve 😈

## Tools

python

## Phases

### analysis: **취약점: DOM-based XSS (`innerHTML` 삽입)**

서버는 입력값을 전혀 반영하지 않지만, 클라이언트 JS가 URL의 param 쿼리값을 읽어 innerHTML에 그대로 삽입하기 때문에 취약점이 서버가 아닌 브라우저 단에서 발생합니다. /flag에 제출한 param을 가지고 bot이 FLAG 쿠키를 보유한 채 /vuln?param=...을 방문하는 구조는 이전 문제와 동일합니다. 외부 webhook이 없으므로, 이전과 동일하게 같은 서버의 /memo 전역 변수를 탈취 통로로 사용합니다.

```python
@app.route("/vuln")
def vuln():
    return render_template("vuln.html")   # 서버는 고정 HTML만 반환, param reflect 없음
```

### analysis: **취약점: DOM-based XSS (`innerHTML` 삽입)** (command 2)

서버는 입력값을 전혀 반영하지 않지만, 클라이언트 JS가 URL의 param 쿼리값을 읽어 innerHTML에 그대로 삽입하기 때문에 취약점이 서버가 아닌 브라우저 단에서 발생합니다. /flag에 제출한 param을 가지고 bot이 FLAG 쿠키를 보유한 채 /vuln?param=...을 방문하는 구조는 이전 문제와 동일합니다. 외부 webhook이 없으므로, 이전과 동일하게 같은 서버의 /memo 전역 변수를 탈취 통로로 사용합니다.

Documented artifact:

  var x = new URLSearchParams(location.search);
  document.getElementById("vuln").innerHTML = x.get("param"); // ← 클라이언트에서 검증 없이 삽입

### analysis: **취약점: DOM-based XSS (`innerHTML` 삽입)** (command 3)

서버는 입력값을 전혀 반영하지 않지만, 클라이언트 JS가 URL의 param 쿼리값을 읽어 innerHTML에 그대로 삽입하기 때문에 취약점이 서버가 아닌 브라우저 단에서 발생합니다. /flag에 제출한 param을 가지고 bot이 FLAG 쿠키를 보유한 채 /vuln?param=...을 방문하는 구조는 이전 문제와 동일합니다. 외부 webhook이 없으므로, 이전과 동일하게 같은 서버의 /memo 전역 변수를 탈취 통로로 사용합니다.

```python
check_xss(param, {"name": "flag", "value": FLAG.strip()})
```

### exploitation: Solve 😈

/flag의 param payload 결과: memo_text에 flag=DH{...} 형태로 FLAG 쿠키 값이 기록됨

Documented artifact:

### exploitation: Solve 😈 (command 2)

/flag의 param payload 결과: memo_text에 flag=DH{...} 형태로 FLAG 쿠키 값이 기록됨

```python
import requests

base = "http://host:port"
payload = ""

# 1. bot이 flag 쿠키를 들고 /vuln?param=... 방문 -> innerHTML 삽입 -> onerror 실행 -> /memo로 쿠키 유출
requests.post(f"{base}/flag", data={"param": payload})

# 2. /memo에서 유출된 쿠키(FLAG 포함) 확인
r = requests.get(f"{base}/memo")
print(r.text)
```

## Source

- Repository: `korkeep/CTF`
- Path: `level1/XSS-2/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/XSS-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
