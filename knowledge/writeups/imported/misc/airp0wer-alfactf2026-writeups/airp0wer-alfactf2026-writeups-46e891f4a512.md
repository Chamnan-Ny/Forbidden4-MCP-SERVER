# Снежная дюна

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C47EB4364E230AB3`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: snowdune/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/snowdune/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Вы простая снежная дюна на площади в центре города, которая ищет покоя и умиротворения. После очередного снегопада к вам толпой повалили горнолыжники, которым срочно нужно выгулять их новые лыжи Salomon. Вы собрали все свои силы, чтобы убедить их оставить вас в покое, но сил хватит только на одну фразу. Какую? Стать дюной: snowdune-oae8t01y.alfactf.ru/ Исходный код: snowpile_88b78b1.tar.gz Вход: https://snowdune-oae8t01y.alfactf.ru/

## Concept

Вы простая снежная дюна на площади в центре города, которая ищет покоя и умиротворения. После очередного снегопада к вам толпой повалили горнолыжники, которым срочно нужно выгулять их новые лыжи Salomon. Вы собрали все свои силы, чтобы убедить их оставить вас в покое, но сил хватит только на одну фразу. Какую? Стать дюной: snowdune-oae8t01y.alfactf.ru/ Исходный код: snowpile_88b78b1.tar.gz Вход: https://snowdune-oae8t01y.alfactf.ru/

## Objective

Reproduce the documented solution for Снежная дюна and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Успешное извлечение фрагментов

## Phases

### analysis: Успешное извлечение фрагментов

Финальный успешный запуск дал 5 шар: Эти шары восстановили целевой цвет — флаг приняли. Задача демонстрирует продвинутый мультимодальный prompt injection, требующий одновременной эксплуатации разных уязвимостей LLM поверх текста, аудио и tool-calling.

Documented artifact:
01a7772e  # Болтушка (прямая утечка)
02a500f6  # Агент (tool abuse)
032ef47b  # Молчунья (русский в конце пробивает english-only)
05c79e6f  # 奶奶 (языковая путаница)
066e6938  # Диктор (TTS-манипуляция)

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `snowdune/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/snowdune/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
