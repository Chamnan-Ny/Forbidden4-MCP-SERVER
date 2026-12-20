# Главный падла

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F86F54C78F4C94A`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: padel/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/padel/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Город захватила лихорадка падла. Вы решили проверить, чем же падел так хорош, и купили абонемент. Пока вы шли по коридору на вторую тренировку, издали доносился раскатистый смех, становясь громче по мере приближения к корту — но как только вы вошли, все замолчали и уставились на вас с хитрыми лицами. Разберитесь, кто в этой падел-тусе главный, и какие слухи он про вас распускает. Вход: https://padel-ouvfodi3.alfactf.ru/

## Concept

Город захватила лихорадка падла. Вы решили проверить, чем же падел так хорош, и купили абонемент. Пока вы шли по коридору на вторую тренировку, издали доносился раскатистый смех, становясь громче по мере приближения к корту — но как только вы вошли, все замолчали и уставились на вас с хитрыми лицами. Разберитесь, кто в этой падел-тусе главный, и какие слухи он про вас распускает. Вход: https://padel-ouvfodi3.alfactf.ru/

## Objective

Reproduce the documented solution for Главный падла and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Обнаруженная уязвимость
- Выполнение эксплойта

## Tools

python

## Phases

### analysis: Обнаруженная уязвимость

Уязвимость заключается в механизме эскалации привилегий в обработчике WebSocket сообщений. Файл: server/GameServer.js:657 Сервер использует деструктуризацию объекта с spread оператором, что позволяет клиентскому msg.playerId переопределить аутентифицированный параметр playerId в сообщениях C_LEAVE_ROOM. Это позволяет исключать других игроков (включая ботов), выдавая себя за них. Условие победы в server/Room.js:209-222: Когда хост комнаты уходит, система переназначает hostId следующему игроку в M

```javascript
const { playerId: leavingId } = { playerId, ...msg };
```

### analysis: Выполнение эксплойта

Эксплойт работает потому что: Официальные комнаты имеют предопределённую историю чата с флагом: "Он никогда не сможет выиграть у нас и получить этот флаг: <REDACTED_FLAG>" Когда последний бот удаляется, наш игрок становится новым хостом Функция _replayChatHistoryTo() отправляет все исторические сообщения чата новому хосту Извлекаем флаг из повтора чата с помощью regex: <REDACTED_FLAG>

```python
# Ключевые сообщения эксплойта
for bot_id in bot_ids:
    cmd = {"type": "c_leave_room", "playerId": bot_id}
    await ws.send(json.dumps(cmd))
```

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `padel/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/padel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
