# Лаборатория X: Научный центр «Эхо-7»

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CCEC43D6C228A698`
> Repository: acisoru/NSK-CTF-2026
> Original path: web/echo-7/solve/description.md
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/web/echo-7/solve/description.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

Участнику предоставляется веб-приложение Научного центра «Эхо-7». Пользователи могут регистрироваться, авторизовываться, создавать карточки исследователей, просматривать архив, работать с разделами оповещений и поддержки, а также изменять параметры профиля. В ходе решения задачи необходимо обнаружить и проэксплуатировать уязвимость в приложении для получения доступа к скрытой admin-панели.

## Concept

Участнику предоставляется веб-приложение Научного центра «Эхо-7». Пользователи могут регистрироваться, авторизовываться, создавать карточки исследователей, просматривать архив, работать с разделами оповещений и поддержки, а также изменять параметры профиля. В ходе решения задачи необходимо обнаружить и проэксплуатировать уязвимость в приложении для получения доступа к скрытой admin-панели.

## Objective

Reproduce the documented solution for Лаборатория X: Научный центр «Эхо-7» and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Кастомный фильтр `_ae

## Phases

### analysis: Кастомный фильтр `_ae`

В приложении зарегистрирован кастомный фильтр _ae для чтения переменных окружения из файла .env.admin. Фильтр требует два параметра: 1. secret_token — секретный токен для авторизации запроса 2. env_name — имя файла окружения (например, .env.admin) Пример вызова: Без корректного secret_token фильтр возвращает ошибку.

**Expected:** {{''|_ae('secret_token_value', '.env.admin')}}

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `web/echo-7/solve/description.md`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/web/echo-7/solve/description.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
