# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-95FA9B2F2FDD1B84`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: gyropizza/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/gyropizza/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

В городе открылась новая пиццерия. Владелец — уважаемый в нашей тусовке человек, и в этом месяце с каждым заказом приезжают редкие EDC-аксессуары. Один негодяй забрал заказ автора, и нужно «восстановить справедливость» — оплатить с его карточки самый дорогой товар. Вложения: gyropizza_acc3cd3.tar.gz Решений на платформе во время CTF: 0.

## Concept

В городе открылась новая пиццерия. Владелец — уважаемый в нашей тусовке человек, и в этом месяце с каждым заказом приезжают редкие EDC-аксессуары. Один негодяй забрал заказ автора, и нужно «восстановить справедливость» — оплатить с его карточки самый дорогой товар. Вложения: gyropizza_acc3cd3.tar.gz Решений на платформе во время CTF: 0.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Анализ системы
- Уязвимость 1: Set-Cookie до проверки CSRF
- Уязвимость 2: Reflected XSS на лендинге через `htmlspecialchars
- Уязвимость 2: Reflected XSS на лендинге через `htmlspecialchars` (command 2)

## Tools

curl, python, strings, john, docker

## Phases

### analysis: Анализ системы

Сервис состоит из четырёх компонент в одном docker-compose: Ключевой нюанс инфраструктуры — внутренние docker-aliases в bot-контейнере (docker-compose.yml): То есть из браузера бота резолвятся не только публичные *-gyropizza-*.alfactf.ru за прокси, но и внутренние landing.alfactf.local / delivery.alfactf.local напрямую к бэкендам. Это окажется важным.

Documented artifact:
networks:
 default:
 aliases:
 - delivery.alfactf.local
 - landing.alfactf.local
 - bot.alfactf.local

### analysis: Уязвимость 1: Set-Cookie до проверки CSRF

backend/internal/handlers/landing.go, обработчик /api/landing/callback: Даже с заведомо невалидным CSRF-токеном backend сначала кладёт произвольное значение в cookie landing_phone, и только потом отвергает запрос. Редирект ведёт на /?callback=csrf#callback, где этот cookie рендерится в HTML.

```go
phone := strings.TrimSpace(r.PostFormValue("phone"))
if phone != "" {
 h.setLandingPhoneCookie(w, phone) // ← cookie ставится ДО проверки
}
csrfToken := r.PostFormValue("csrf_token")
csrfCookie, err := r.Cookie("landing_csrf")
if err != nil || csrfToken == "" || csrfCookie == nil ||
 csrfCookie.Value == "" || csrfToken != csrfCookie.Value {
 redirectLandingCallback(w, r, "csrf") // редирект на /?callback=csrf
 return
}
```

### analysis: Уязвимость 2: Reflected XSS на лендинге через `htmlspecialchars`

landing/index.php: PHP 8.0: дефолтные флаги htmlspecialchars — ENT_COMPAT | ENT_HTML401. ENT_COMPAT экранирует только ", одинарную кавычку оставляет. Дефолт сменился на ENT_QUOTES только в PHP 8.1. Атрибут value обёрнут в одинарные кавычки → ' ломает атрибут → инъекция произвольных HTML-атрибутов. Тривиальный autofocus onfocus не работает: после редиректа URL содержит fragment #callback, и Chrome блокирует автофокус. Стабильный триггер — пристроиться к существующей CSS-анимации shimmer на лендин

```php
if (!empty($_COOKIE['landing_phone'])) {
 $phoneValue = rawurldecode($_COOKIE['landing_phone']);
}
// …
?>
```

### analysis: Уязвимость 2: Reflected XSS на лендинге через `htmlspecialchars` (command 2)

landing/index.php: PHP 8.0: дефолтные флаги htmlspecialchars — ENT_COMPAT | ENT_HTML401. ENT_COMPAT экранирует только ", одинарную кавычку оставляет. Дефолт сменился на ENT_QUOTES только в PHP 8.1. Атрибут value обёрнут в одинарные кавычки → ' ломает атрибут → инъекция произвольных HTML-атрибутов. Тривиальный autofocus onfocus не работает: после редиректа URL содержит fragment #callback, и Chrome блокирует автофокус. Стабильный триггер — пристроиться к существующей CSS-анимации shimmer на лендин

Documented artifact:
' id=PAYLOAD_BASE64 style=animation-name:shimmer;animation-duration:1s
 onanimationstart=eval(atob(this.id)) x='

### analysis: Уязвимость 3: Stored XSS в delivery через `address.label`

frontend/src/components/AddressBlock.jsx: Бэкенд сохраняет label без санитайза, а фронтенд рендерит через innerHTML. Через POST /api/addresses можно положить адрес со злым label: Когда SPA на /addresses отрисует список адресов сессии, XSS выполнится в origin delivery.* и получит SOP-доступ ко всему API — /api/cards, /api/menu, /api/orders. Content-Type: text/plain достаточно: Go-декодер JSON в backend не строгий по типу, и text/plain не вызывает CORS preflight, так что cross-origin POST с creden

```bash
node.innerHTML = `

**${address.label}**

` + /* … */;
```

### analysis: Уязвимость 3: Stored XSS в delivery через `address.label` (command 2)

frontend/src/components/AddressBlock.jsx: Бэкенд сохраняет label без санитайза, а фронтенд рендерит через innerHTML. Через POST /api/addresses можно положить адрес со злым label: Когда SPA на /addresses отрисует список адресов сессии, XSS выполнится в origin delivery.* и получит SOP-доступ ко всему API — /api/cards, /api/menu, /api/orders. Content-Type: text/plain достаточно: Go-декодер JSON в backend не строгий по типу, и text/plain не вызывает CORS preflight, так что cross-origin POST с creden

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `gyropizza/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/gyropizza/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
