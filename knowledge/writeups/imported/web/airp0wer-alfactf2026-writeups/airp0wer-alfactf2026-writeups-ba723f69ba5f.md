# Плюсвайбер

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E63AA3338EF0B16`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: plusviber/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/plusviber/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** Unknown
**Difficulty:** 

## Description

Ваш шустрый, но не самый одаренный коллега устал от всех замедлений вокруг и за ночь навайбкодил новый мессенджер — Плюсвайбер. А чтобы не повторить судьбу телеграма, коллега на всякий случай заранее замедлил свой сервис, для всех пользователей. Вы попросили его ускорить хотя бы ваш профиль, на что он предложил сделать это самостоятельно, а заодно и проверить его приложение на безопасность. Как регулировать степень замедления, создатель мессенджера записал у себя в заметках. plusviber-gt72ov9c.alfactf.ru/ Вход: https://plusviber-gt72ov9c.alfactf.ru/

## Concept

Ваш шустрый, но не самый одаренный коллега устал от всех замедлений вокруг и за ночь навайбкодил новый мессенджер — Плюсвайбер. А чтобы не повторить судьбу телеграма, коллега на всякий случай заранее замедлил свой сервис, для всех пользователей. Вы попросили его ускорить хотя бы ваш профиль, на что он предложил сделать это самостоятельно, а заодно и проверить его приложение на безопасность. Как регулировать степень замедления, создатель мессенджера записал у себя в заметках. plusviber-gt72ov9c.alfactf.ru/ Вход: https://plusviber-gt72ov9c.alfactf.ru/

## Objective

Reproduce the documented solution for Плюсвайбер and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Регистрация
- 2. Утечка UUID через subscribe + subscriptions
- 3. IDOR — читаем заметки администратора
- 3. IDOR — читаем заметки администратора (command 2)

## Phases

### analysis: 1. Регистрация

JWT содержит sub=username, выдаётся на год. Используется как Bearer-токен.

**Expected:** POST /api/register
{"username":"","password":""}
→ {"token":""}

### analysis: 2. Утечка UUID через subscribe + subscriptions

POST /api/subscribe {"user_id": N} срабатывает на любом числовом N. Перебираем user_id=1..250, добавляя всех в список подписок. Находим запись с username="admin" (id=21 в нашем запуске) и извлекаем его uuid.

Documented artifact:
GET /api/subscriptions
→ [{user: {id, uuid, username, ...}}, ...]

### analysis: 3. IDOR — читаем заметки администратора

Сервер не сверяет current_user.uuid с UUID в пути. Получаем список заметок администратора. В заметке «Настройки замедления» находим:

Documented artifact:
GET /api/users//notes
Authorization: Bearer

### analysis: 3. IDOR — читаем заметки администратора (command 2)

Сервер не сверяет current_user.uuid с UUID в пути. Получаем список заметок администратора. В заметке «Настройки замедления» находим:

Documented artifact:
POST /api/admin/settings/account-slowdown?secret=<REDACTED_SECRET>
body: {"user_id":,"is_slowed":false}

### analysis: 4. Снятие замедления → флаг

Сервер снимает ограничение и в JSON-ответе возвращает флаг.

**Expected:** POST /api/admin/settings/account-slowdown?secret=<REDACTED_SECRET>
Authorization: Bearer 
{"user_id":,"is_slowed":false}

### exploitation: Exploit

Рабочий эксплойт: solve/exploit.sh Скрипт автоматически: регистрируется → перебирает user_id 1..250 → находит uuid админа → читает его заметки через IDOR → извлекает секрет → снимает замедление → печатает флаг.

```bash
# Запуск
bash tasks-2026/plusviber/solve/exploit.sh
```

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `plusviber/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/plusviber/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
