# One Extra Banana | Hard | PWN

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA885704B5536AA0`
> Repository: bysmaks/OzonCTF-2026
> Original path: pwn/one_extra_banana/README.md
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/pwn/one_extra_banana/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

Одного лишнего банана достаточно, чтобы бабуин начал вытворять странные вещи. nc IP PORT

## Concept

Одного лишнего банана достаточно, чтобы бабуин начал вытворять странные вещи. nc IP PORT

## Objective

Reproduce the documented solution for One Extra Banana | Hard | PWN and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Деплой
- Деплой (command 2)

## Tools

netcat, docker

## Phases

### analysis: Деплой

Проверить, что инстанс жив, можно так:

```bash
cd deploy
docker-compose up --build -d
```

### analysis: Деплой (command 2)

Проверить, что инстанс жив, можно так:

```bash
./solve/runner.py   ./solve/hello.bbn
```

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `pwn/one_extra_banana/README.md`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/pwn/one_extra_banana/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
