# Никто, конечно, не чиллил

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-046C5893DE62DB54`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: noonechilled/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/noonechilled/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Известный ведущий ведёт прямой репортаж откуда-то с вершины: «Это произошло среди дня. Холодный воздух бодрил, ветер трепал стропы палаток, внизу тянулись хвойные склоны. Казалось бы — идеальный момент, чтобы убрать телефон подальше и просто посмотреть вокруг. Но нет. Никто, конечно, не отдыхал. Все как один продолжали смотреть в экраны ноутбуков…» Среди спальников, карабинов, термосов и рюкзаков люди открыли рабочие порталы и будто забыли, зачем вообще сюда выбрались. Помогите им хотя бы ненадолго выйти из режима вечного онлайна! Исходники: noonechilled_8fefca9.tar.gz.

## Concept

Известный ведущий ведёт прямой репортаж откуда-то с вершины: «Это произошло среди дня. Холодный воздух бодрил, ветер трепал стропы палаток, внизу тянулись хвойные склоны. Казалось бы — идеальный момент, чтобы убрать телефон подальше и просто посмотреть вокруг. Но нет. Никто, конечно, не отдыхал. Все как один продолжали смотреть в экраны ноутбуков…» Среди спальников, карабинов, термосов и рюкзаков люди открыли рабочие порталы и будто забыли, зачем вообще сюда выбрались. Помогите им хотя бы ненадолго выйти из режима вечного онлайна! Исходники: noonechilled_8fefca9.tar.gz.

## Objective

Reproduce the documented solution for Никто, конечно, не чиллил and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Уязвимость 1 — небрежный диспетчер в `api/http_dispatch.py:73-84
- Уязвимость 3 — nginx кэширует ответы по расширению, без auth-проверки
- Эксплуатация
- Шаги пошагово

## Tools

python, docker

## Phases

### analysis: Уязвимость 1 — небрежный диспетчер в `api/http_dispatch.py:73-84`

Проверка len(segments) >= len(pattern) плюс zip() — это префиксное совпадение: лишние сегменты в конце пути молча отбрасываются. То есть GET /xhr/api/auth/vacation-approval/.png диспатчится в тот же handle_auth_vacation_approval, что и /xhr/api/auth/vacation-approval. Хендлер всё равно требует get_current_boss, поэтому без авторизации просто 401 — но формально путь стал «выглядеть как картинка».

```python
# (псевдокод сути)
segments = path.strip("/").split("/")
for pattern, handler in routes:
    if len(segments) >= len(pattern):
        if all(p == s or p.startswith(":") for p, s in zip(pattern, segments)):
            return handler(...)
```

### analysis: Уязвимость 3 — nginx кэширует ответы по расширению, без auth-проверки

deploy/nginx.conf:55-57, 92-102: Регексп проверяет только расширение в пути — не Content-Type ответа, не наличие Authorization. Значит, если backend по какой-то причине отдал 200 на путь, заканчивающийся на .png, nginx сохранит тело как есть на 10 минут под ключом $scheme$request_uri (host-independent — важно дальше).

Documented artifact:
location ~* \.(css|js|png|jpg|jpeg|gif|svg|ico|webp|woff2?)$ {
    proxy_cache static_cache;
    proxy_cache_key $scheme$request_uri;
    proxy_cache_valid 200 10m;
    proxy_pass http://backend;
}

### analysis: Эксплуатация

Цепочка собирается так:

**Expected:** [1] Регистрируем employee
[2] Открываем DM с боссом (ensure-boss-dm)
[3] Шлём в DM сообщение с URL /xhr/api/auth/vacation-approval/.png
[4] Бот фетчит этот URL аутентифицированно → backend отдаёт {"code","boss_name"} 200
[5] nginx видит ".png" в пути → кэширует ответ под request_uri
[6] Мы (без auth) GET'им тот же путь → cache HIT → читаем code
[7] POST /xhr/api/users/me/vacation с этим code → флаг

### analysis: Шаги пошагово

1. Регистрация. POST /xhr/api/auth/register с role: "employee" (другие роли отвергаются 400-кой). 2. Открыть DM с боссом. POST /xhr/api/chat/rooms/ensure-boss-dm — возвращает room_id, который мониторит boss-bot. 3. Сообщение-приманка. В тексте сообщения добавляем русские ключевые слова («привет», «отпуск», «мем»), чтобы триггернуть _should_respond гарантированно — иначе только 30%-й шанс. 4. Bot processing. Регекс https?://[^\s]+ ловит URL → _process_static_urls видит .png → browser_emulator.GET

Documented artifact:
http://nginx/xhr/api/auth/vacation-approval/.png

**Expected:** POST /xhr/api/users/me/vacation
Content-Type: application/json
{"code": "LKOY4UPZETJXR3QXNMDN"}

→ {
  "message": "Аккаунт деактивирован. Приятного отпуска!",
  "data": {"flag": "<REDACTED_FLAG>"}
}

### analysis: Шаги пошагово (command 2)

1. Регистрация. POST /xhr/api/auth/register с role: "employee" (другие роли отвергаются 400-кой). 2. Открыть DM с боссом. POST /xhr/api/chat/rooms/ensure-boss-dm — возвращает room_id, который мониторит boss-bot. 3. Сообщение-приманка. В тексте сообщения добавляем русские ключевые слова («привет», «отпуск», «мем»), чтобы триггернуть _should_respond гарантированно — иначе только 30%-й шанс. 4. Bot processing. Регекс https?://[^\s]+ ловит URL → _process_static_urls видит .png → browser_emulator.GET

Documented artifact:
GET https://noonechilled-3wbd3hhx.alfactf.ru/xhr/api/auth/vacation-approval/.png

**Expected:** POST /xhr/api/users/me/vacation
Content-Type: application/json
{"code": "LKOY4UPZETJXR3QXNMDN"}

→ {
  "message": "Аккаунт деактивирован. Приятного отпуска!",
  "data": {"flag": "<REDACTED_FLAG>"}
}

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `noonechilled/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/noonechilled/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
