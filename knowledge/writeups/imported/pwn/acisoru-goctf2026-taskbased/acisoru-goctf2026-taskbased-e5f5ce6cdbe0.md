# elbabuinus | Medium | PWN

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-128010D6A6603050`
> Repository: acisoru/GoCTF2026-TaskBased
> Original path: pwn/elbabuinus/README.md
> Source: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/pwn/elbabuinus/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** GoCTF 2026 TaskBased
**Difficulty:** 

## Description

Судя по коду это самый обычный PWN форматной строки. Погодите... А кто такой MCST Elbrus? nc IP PORT

## Concept

Судя по коду это самый обычный PWN форматной строки. Погодите... А кто такой MCST Elbrus? nc IP PORT

## Objective

Reproduce the documented solution for elbabuinus | Medium | PWN and recover the flag.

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
./solve/xpl01t.py
```

## Source

- Repository: `acisoru/GoCTF2026-TaskBased`
- Path: `pwn/elbabuinus/README.md`
- Commit: `c9086f7e926761c9576436b6ec667acb38d60515`
- URL: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/pwn/elbabuinus/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
