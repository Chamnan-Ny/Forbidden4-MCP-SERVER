# Нищета

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57898719A414943D`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: niwhta/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/niwhta/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

В ультрамодном коворкинге всё просто. Две зоны: «Нищета» и «Покой». Никаких каст, никакой дискриминации... только аппаратный модуль, который решает, в какую зону тебе идти. На входе устройство с кнопками молча мигает и показывает какие-то хексы. Сотрудники уверяют, что это нормально, просто диагностика. Некоторые посетители пытаются читать их как сигналы судьбы. Но иногда система ведёт себя странно. Людей внезапно пускает туда, куда их не должно пускать. Но жалоб никто не пишет — вдруг, это какая-то премиум-функция. Поговаривают, кто-то видел, как один умелец заставил устройство вывести на экран alfa{...}. Разберись, что на самом деле происходит внутри: peace_6ce0fda.tar.gz.

## Concept

В ультрамодном коворкинге всё просто. Две зоны: «Нищета» и «Покой». Никаких каст, никакой дискриминации... только аппаратный модуль, который решает, в какую зону тебе идти. На входе устройство с кнопками молча мигает и показывает какие-то хексы. Сотрудники уверяют, что это нормально, просто диагностика. Некоторые посетители пытаются читать их как сигналы судьбы. Но иногда система ведёт себя странно. Людей внезапно пускает туда, куда их не должно пускать. Но жалоб никто не пишет — вдруг, это какая-то премиум-функция. Поговаривают, кто-то видел, как один умелец заставил устройство вывести на экран alfa{...}. Разберись, что на самом деле происходит внутри: peace_6ce0fda.tar.gz.

## Objective

Reproduce the documented solution for Нищета and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. Trigger-условие активации скрытого режима
- 6. Ошибочная и правильная формула `M_324[0..3]
- 8. Векторизованный перебор
- 9. Верификация на симуляторе

## Tools

python

## Phases

### analysis: 3. Trigger-условие активации скрытого режима

Анализ peace.v (строки 52078–52092) даёт условие переключения: Скрытый режим активируется, когда: байт M_324[0][39:32] == 0x7B ({) И байт M_324[3][127:120] == 0x7D (}) Это границы флага alfa{...}. Иначе говоря, чтобы устройство показало текст, само AES-преобразование первых четырёх набранных байт должно случайно дать M_324[0], оканчивающийся на alfa{, а M_324[3] — на }.

Documented artifact:
_00138_ = OR четырёх условий, проверяющих M_324[0][39:32] == 0x7B  // '{'
_00145_ = OR четырёх условий, проверяющих M_324[3][127:120] == 0x7D // '}'
_00146_ = _00138_ | _00145_

### analysis: 6. Ошибочная и правильная формула `M_324[0..3]`

Первая попытка использовала ту же AES-схему, что и в «Покое»: 16-байтовый блок ввода, прогоняется через 9 раундов + финальный, на выходе — M_324[i] после XOR с per-row маской из ROM _M_00331_. Сошлось только для строки 0. Строки 1, 2, 3 систематически отличались. Корень — в ветке _00793_[2] = 1 (скрытый режим) нетлист подаёт в AES не обычный 64-байтовый input register, а специальный 16-байтовый блок, в который зашит индекс строки: Байт row влияет на старший байт состояния через биты 120 и 121. П

```python
def pt_for_M324(row: int, b0, b1, b2, b3) -> bytes:
    # row попадает в старший байт через биты 120–121 (первый байт состояния)
    return bytes([row]) + bytes([0] * 11) + bytes([b3, b2, b1, b0])

M_324[row] = AES(pt_for_M324(row, M_160[0], M_160[1], M_160[2], M_160[3])) XOR mask[row]
```

### analysis: 8. Векторизованный перебор

solve/niwhta_solver.py делает следующее: 1. Берёт CHARSET из 80 типизируемых на T9 символов. 2. Батчами по 1М перебирает 4-байтовые префиксы, целиком на NumPy: строит 16-байтовое state с row=0 и зашитыми 4 байтами префикса; прогоняет 9 раундов AES через 144 T-таблицы из peace.v; применяет финальный round (16 S-box'ов с key_in, key_out); XOR'ит с per-row маской из _M_00331_[0]. 3. Фильтрует по байтам [15..11] == "alfa{". 4. Для выживших проверяет row=3, байт [0] == '}'. Полный поиск занимает неск

**Expected:** y4am
...
9*4 4*1 2*2 6*2
...
alfa{niwhta_or_p
okoy_decided_in_
silicon_6fb9b724
9ff149931f8b959}

### analysis: 9. Верификация на симуляторе

Финальная проверка через cocotb-симуляцию: Результат: screen_probe.py дополнительно снял реальный OLED-снимок по байтам framebuffer'а и подтвердил совпадение.

```bash
cd niwhta/solve
POKOY_TEXT=y4am ../../pokoy/solve/venv/bin/python3 visual_probe.py
```

**Expected:** TRIGGER: FIRED
row 0: 'alfa{niwhta_or_p'
row 1: 'okoy_decided_in_'
row 2: 'silicon_6fb9b724'
row 3: '9ff149931f8b959}'

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `niwhta/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/niwhta/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
