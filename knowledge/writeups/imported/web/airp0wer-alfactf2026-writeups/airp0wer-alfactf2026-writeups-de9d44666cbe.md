# cat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A32295064D0C9871`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: cat/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/cat/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Сегодня в автобусе, пока ехал на трейл, я встретил кота! Представляешь, сидит один у окошка в наушниках и ритмично качает мордочкой. Не знаю, что он слушает, но я решил его взять с собой на трейл — а потом отнести в рюкзаке обратно в город.

## Concept

Сегодня в автобусе, пока ехал на трейл, я встретил кота! Представляешь, сидит один у окошка в наушниках и ритмично качает мордочкой. Не знаю, что он слушает, но я решил его взять с собой на трейл — а потом отнести в рюкзаке обратно в город.

## Objective

Reproduce the documented solution for cat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 🔍 Анализ
- Step 1: Remove Client-Side Protection
- 🚩 Flag

## Phases

### analysis: 🔍 Анализ

При открытии страницы видим Three.js runner game с боковой панелью "Чит-коды". В панели есть:

Documented artifact:
  
Осталось камней: 500

### analysis: Step 1: Remove Client-Side Protection

Открываем DevTools Console и снимаем защиту:

```javascript
// Убираем размытие
document.querySelector('.cheat-copy-canvas').style.filter = 'none';

// Скрываем перекрывающий элемент  
document.querySelector('.cheat-cover').style.display = 'none';
```

### flag_recovery: 🚩 Flag

💡 Flag Origin: Отсылка к условию — кот с наушниками (music) в автобусе, которого взяли в рюкзаке (backpack) на трейл.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `cat/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/cat/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
