# Решение задачи Clicker Task

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C2B61B38B27B2168`
> Repository: acisoru/NSK-CTF-2026
> Original path: web/clicker_task/solve/solve.md
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/web/clicker_task/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

Уровень: Medium Категория: web Уязвимости: Path Traversal / LFI, утечка конфигурации, анализ логов Вектор атаки: Поиск скрытых ручек → Получение LogID405 → Анализ чата разработчиков → Чтение monitoring.env через traversal → Вход в Grafana → Поиск флага по LogID405

## Concept

Уровень: Medium Категория: web Уязвимости: Path Traversal / LFI, утечка конфигурации, анализ логов Вектор атаки: Поиск скрытых ручек → Получение LogID405 → Анализ чата разработчиков → Чтение monitoring.env через traversal → Вход в Grafana → Поиск флага по LogID405

## Objective

Reproduce the documented solution for Решение задачи Clicker Task and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Этап 1: Поиск скрытых ручек
- Этап 2: Получение полезного идентификатора
- Этап 3: Анализ чата разработчиков
- Этап 4: Эксплуатация Path Traversal

## Tools

file

## Phases

### analysis: Этап 1: Поиск скрытых ручек

На главной странице доступен обычный кликер, который выглядит как сервис-пустышка. При фаззинге или переборе путей можно найти две важные ручки:

**Expected:** /flag
/chat

### analysis: Этап 2: Получение полезного идентификатора

Переходим на страницу: В ответе сервис возвращает ошибку: Из этого становится понятно, что настоящий флаг напрямую не выдаётся, а искать его нужно по идентификатору LogID405.

**Expected:** /flag
...
{ERROR, Couldn't get the flag <REDACTED_FLAG>

### analysis: Этап 3: Анализ чата разработчиков

Переходим в чат разработчиков: История сообщений сильно зашумлена, поэтому нужные подсказки приходится искать вручную по странице. Среди сообщений можно найти несколько полезных намёков: используется Grafana viewer-креды вынесены в monitoring.env путь внутри контейнера приложения: /app/config/monitoring.env временный обработчик файлов работает через /chat/file?name= настоящие полезные LogID приходят из ошибок /flag

**Expected:** /chat

### analysis: Этап 4: Эксплуатация Path Traversal

Обработчик файлов в чате уязвим к path traversal, поэтому можно выйти из директории attachments и прочитать конфиг: В ответе получаем учётные данные Grafana:

**Expected:** /chat/file?name=../../config/monitoring.env
...
GRAFANA_VIEWER_USER=ops_viewer
GRAFANA_VIEWER_PASSWORD=clk_logs_are_not_for_users

### analysis: Этап 5: Вход в Grafana

Открываем Grafana на стандартном порту: Авторизуемся под пользователем: После входа открываем дашборд: Игроку доступна только панель логов clicker_task_web logs, поэтому дальнейший поиск выполняется именно там.

**Expected:** http://:3000
...
ops_viewer / clk_logs_are_not_for_users
...
clicker

### analysis: Этап 6: Поиск флага в логах

В дашборде используем фильтрацию по идентификатору: В логах находится запись вида: Из этой строки и извлекается настоящий флаг.

**Expected:** LogID405
...
FLAG_LOOKUP_FAILED id=LogID405 ... flag=<REDACTED_FLAG>

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `web/clicker_task/solve/solve.md`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/web/clicker_task/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
