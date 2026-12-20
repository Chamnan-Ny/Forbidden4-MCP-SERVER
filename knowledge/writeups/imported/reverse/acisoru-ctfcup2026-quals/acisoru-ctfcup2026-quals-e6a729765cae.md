# 21 century man | reverse, hardware

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7B3DC26B4DE72C9`
> Repository: acisoru/ctfcup2026-quals
> Original path: reverse/21st-century-man/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/reverse/21st-century-man/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

The purple piper plays his tune. The choir softly sing. Three lullabies in an ancient tongue. For the court of the crimson king. Flag format: <REDACTED_FLAG>

## Concept

The purple piper plays his tune. The choir softly sing. Three lullabies in an ancient tongue. For the court of the crimson king. Flag format: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for 21 century man | reverse, hardware and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Идея
- Сборка задания

## Tools

python, docker

## Phases

### analysis: Идея

Задание на реверс FPGA‑битстрима с небольшой дозой комплексного анализа. Флаг — текст <REDACTED_FLAG>, «зашитый» в аналитическую функцию. Генератор src/generator/lemniscate рендерит строку шрифтом (DejaVu Sans Bold) в многоугольник и строит рациональную функцию с 2940 нулями a_j, расставленными чуть внутри букв (взвешенные точки Лежа, так что |g| выравнивается вдоль контура), и 377 полюсами b_k (суммарной кратности 2292) в дырках букв и промежутках между ними, чтобы те н

**Expected:** g(z) = ∏_j (z − a_j) / ( c · ∏_k (z − b_k)^{m_k} )

### analysis: Сборка задания

Сборка идёт в Docker‑образе с OSS CAD Suite (Dockerfile), make NATIVE=1 … — тулами из $PATH. Степень 2940 выбрана по ёмкости BRAM UP5K: 3317 слов ROM = 26 блоков, ещё 3 занимают FIFO. --holes keep оставляет дырки букв (по полюсу в каждой) вместо прорезей: с ~75 нулями на глиф только так текст остаётся читаемым.

```bash
cd src/generator/lemniscate && cargo build --release
./target/release/text_lemniscate build '<REDACTED_FLAG>' \
    -d 2940 --holes keep --spacing 0.3 --no-map --model ../ice40/model/flag_raw.json
cd ../ice40
make                     # scale_model.py -> gen_rom.py -> yosys -> nextpnr-ice40 -> icepack -> build/g.bin
make cxx device          # битстрим -> C++ -> устройство на pty (build/g_uart), для проверки
make check               # 200 случайных точек против double-precision модели
cd ../../problem && ./build.sh     # сборка в Docker, в бинаре нет путей хост-машины
```

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `reverse/21st-century-man/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/reverse/21st-century-man/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
