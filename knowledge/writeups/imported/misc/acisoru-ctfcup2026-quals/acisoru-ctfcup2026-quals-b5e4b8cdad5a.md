# Ровный робот | misc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-316010201BEE79AE`
> Repository: acisoru/ctfcup2026-quals
> Original path: misc/flygammon/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/misc/flygammon/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Блокчейн-таск средне-высокой сложности: нужно обыграть ончейн-бота в нарды («плодовую мушку») 20 партий подряд, чтобы получить флаг. Контракты честные, кости — VRF с доказательством, проверяемым ончейн. Но у группы VRF гладкий порядок, поэтому игрок может восстановить секретный ключ оракула атакой на дискретный логарифм (Pohlig–Hellman) и предсказать каждый бросок. Зная кости заранее, игра становится детерминированной, и «непобедимая» мушка, оптимальная по матожиданию, обыгрывается.

## Concept

Блокчейн-таск средне-высокой сложности: нужно обыграть ончейн-бота в нарды («плодовую мушку») 20 партий подряд, чтобы получить флаг. Контракты честные, кости — VRF с доказательством, проверяемым ончейн. Но у группы VRF гладкий порядок, поэтому игрок может восстановить секретный ключ оракула атакой на дискретный логарифм (Pohlig–Hellman) и предсказать каждый бросок. Зная кости заранее, игра становится детерминированной, и «непобедимая» мушка, оптимальная по матожиданию, обыгрывается.

## Objective

Reproduce the documented solution for Ровный робот | misc and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Выдать участникам
- Сборка и запуск инстанса (Docker)
- Решение и локальный end-to-end

## Tools

curl, python, docker

## Phases

### analysis: Выдать участникам

flygammon-handout.tgz Источник раздатки — папка handout/. Перепаковать:

```bash
tar -czf flygammon-handout.tgz -C . handout
```

### analysis: Сборка и запуск инстанса (Docker)

Всё работает на одном порту :8545, JSON-RPC (POST) для cast/web3 — на http://127.0.0.1:8545. При каждом запуске инстанс генерирует свежие параметры VRF и случайный ключ оракула. Секрет оракула не попадает ни в цепочку, ни в RPC для игрока: RPC проксируется, чит-методы anvil/evm заблокированы. На платформе настоящий флаг записывается в /flag.txt, переменная FLAG — только локальный фолбэк.

```bash
docker compose up --build
curl -s http://127.0.0.1:8545/        # RPC, ключ игрока, адрес контракта, цель
curl -s http://127.0.0.1:8545/flag    # флаг после isSolved()
```

### analysis: Решение и локальный end-to-end

При factor_bits около 40 дискретный логарифм на чистом Python считается примерно 10 секунд; для быстрых итераций можно уменьшить.

```bash
python3 tools/e2e.py 20 60 40             # N=20, budget=60, factor_bits=40: anvil + деплой + daemon + решение
python3 tools/instance_local.py 2 12 24   # проверка инфраструктуры через rpc_proxy (без Docker)
```

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `misc/flygammon/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/misc/flygammon/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
