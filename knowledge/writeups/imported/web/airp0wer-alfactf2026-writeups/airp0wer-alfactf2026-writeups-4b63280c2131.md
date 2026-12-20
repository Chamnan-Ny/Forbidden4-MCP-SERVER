# Шоколадный дроп

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FA3B1E11EB1F676B`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: chococore/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/chococore/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

В старом порту открыли первый ChocoCore — бутик премиального функционального шоколада для активной жизни. Адаптогены, суперфуды, грибные экстракты, raw-какао, начинки, от которых сносит крышу — всё для тех, кто следит за здоровьем и устал жевать один протеин. Многие уже заценили серийные плитки, и в чатах теперь обсуждают лимитированный дроп. Сегодня стартовали продажи. Станьте первым, кто его попробует: chococore-h7arfq5w.alfactf.ru/ Исходный код: chococore_b3347ee.tar.gz Вход: https://chococore-h7arfq5w.alfactf.ru/

## Concept

В старом порту открыли первый ChocoCore — бутик премиального функционального шоколада для активной жизни. Адаптогены, суперфуды, грибные экстракты, raw-какао, начинки, от которых сносит крышу — всё для тех, кто следит за здоровьем и устал жевать один протеин. Многие уже заценили серийные плитки, и в чатах теперь обсуждают лимитированный дроп. Сегодня стартовали продажи. Станьте первым, кто его попробует: chococore-h7arfq5w.alfactf.ru/ Исходный код: chococore_b3347ee.tar.gz Вход: https://chococore-h7arfq5w.alfactf.ru/

## Objective

Reproduce the documented solution for Шоколадный дроп and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Hypothesis
- Flag Extraction
- Flag Extraction (command 2)
- Flag Extraction (command 3)

## Tools

python

## Phases

### analysis: Hypothesis

Изучение /api/promocode/route.ts выявил критическую уязвимость в строках 31-49: Type Confusion Bug: Когда promo.amount является строкой, а session.balance - числом: Строка 31: += выполняет строковую конкатенацию Строка 46: -= выполняет численное вычитание Строка 49: finally блок всегда сохраняет итоговый баланс

Documented artifact:
session.balance += promo.amount;  // LINE 31

try {
  if (typeof promo.amount !== 'number' || typeof promo.coupon !== 'string') {
    throw new Error('Invalid promocode');
  }
  // ... validation logic
} catch (error) {
  session.balance -= promo.amount;  // LINE 46 - rollback
  return NextResponse.json({ error: (error as Error).message }, { status: 400 });
} finally {
  updateSessionBalance(sessionId, session.balance);  // LINE 49 - persist
}

### flag_recovery: Flag Extraction

Выполнение эксплойта: Или через Python: Флаг извлекается из ответа /api/completed:

```bash
chmod +x solve/solve.sh && ./solve/solve.sh
```

### flag_recovery: Flag Extraction (command 2)

Выполнение эксплойта: Или через Python: Флаг извлекается из ответа /api/completed:

```bash
python3 solve/exploit.py
```

### flag_recovery: Flag Extraction (command 3)

Выполнение эксплойта: Или через Python: Флаг извлекается из ответа /api/completed:

Documented artifact:
{
  "success": true,
  "message": "Спасибо за покупку! Ваш заказ #364 на 31337 ₽ оформлен. [...] специальным секретным купоном на нашу эксклюзивную дегустацию: <REDACTED_FLAG>",
  "orderId": 364,
  "total": 31337
}

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `chococore/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/chococore/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
