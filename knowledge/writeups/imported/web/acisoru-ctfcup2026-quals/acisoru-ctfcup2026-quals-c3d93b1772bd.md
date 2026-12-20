# Hide network — решение

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FB7DAB0EAB39E5C8`
> Repository: acisoru/ctfcup2026-quals
> Original path: web/hidden-network/solve/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/web/hidden-network/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Поднять стенд с EPC (нужен /dev/net/tun) можно так: Ожидаемый результат — единственная строка с ctfcup{...}. После проверки: solve.py использует только публичный HTTP-порт фемтосоты. Он не обращается к Docker API, файлам EPC или опубликованному S1-порту: такого порта у стенда нет.

## Concept

Поднять стенд с EPC (нужен /dev/net/tun) можно так: Ожидаемый результат — единственная строка с ctfcup{...}. После проверки: solve.py использует только публичный HTTP-порт фемтосоты. Он не обращается к Docker API, файлам EPC или опубликованному S1-порту: такого порта у стенда нет.

## Objective

Reproduce the documented solution for Hide network — решение and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Быстрый запуск
- Быстрый запуск (command 2)

## Tools

curl, python, docker

## Phases

### analysis: Быстрый запуск

Поднять стенд с EPC (нужен /dev/net/tun) можно так: Ожидаемый результат — единственная строка с ctfcup{...}. После проверки: solve.py использует только публичный HTTP-порт фемтосоты. Он не обращается к Docker API, файлам EPC или опубликованному S1-порту: такого порта у стенда нет.

```bash
cd femtocell_web/deploy
FEMTO_WEB_PORT=58080 docker compose --profile epc-lab up --detach --no-build
python3 solve.py --base-url http://127.0.0.1:58080
```

### analysis: Быстрый запуск (command 2)

Поднять стенд с EPC (нужен /dev/net/tun) можно так: Ожидаемый результат — единственная строка с ctfcup{...}. После проверки: solve.py использует только публичный HTTP-порт фемтосоты. Он не обращается к Docker API, файлам EPC или опубликованному S1-порту: такого порта у стенда нет.

```bash
docker compose --profile epc-lab down --remove-orphans
```

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `web/hidden-network/solve/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/web/hidden-network/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
