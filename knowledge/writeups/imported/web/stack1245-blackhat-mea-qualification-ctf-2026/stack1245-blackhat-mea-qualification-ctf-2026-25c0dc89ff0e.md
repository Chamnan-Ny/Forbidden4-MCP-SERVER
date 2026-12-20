# Dead Drop - Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0E9D8D697A01D84E`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: web/Dead Drop/analysis/original-write-up.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Dead%20Drop/analysis/original-write-up.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

대회명: BlackHat MEA Qualification CTF 2026 문제명: Dead Drop 분야: web 환경 및 접속 정보: vm.json 현재 상태: solved

## Concept

대회명: BlackHat MEA Qualification CTF 2026 문제명: Dead Drop 분야: web 환경 및 접속 정보: vm.json 현재 상태: solved

## Objective

Reproduce the documented solution for Dead Drop - Write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CSS validator와 HTML parser의 불일치
- Private pickup log를 이용한 self-exfiltration
- Solver 또는 Exploit
- Solver 또는 Exploit (command 2)

## Tools

python

## Phases

### analysis: CSS validator와 HTML parser의 불일치

서버의 theme validator는 url(), @ rule, custom property, value attribute selector 및 image를 만들 수 있는 선언을 거부했다. 반면 정상 CSS comment는 허용했다. 문제는 검사를 통과한 문자열을 HTML template이 그대로 안에 삽입한다는 점이다. CSS parser는 다음 payload 전체를 comment로 해석하지만, HTML raw-text tokenizer는 CSS comment 문법을 모르므로 comment 안의 도 실제 종료 태그로 처리한다. 따라서 validator에는 무해한 comment 하나로 보이면서 Chrome에는 ATTACKER_CSS가 별도의 활성 stylesheet로 생성된다. 실제 원격 검증에서 단순 image breakout과 background URL breakout 모두 302로 저장됐다.

Documented artifact:
/*ATTACKER_CSS*/

### exfiltration: Private pickup log를 이용한 self-exfiltration

GET /px/?m=를 호출한 뒤 owner 전용 /post//views를 조회하면 다음 형태가 반환됐다. 첫 drop을 collector로 만들면 이후 courier probe의 CSS 요청을 모두 /px/에 기록할 수 있다. 외부 webhook이나 callback 서버는 필요하지 않다. breakout 안쪽에서 body:has([*="<REDACTED_FLAG> 후보마다 만들었다. 일치한 규칙만 고유 marker URL을 background image로 요청하므로 pickup log에서 다음 한 글자를 식별할 수 있다. 여러 후보 규칙이 같은 body에 적용될 때 cascade로 URL이 덮이지 않도록 각 후보를 CSS custom property에 저장하고, 마지막 background-image에서

**Expected:** [{"beacon":"/px/15?m=markerABC&extra=hello","at":1788603016324}]

### exploitation: Solver 또는 Exploit

프로젝트 로컬 Python 3.12 가상환경과 requests 2.34.2를 사용한다. 성공 시 마지막 줄에 flag를 출력한다. bot 큐가 느리면 --wait 30으로 courier 방문 대기 시간만 늘릴 수 있다. 연결이 끊긴 실행은 work/last-run.json의 last_prefix를 다음처럼 재사용할 수 있다.

```bash
..\..\.venv\Scripts\python.exe .\solve.py `
  --url http://k84e2c92879e2e11c9a50a9313232ca0e.playat.flagyard.com `
  --wait 20
```

### exploitation: Solver 또는 Exploit (command 2)

프로젝트 로컬 Python 3.12 가상환경과 requests 2.34.2를 사용한다. 성공 시 마지막 줄에 flag를 출력한다. bot 큐가 느리면 --wait 30으로 courier 방문 대기 시간만 늘릴 수 있다. 연결이 끊긴 실행은 work/last-run.json의 last_prefix를 다음처럼 재사용할 수 있다.

```bash
..\..\.venv\Scripts\python.exe .\solve.py `
  --url http://.playat.flagyard.com `
  --attribute value --prefix '<REDACTED_FLAG>'
```

### analysis: 검증 결과

ast.parse() 구문 검사: AST_OK pickup log query marker: 원격에서 실제 확인 courier-only attribute discovery: value 최초 복구: transient 연결 종료 후 checkpoint에서 재개하여 flag 완성 독립 재실행: 새 collector 76, discovery post 77, prefix probe posts 78–110에서 동일 flag 완성 work/last-run.json: collector health marker, 모든 복구 prefix와 post ID 보존, 세션 cookie 미포함 flag: UTF-8, BOM·개행 없음, 41 bytes validate_solution.py --expected-name "Dead Drop" --flag-format "<REDACTED_FLAG>": PASS 검증된 flag:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `web/Dead Drop/analysis/original-write-up.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Dead%20Drop/analysis/original-write-up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
