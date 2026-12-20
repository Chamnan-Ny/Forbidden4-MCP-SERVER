# compuuuter — разбор

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE30BEE76AC17274`
> Repository: acisoru/ctfcup2026-quals
> Original path: web/compuuuter/solve/WRITEUP.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/web/compuuuter/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Маленький потоковый «граф-компьютер». Каждая нода — это где type выбирает числовую операцию (const, add, sub, mul, xor, and, or, shl, shr, mod), а args — id нод, чьи выходы читаются. Граф можно загрузить, пропатчить, вычислить и прочитать результаты. Есть скрытый опкод type 1337, чей выход — байты флага как little-endian целое. Пользоваться им «не положено»: compute начинается с guard, который отклоняет любую ноду с type == 1337. А patch такой проверки не делает — это «просто правка».

## Concept

Маленький потоковый «граф-компьютер». Каждая нода — это где type выбирает числовую операцию (const, add, sub, mul, xor, and, or, shl, shr, mod), а args — id нод, чьи выходы читаются. Граф можно загрузить, пропатчить, вычислить и прочитать результаты. Есть скрытый опкод type 1337, чей выход — байты флага как little-endian целое. Пользоваться им «не положено»: compute начинается с guard, который отклоняет любую ноду с type == 1337. А patch такой проверки не делает — это «просто правка».

## Objective

Reproduce the documented solution for compuuuter — разбор and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Приложение
- Баг: TOCTOU между проверкой и вычислением
- Секундомер: hash flooding питоновского dict
- Эксплоит

## Tools

nmap, python

## Phases

### analysis: Приложение

Маленький потоковый «граф-компьютер». Каждая нода — это где type выбирает числовую операцию (const, add, sub, mul, xor, and, or, shl, shr, mod), а args — id нод, чьи выходы читаются. Граф можно загрузить, пропатчить, вычислить и прочитать результаты. Есть скрытый опкод type 1337, чей выход — байты флага как little-endian целое. Пользоваться им «не положено»: compute начинается с guard, который отклоняет любую ноду с type == 1337. А patch такой проверки не делает — это «просто правка».

**Expected:** { "id": 1, "type": 2, "args": [10, 11] }

### analysis: Баг: TOCTOU между проверкой и вычислением

Guard и вычисление разнесены во времени, а patch может изменить ноду на месте (тот же объект, на который ссылается таблица) из другого запроса. Если переключить type выходной ноды на 1337 *после* прохождения guard, но *до* того как вычисление дойдёт до неё — guard её не видел, а вычисление спокойно выполнит опкод флага. Проблема одна: у нормального графа окно между проверкой и использованием — микросекунды. Его надо растянуть.

```python
def compute(nodes):
    guard(nodes)                    # TIME OF CHECK: ни одной ноды с типом 1337
    nmap = {}
    for node in nodes:              # строим индекс (держит живые ссылки)
        nmap[node["id"]] = node
    ... evaluate ...                # TIME OF USE: читает node["type"] вживую
```

### analysis: Секундомер: hash flooding питоновского dict

Индекс нод — обычный dict по id ноды. Python не рандомизирует хеши целых: на 64-битном CPython для неотрицательного n Значит у каждого id вида BASE + k*(261 - 1) *один и тот же* хеш. В dict ключи с равным хешем делят слот и одну и ту же последовательность проб, то есть схлопываются в одну цепочку коллизий (ресайз не помогает: полный хеш одинаков, в большей таблице они снова коллизируют). Вставка и поиск n таких ключей — это O(n²). Тысячи нод-наполнителей превращают прогон в секунды — этого с зап

Documented artifact:
hash(n) == n % (2**61 - 1)          # 2**61-1 = 2305843009213693951

### analysis: Эксплоит

1. Загружаем граф: N нод-наполнителей const с id 7 + k*(261-1) (k = 0..N-1) — секундомер — плюс безобидная выходная нода id=1, поставленная последней, чтобы считаться после всего наполнителя. 2. В одном потоке стреляем POST /compute. Guard проходит (на 1337 никто не ссылается), затем начинается медленная O(n²) сборка/вычисление. 3. Через ~0.3 с (guard давно отработал, сборка молотит) шлём PATCH {"id":1,"type":1337,"args":[]}. 4. Когда вычисление наконец дойдёт до ноды 1, оно прочитает type == 13

```bash
python3 solve.py http:// 6000
ctfcup{...}
```

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `web/compuuuter/solve/WRITEUP.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/web/compuuuter/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
