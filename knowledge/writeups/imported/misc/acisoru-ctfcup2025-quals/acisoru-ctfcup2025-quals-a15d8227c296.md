# CTFMarket Exploit Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC7C723CF4D7F533`
> Repository: acisoru/ctfcup2025-quals
> Original path: tasks/beginners/babyweb/solve/README.md
> Source: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/beginners/babyweb/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfcup 2025 Quals
**Difficulty:** 

## Description

Сервер доверяет HTTP-заголовку X-Forwarded-For, который легко подделывается на стороне клиента. Этот заголовок используется для определения геолокации пользователя и, соответственно, валюты для ценообразования.

## Concept

Сервер доверяет HTTP-заголовку X-Forwarded-For, который легко подделывается на стороне клиента. Этот заголовок используется для определения геолокации пользователя и, соответственно, валюты для ценообразования.

## Objective

Reproduce the documented solution for CTFMarket Exploit Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Эксплуатация
- Эксплуатация (command 2)
- Эксплуатация (command 3)

## Tools

curl

## Phases

### analysis: Эксплуатация

Изучите исходный код JavaScript: Отправьте неправильные credentials для получения подсказки: Аутентифицируйтесь с заголовком X-Forwarded-For, указывающим на страну с выгодным курсом валюты. Товар стоит 699.99 RUB (больше чем 100 CTFCoins). Но если использовать валюту с высоким курсом к рублю (например, EUR = 93), то цена станет 699.99/93 = 7.53 EUR < 100 CTFCoins! Используем IP из Европы (EUR, курс ~93) или Швейцарии (CHF, курс ~100). После аутентификации с подделанным IP, цены товаров пересчиты

```bash
curl -X POST http://target:7331/api/auth \
  -H "Content-Type: application/json" \
  -d '{"email":"fake@test.com","password":"fake"}'
```

### analysis: Эксплуатация (command 2)

Изучите исходный код JavaScript: Отправьте неправильные credentials для получения подсказки: Аутентифицируйтесь с заголовком X-Forwarded-For, указывающим на страну с выгодным курсом валюты. Товар стоит 699.99 RUB (больше чем 100 CTFCoins). Но если использовать валюту с высоким курсом к рублю (например, EUR = 93), то цена станет 699.99/93 = 7.53 EUR < 100 CTFCoins! Используем IP из Европы (EUR, курс ~93) или Швейцарии (CHF, курс ~100). После аутентификации с подделанным IP, цены товаров пересчиты

```bash
curl -X POST http://target:7331/api/auth \
  -H "Content-Type: application/json" \
  -H "X-Forwarded-For: {target_ip}" \
  -d '{"email":"valid@email.com","password":"validpass"}' \
  -c cookies.txt
```

### analysis: Эксплуатация (command 3)

Изучите исходный код JavaScript: Отправьте неправильные credentials для получения подсказки: Аутентифицируйтесь с заголовком X-Forwarded-For, указывающим на страну с выгодным курсом валюты. Товар стоит 699.99 RUB (больше чем 100 CTFCoins). Но если использовать валюту с высоким курсом к рублю (например, EUR = 93), то цена станет 699.99/93 = 7.53 EUR < 100 CTFCoins! Используем IP из Европы (EUR, курс ~93) или Швейцарии (CHF, курс ~100). После аутентификации с подделанным IP, цены товаров пересчиты

```bash
curl -X POST http://target:7331/api/purchase \
  -b cookies.txt
```

## Source

- Repository: `acisoru/ctfcup2025-quals`
- Path: `tasks/beginners/babyweb/solve/README.md`
- Commit: `299f6cbd94b6f094eb4c8323d306c7478fdb799a`
- URL: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/beginners/babyweb/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
