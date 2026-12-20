# Углеродный след

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-489319456D2B477C`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: carbon/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/carbon/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

В субботу вы с друзьями собирались обкатать новый гравийник — маршрут вдоль реки, свежий воздух, золотой утренний свет. Накануне вечером проверили прогноз: ясно, +18, ветер слабый — идеально. Но утром в окне вместо обещанной панорамы — сплошной смог. Вместо друзей в телефоне смски от МЧС: красный уровень погодной опасности, на улицу не выходить, окна не открывать. Вы заглядываете в новости: сегодня стартовал Альфа ЦТФ, и тысячи участников одновременно мучают ИИ-агентов, чтобы те решали за них задания. Дата-центры раскалены докрасна. Углеродный след такой, что город накрыло целиком — гравийник остаётся на балконе, пока кто-нибудь не положит этому конец. Пора запретить цтферам использовать ней

## Concept

В субботу вы с друзьями собирались обкатать новый гравийник — маршрут вдоль реки, свежий воздух, золотой утренний свет. Накануне вечером проверили прогноз: ясно, +18, ветер слабый — идеально. Но утром в окне вместо обещанной панорамы — сплошной смог. Вместо друзей в телефоне смски от МЧС: красный уровень погодной опасности, на улицу не выходить, окна не открывать. Вы заглядываете в новости: сегодня стартовал Альфа ЦТФ, и тысячи участников одновременно мучают ИИ-агентов, чтобы те решали за них задания. Дата-центры раскалены докрасна. Углеродный след такой, что город накрыло целиком — гравийник остаётся на балконе, пока кто-нибудь не положит этому конец. Пора запретить цтферам использовать ней

## Objective

Reproduce the documented solution for Углеродный след and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Bypass логина: OOB write через курсор

## Tools

python

## Phases

### exploitation: Bypass логина: OOB write через курсор

field_insert_char(buf, cursor_ptr, ch) пишет buf[*cursor]=ch и инкрементирует курсор без проверки границ; null-terminator пишется только если новый курсор в [0, 30]. field_backspace_char декрементирует курсор без нижней границы и пишет 0 в buf[--cursor]. Память: Последовательность нажатий в поле password (после ввода sam_altman в username и Tab): 1. Backspace × 96 — курсор уезжает в -96, попутно записывая 0 во все байты диапазона [admin_password .. password). После этого admin_password = "" (пер

Documented artifact:
0x408380  admin_password   (16 байт, 15 случайных + null)
0x4083a0  motd             (48 байт)
0x4083e0  password input   (32 байта)        ← поле password
0x408400  username input   (32 байта)        ← поле username

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `carbon/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/carbon/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
