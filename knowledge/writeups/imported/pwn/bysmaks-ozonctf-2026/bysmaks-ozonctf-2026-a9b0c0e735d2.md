# Решение

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD35C21F24B1FC8E`
> Repository: bysmaks/OzonCTF-2026
> Original path: pwn/one_extra_banana/solve/README.md
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/pwn/one_extra_banana/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

В язык встроена уязвимая функция oneExtraBanana которая буквально позволяет записать один лишний элемент в массив языка:

## Concept

В язык встроена уязвимая функция oneExtraBanana которая буквально позволяет записать один лишний элемент в массив языка:

## Objective

Reproduce the documented solution for Решение and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Уязвимость
- xpl01t

## Tools

pwntools

## Phases

### analysis: Уязвимость

В язык встроена уязвимая функция oneExtraBanana которая буквально позволяет записать один лишний элемент в массив языка:

Documented artifact:
banana array = [1, 2, 3]
  oneExtraBanana(array, 0xb1b4b0b4) // Запись происходит на место 4го элемента, которого в массиве нет (off-by-one)

### analysis: xpl01t

См xpl01t.bbn. Запустить эксплойт на развернутом инстансе можно так:

```bash
./runner.py   ./xpl01t.bbn
```

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `pwn/one_extra_banana/solve/README.md`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/pwn/one_extra_banana/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
