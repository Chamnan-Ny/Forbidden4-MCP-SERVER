# trivial | easy | reverse

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1C2781957BAF2E7`
> Repository: bysmaks/OzonCTF-2026
> Original path: reverse/trivial/README.md
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/trivial/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

Гоше попалась компьютерная программа на великом и могучем русском языке. И это даже не 1С. Как такое возможно? Давайте разбираться За основу кастомного компилятора для этой таинственной программы инопланетные разработчики брали оригинальный компилятор языка с коммита 51b8400823f63b3babbba4f52315cc78e0f10824

## Concept

Гоше попалась компьютерная программа на великом и могучем русском языке. И это даже не 1С. Как такое возможно? Давайте разбираться За основу кастомного компилятора для этой таинственной программы инопланетные разработчики брали оригинальный компилятор языка с коммита 51b8400823f63b3babbba4f52315cc78e0f10824

## Objective

Reproduce the documented solution for trivial | easy | reverse and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Решение
- Решение (command 2)
- Решение (command 3)

## Tools

python, git

## Phases

### analysis: Решение

1. Сначала смотрим на выданные файлы. Расширение .tri, русские ключевые слова модуль, импорт, пусть, вход и имя компилятора трик.exe указывают на язык Тривиль 2. Собираем чистый компилятор из исходников Тривиля на том же коммите. Достаточно получить рабочий чистый трик.exe; его хеш может отличаться из-за путей, timestamp/PDB и версии утилит Примерный порядок: 3. Собираем выданный исходник чистым компилятором и сравниваем получившийся проверка.exe с выданным проверка.exe или оригинальный _си/prov

```bash
git clone https://gitflic.ru/project/alekseinedoria/trivil-0.git
cd trivil-0
cd src
go build trivil.go
cd ..
move .\src\trivil.exe .\tric.exe
.\tric.exe трик
```

**Expected:** генерация:вход:профиль
...
профиль-сборки:209,167,153,59,65,143,169,107,33,23,...
...
190 ^ 209 = 111 = 'o'
221 ^ 167 = 122 = 'z'
246 ^ 153 = 111 = 'o'
85  ^ 59  = 110 = 'n'
...
<REDACTED_FLAG>

### analysis: Решение (command 2)

1. Сначала смотрим на выданные файлы. Расширение .tri, русские ключевые слова модуль, импорт, пусть, вход и имя компилятора трик.exe указывают на язык Тривиль 2. Собираем чистый компилятор из исходников Тривиля на том же коммите. Достаточно получить рабочий чистый трик.exe; его хеш может отличаться из-за путей, timestamp/PDB и версии утилит Примерный порядок: 3. Собираем выданный исходник чистым компилятором и сравниваем получившийся проверка.exe с выданным проверка.exe или оригинальный _си/prov

```python
profile = [
    209, 167, 153, 59, 65, 143, 169, 107, 33, 23,
    185, 219, 113, 47, 233, 171, 145, 7, 89, 251,
    161, 111, 201, 11, 129, 215, 121, 27, 241, 79,
    137, 11, 81, 231, 153, 123, 193, 15, 105, 171,
    97, 23, 249, 91, 177, 239, 41, 235, 145, 135,
]
```

**Expected:** генерация:вход:профиль
...
профиль-сборки:209,167,153,59,65,143,169,107,33,23,...
...
190 ^ 209 = 111 = 'o'
221 ^ 167 = 122 = 'z'
246 ^ 153 = 111 = 'o'
85  ^ 59  = 110 = 'n'
...
<REDACTED_FLAG>

### analysis: Решение (command 3)

1. Сначала смотрим на выданные файлы. Расширение .tri, русские ключевые слова модуль, импорт, пусть, вход и имя компилятора трик.exe указывают на язык Тривиль 2. Собираем чистый компилятор из исходников Тривиля на том же коммите. Достаточно получить рабочий чистый трик.exe; его хеш может отличаться из-за путей, timestamp/PDB и версии утилит Примерный порядок: 3. Собираем выданный исходник чистым компилятором и сравниваем получившийся проверка.exe с выданным проверка.exe или оригинальный _си/prov

Documented artifact:
пусть основа = Байты[
    190, 221, 246, 85, 34, 251, 207, 16, 21, 72,
    215, 232, 6, 112, 133, 159, 255, 96, 44, 207,
    198, 92, 150, 98, 242, 136, 77, 68, 159, 124,
    254, 84, 61, 142, 255, 72, 158, 55, 93, 205,
    5, 118, 202, 99, 134, 218, 29, 136, 167, 250,
]

**Expected:** генерация:вход:профиль
...
профиль-сборки:209,167,153,59,65,143,169,107,33,23,...
...
190 ^ 209 = 111 = 'o'
221 ^ 167 = 122 = 'z'
246 ^ 153 = 111 = 'o'
85  ^ 59  = 110 = 'n'
...
<REDACTED_FLAG>

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `reverse/trivial/README.md`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/trivial/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
