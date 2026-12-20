# Покой

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F03EB24A7D6C771`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: pokoy/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/pokoy/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

В ультрамодном коворкинге всё просто. Две зоны: «Нищета» и «Покой». Никаких каст, никакой дискриминации... только аппаратный модуль, который решает, в какую зону тебе идти. На входе устройство с кнопками молча мигает и показывает какие-то хексы. Сотрудники уверяют, что это нормально, просто диагностика. Некоторые посетители пытаются читать их как сигналы судьбы. Один отчаянный парень набрал на клавиатуре устройства флаг от этого задания. Когда закончил, на экране было: 71 80 dd 08 6c 43 37 6b 3c a8 e2 68 6d 0a 97 9b f8 23 b9 66 6a b9 92 d3 cd ad 80 cf e8 5a ed 1f c5 c4 6c 60 c0 a3 a5 c9 11 a1 d1 98 f1 83 53 95 53 e4 b9 7c 16 5f c4 3b a3 f5 1e 12 53 1f ea ca Что же он набрал на клавиатуре? pe

## Concept

В ультрамодном коворкинге всё просто. Две зоны: «Нищета» и «Покой». Никаких каст, никакой дискриминации... только аппаратный модуль, который решает, в какую зону тебе идти. На входе устройство с кнопками молча мигает и показывает какие-то хексы. Сотрудники уверяют, что это нормально, просто диагностика. Некоторые посетители пытаются читать их как сигналы судьбы. Один отчаянный парень набрал на клавиатуре устройства флаг от этого задания. Когда закончил, на экране было: 71 80 dd 08 6c 43 37 6b 3c a8 e2 68 6d 0a 97 9b f8 23 b9 66 6a b9 92 d3 cd ad 80 cf e8 5a ed 1f c5 c4 6c 60 c0 a3 a5 c9 11 a1 d1 98 f1 83 53 95 53 e4 b9 7c 16 5f c4 3b a3 f5 1e 12 53 1f ea ca Что же он набрал на клавиатуре? pe

## Objective

Reproduce the documented solution for Покой and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. Восстановление раундовых ключей из таблиц
- 3. Восстановление раундовых ключей из таблиц (command 2)

## Tools

python

## Phases

### analysis: 3. Восстановление раундовых ключей из таблиц

Для каждой T-таблицы перебираем 256 кандидатов key_in ∈ [0, 255]: где b — номер байта (0–3) внутри 32-битного слова T-таблицы. Если формула выполняется для всех 256 входов — кандидат является раундовым ключом позиции (round, row, col). Для финальных S-box'ов аналогично, но без MixColumns: Это даёт (key_in, key_out) для каждого из 16 байт последнего раунда. Реализация — solve/solve.py, функция extract_table_info() (строки 77–106).

Documented artifact:
T[x]  ==  AES_T_standard_b[AES_SBox(x ^ key_in)] ^ const_mask

### analysis: 3. Восстановление раундовых ключей из таблиц (command 2)

Для каждой T-таблицы перебираем 256 кандидатов key_in ∈ [0, 255]: где b — номер байта (0–3) внутри 32-битного слова T-таблицы. Если формула выполняется для всех 256 входов — кандидат является раундовым ключом позиции (round, row, col). Для финальных S-box'ов аналогично, но без MixColumns: Это даёт (key_in, key_out) для каждого из 16 байт последнего раунда. Реализация — solve/solve.py, функция extract_table_info() (строки 77–106).

Documented artifact:
Sbox_table[x]  ==  AES_SBox(x ^ key_in) ^ key_out

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `pokoy/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/pokoy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
