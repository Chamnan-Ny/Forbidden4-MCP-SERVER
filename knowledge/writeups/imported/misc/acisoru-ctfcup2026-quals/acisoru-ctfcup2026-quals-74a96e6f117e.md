# MeowSim: Schrodinger Edition | mobile

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8D2F210A4A0BEB3`
> Repository: acisoru/ctfcup2026-quals
> Original path: mobile/schrodinger-cat/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/mobile/schrodinger-cat/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Наш лабораторный кот слишком долго сидел в коробке и теперь отказывается быть обычным питомцем. Позаботься о нем, не ломай симулятор напрямую и найди состояние, в котором коробка помнит больше, чем должна.

## Concept

Наш лабораторный кот слишком долго сидел в коробке и теперь отказывается быть обычным питомцем. Позаботься о нем, не ломай симулятор напрямую и найди состояние, в котором коробка помнит больше, чем должна.

## Objective

Reproduce the documented solution for MeowSim: Schrodinger Edition | mobile and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Идея
- Решение

## Phases

### analysis: Идея

В лаборатории домашних квантовых систем появился экспериментальный симулятор кота-тамагочи. Кота нужно кормить, гладить, лечить, укладывать спать и иногда проверять, что происходит внутри его коробки. Проблема в том, что кот оказался слишком квантовым. Пока коробка закрыта, приложение не может окончательно решить, жив кот или мертв. Одни части симулятора уверены, что кот жив. Другие помнят совсем другой исход. А наблюдатель, как обычно, все портит. Цель участника - добиться состояния, в котором

**Expected:** кот жив
кот мертв
кот в суперпозиции
наблюдатель еще ничего не видел

### analysis: Решение

Участник должен найти экспортируемый компонент восстановления эксперимента: Компонент принимает snapshot состояния и seal. Seal считается от snapshot и observer token: <REDACTED_SECRET> snapshot: Seal для текущего токена: Команда: После этого нужно открыть приложение и нажать Открыть коробку.

```bash
adb shell 'am start -n ru.ctf.meowsim/.lab.RestoreExperimentActivity --es mode restore --es snapshot "catAlive=true;catDead=true;superposition=true;observed=false;restoreObserverState=true;stability=92" --es seal cbafafe48081ed02fa43695a42718b7ebe718a950949eebbf06cb2c38e98909e'
```

**Expected:** ru.ctf.meowsim/.lab.RestoreExperimentActivity
...
sha256(snapshot + "|" + observerToken + "|restore-v1")
...
catAlive=true;catDead=true;superposition=true;observed=false;restoreObserverState=true;stability=92
...
cbafafe48081ed02fa43695a42718b7ebe718a950949eebbf06cb2c38e98909e

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `mobile/schrodinger-cat/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/mobile/schrodinger-cat/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
