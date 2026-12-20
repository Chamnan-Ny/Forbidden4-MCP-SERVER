# PokéBox — разбор

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B9F9FFA02E733EE5`
> Repository: acisoru/ctfcup2026-quals
> Original path: web/pokebox/solve/WRITEUP.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/web/pokebox/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

PokéBox — платформа для шеринга сейвов: загружаешь сейв Pokémon третьего поколения (.sav), сервер парсит имя тренера и партию и рендерит «карточку тренера», которую можно расшарить в общий фид. На карточке есть *team chant* — никнеймы покемонов из партии, склеенные в одну строку. Эта строка подставляется в ERB-шаблон и рендерится на сервере: chant контролируется атакующим (это никнеймы из загруженного сейва), так что это server-side template injection в Ruby ERB. Код исполняется от пользователя app, который может прочитать /flag.txt.

## Concept

PokéBox — платформа для шеринга сейвов: загружаешь сейв Pokémon третьего поколения (.sav), сервер парсит имя тренера и партию и рендерит «карточку тренера», которую можно расшарить в общий фид. На карточке есть *team chant* — никнеймы покемонов из партии, склеенные в одну строку. Эта строка подставляется в ERB-шаблон и рендерится на сервере: chant контролируется атакующим (это никнеймы из загруженного сейва), так что это server-side template injection в Ruby ERB. Код исполняется от пользователя app, который может прочитать /flag.txt.

## Objective

Reproduce the documented solution for PokéBox — разбор and recover the flag.

## Prerequisites

- Install: pip install requests

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Кратко
- Решение

## Tools

python

## Phases

### analysis: Кратко

PokéBox — платформа для шеринга сейвов: загружаешь сейв Pokémon третьего поколения (.sav), сервер парсит имя тренера и партию и рендерит «карточку тренера», которую можно расшарить в общий фид. На карточке есть *team chant* — никнеймы покемонов из партии, склеенные в одну строку. Эта строка подставляется в ERB-шаблон и рендерится на сервере: chant контролируется атакующим (это никнеймы из загруженного сейва), так что это server-side template injection в Ruby ERB. Код исполняется от пользователя

```ruby
@card = ERB.new("A wild cheer erupts: #{box['chant']}!").result(binding)
```

### analysis: Решение

solve.py: 1. регистрирует тренера, 2. собирает сейв, три никнейма партии которого складываются в ERB-пейлоад (gen3save.py кодирует символы в нужную таблицу и чинит контрольные суммы секций), 3. загружает его и шарит бокс, 4. запрашивает страницу бокса — в отрендеренной карточке тренера лежит флаг.

```bash
cd solve
pip install requests
python3 solve.py http://
```

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `web/pokebox/solve/WRITEUP.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/web/pokebox/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
