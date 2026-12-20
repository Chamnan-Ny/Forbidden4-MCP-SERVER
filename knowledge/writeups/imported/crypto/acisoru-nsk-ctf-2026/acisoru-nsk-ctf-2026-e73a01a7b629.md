# ALICE :: Codifferent Memory solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46CE23E82F000C41`
> Repository: acisoru/NSK-CTF-2026
> Original path: crypto/Codifferent_Memory/solve/solution.md
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/crypto/Codifferent_Memory/solve/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

В архиве лежат три ключевых артефакта: telemetry.os TraceDual.lean cipher.bin Главный математический объект — максимальное вещественное подполе циклотомического поля Q(ζ_13)^+, то есть поле степени 6.

## Concept

В архиве лежат три ключевых артефакта: telemetry.os TraceDual.lean cipher.bin Главный математический объект — максимальное вещественное подполе циклотомического поля Q(ζ_13)^+, то есть поле степени 6.

## Objective

Reproduce the documented solution for ALICE :: Codifferent Memory solve and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Intended path

## Tools

sage

## Phases

### analysis: Intended path

1. Восстановить поле K = Q(ζ_13)^+. 2. Собрать степенной базис 1, z, z^2, ..., z^5. 3. Распарсить telemetry.os, применив указанную permutation к коэффициентам. 4. Для каждого β_i вычислить строку матрицы: 5. Решить линейную систему T * x = traces (mod q) и получить masked_secret. 6. Разделить его на mask в поле. 7. Получить коэффициенты секрета в степенном базисе. 8. Из коэффициентов вывести ключ: 9. Повторяющимся XOR-ом расшифровать cipher.bin.

**Expected:** T_i = [Tr(β_i * 1), Tr(β_i * z), ..., Tr(β_i * z^5)]
...
SHA256(json(coeffs))

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `crypto/Codifferent_Memory/solve/solution.md`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/crypto/Codifferent_Memory/solve/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
