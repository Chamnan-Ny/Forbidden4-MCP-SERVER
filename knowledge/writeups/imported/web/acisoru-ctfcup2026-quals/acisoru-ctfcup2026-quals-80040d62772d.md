# compuuuter | web, beginner

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6202EF43033CAB0E`
> Repository: acisoru/ctfcup2026-quals
> Original path: web/compuuuter/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/web/compuuuter/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Только public/compuuuter.zip (исходники сервиса, whitebox).

## Concept

Только public/compuuuter.zip (исходники сервиса, whitebox).

## Objective

Reproduce the documented solution for compuuuter | web, beginner and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Идея
- Решение

## Tools

python

## Phases

### analysis: Идея

Scratch-подобный «граф-компьютер»: участник собирает блоки с числовыми операциями, загружает граф в виде JSON, вычисляет его и читает результат каждой ноды. Нода выглядит так: type выбирает операцию (const, add, sub, mul, xor, and, or, shl, shr, mod), args — это id нод, чьи результаты читаются. Граф можно загрузить, пропатчить, вычислить и прочитать результаты. Есть скрытый опкод type 1337, который выдаёт байты флага как little-endian целое. Использовать его «нельзя»: compute начинается с провер

**Expected:** { "id": 1, "type": 2, "args": [10, 11] }

### analysis: Решение

1. Загружаем граф: N нод-наполнителей const с id 7 + k*(261-1) (k = 0..N-1) — «секундомер» — плюс безобидная выходная нода id=1, последней, чтобы она считалась после всего наполнителя. 2. В одном потоке шлём POST /compute. Guard проходит (на 1337 никто не ссылается), начинается медленная O(n²) сборка/вычисление. 3. Через ~0.3 с (guard давно завершён, сборка молотит) шлём PATCH {"id":1,"type":1337,"args":[]}. 4. Когда вычисление дойдёт до ноды 1, оно прочитает type == 1337, выполнит опкод флага,

```bash
python3 solve.py http:// 6000
ctfcup{...}
```

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `web/compuuuter/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/web/compuuuter/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
