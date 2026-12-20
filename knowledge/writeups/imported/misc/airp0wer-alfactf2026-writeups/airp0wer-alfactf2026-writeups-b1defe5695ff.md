# Новая куртка

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D7B3C0D3E6B042B`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: newjacket/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/newjacket/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Хайповый бренд горпкор-одежды запускает закрытые продажи новой куртки и обещает, что доступ будет только для своих — через внутренний сервер с двухфакторной аутентификацией. Проблема в том, что куртка вам нужна, а вот слушать ещё неделю, как какой-то тип с аватаркой из спешалти-кофейни рассказывает про важность многослойной одежды, вы не готовы. Оформите заказ на куртку раньше ушлых перекупов. Система защиты: home_newjacket_.bashrc — после ssh-логина исполняется такая «2FA»:

## Concept

Хайповый бренд горпкор-одежды запускает закрытые продажи новой куртки и обещает, что доступ будет только для своих — через внутренний сервер с двухфакторной аутентификацией. Проблема в том, что куртка вам нужна, а вот слушать ещё неделю, как какой-то тип с аватаркой из спешалти-кофейни рассказывает про важность многослойной одежды, вы не готовы. Оформите заказ на куртку раньше ушлых перекупов. Система защиты: home_newjacket_.bashrc — после ssh-логина исполняется такая «2FA»:

## Objective

Reproduce the documented solution for Новая куртка and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Условие
- Условие (command 2)

## Phases

### analysis: Условие

Хайповый бренд горпкор-одежды запускает закрытые продажи новой куртки и обещает, что доступ будет только для своих — через внутренний сервер с двухфакторной аутентификацией. Проблема в том, что куртка вам нужна, а вот слушать ещё неделю, как какой-то тип с аватаркой из спешалти-кофейни рассказывает про важность многослойной одежды, вы не готовы. Оформите заказ на куртку раньше ушлых перекупов. Система защиты: home_newjacket_.bashrc — после ssh-логина исполняется такая «2FA»:

```bash
ssh newjacket-w9gzrloh.alfactf.ru
Username: newjacket
Password: <REDACTED_SECRET>
```

### analysis: Условие (command 2)

Хайповый бренд горпкор-одежды запускает закрытые продажи новой куртки и обещает, что доступ будет только для своих — через внутренний сервер с двухфакторной аутентификацией. Проблема в том, что куртка вам нужна, а вот слушать ещё неделю, как какой-то тип с аватаркой из спешалти-кофейни рассказывает про важность многослойной одежды, вы не готовы. Оформите заказ на куртку раньше ушлых перекупов. Система защиты: home_newjacket_.bashrc — после ssh-логина исполняется такая «2FA»:

```bash
export EDITOR=/usr/bin/vim

old_stty=$(stty -g)
stty intr undef quit undef susp undef

echo 'Type the one-time password.'
read -e -s -r -p 'One-time password: ' otp

stty "$old_stty"

if [[ "$otp" == "[REDACTED]" ]]; then
  echo 'OTP accepted.'
  return
fi

echo '2FA failed.'
logout >/dev/null 2>&1 || exit 1
```

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `newjacket/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/newjacket/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
