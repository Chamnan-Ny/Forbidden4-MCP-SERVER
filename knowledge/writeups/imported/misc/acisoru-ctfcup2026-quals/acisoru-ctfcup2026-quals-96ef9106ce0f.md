# Russian Post: Trust Level | mobile

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E418A1F2B27E72A`
> Repository: acisoru/ctfcup2026-quals
> Original path: mobile/russian-post/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/mobile/russian-post/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Перед вами идеальное приложение для курьеров: минималистичный интерфейс, важный виджет с посылкой, строгая проверка курьера и полное ощущение, что кто-то в продуктовой команде слишком поверил в слово "запечатано". Курьеру обещали, что внутри приложения все надежно: маршрут выдается только "своим", секретная посылка выглядит закрытой, а кнопки говорят ровно столько, сколько должен знать человек на смене. Ваша задача проще и неприятнее для разработчиков: понять, что именно спрятано в посылке.

## Concept

Перед вами идеальное приложение для курьеров: минималистичный интерфейс, важный виджет с посылкой, строгая проверка курьера и полное ощущение, что кто-то в продуктовой команде слишком поверил в слово "запечатано". Курьеру обещали, что внутри приложения все надежно: маршрут выдается только "своим", секретная посылка выглядит закрытой, а кнопки говорят ровно столько, сколько должен знать человек на смене. Ваша задача проще и неприятнее для разработчиков: понять, что именно спрятано в посылке.

## Objective

Reproduce the documented solution for Russian Post: Trust Level | mobile and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Решение
- Решение (command 2)
- Вариант Решения Через MITM
- Вариант Решения Через MITM (command 2)

## Tools

burpsuite, docker, jadx

## Phases

### analysis: Решение

1. Установить APK на эмулятор или rooted-устройство. Приложение обнаружит недоверенное окружение и остановит синхронизацию до первого API-запроса. 2. Разобрать APK через jadx/apktool и найти: BuildConfig.API_BASE_URL MainActivity.isRootedEnvironment() NativeBridge mobilelib.Mobilelib GET /api/config POST /api/parcel POST /api/key JSON-поле "rooted" диагностическую кнопку допуска, почти пустой probe-запрос к /api/key и метод сборки полного key-request из prefs запись parcel.xml в приватные Shared

```bash
adb shell su -c 'cat /data/data/com.ctf.sealedprefs/shared_prefs/parcel.xml' > parcel.xml
```

**Expected:** GET  /api/config  -> challenge, expires_at, session
POST /api/parcel  -> sealed parcel, IV, receipt
...
sealed_parcel
iv
challenge
expires_at
session
receipt
package
version
rooted=false
fingerprint
model
android_id
...
POST /api/key -> session key

### analysis: Решение (command 2)

1. Установить APK на эмулятор или rooted-устройство. Приложение обнаружит недоверенное окружение и остановит синхронизацию до первого API-запроса. 2. Разобрать APK через jadx/apktool и найти: BuildConfig.API_BASE_URL MainActivity.isRootedEnvironment() NativeBridge mobilelib.Mobilelib GET /api/config POST /api/parcel POST /api/key JSON-поле "rooted" диагностическую кнопку допуска, почти пустой probe-запрос к /api/key и метод сборки полного key-request из prefs запись parcel.xml в приватные Shared

```bash
adb root
adb pull /data/data/com.ctf.sealedprefs/shared_prefs/parcel.xml parcel.xml
```

**Expected:** GET  /api/config  -> challenge, expires_at, session
POST /api/parcel  -> sealed parcel, IV, receipt
...
sealed_parcel
iv
challenge
expires_at
session
receipt
package
version
rooted=false
fingerprint
model
android_id
...
POST /api/key -> session key

### analysis: Вариант Решения Через MITM

MITM не заменяет патч root-check. Сначала участнику все равно нужно заставить приложение считать устройство доверенным, иначе оно не дойдет до нормального протокола и не сохранит данные маршрута. 1. Установить APK на эмулятор или rooted-устройство и убедиться, что приложение блокируется локальной проверкой. 2. Разобрать APK через jadx/apktool и найти: MainActivity.isRootedEnvironment() native root-check через mobilelib.Mobilelib certificate pinning через res/raw/server_cert.pem GET /api/config P

Documented artifact:
{
  "package": "com.ctf.sealedprefs",
  "version": 2,
  "challenge": "...",
  "expires_at": 1234567890,
  "session": "...",
  "rooted": false,
  "fingerprint": "...",
  "model": "...",
  "android_id": "...",
  "receipt": "..."
}

**Expected:** GET  /api/config  -> challenge, expires_at, session
POST /api/parcel  -> parcel, iv, receipt
POST /api/key     -> probe: сервер жив и ждет signed route parameters

### analysis: Вариант Решения Через MITM (command 2)

MITM не заменяет патч root-check. Сначала участнику все равно нужно заставить приложение считать устройство доверенным, иначе оно не дойдет до нормального протокола и не сохранит данные маршрута. 1. Установить APK на эмулятор или rooted-устройство и убедиться, что приложение блокируется локальной проверкой. 2. Разобрать APK через jadx/apktool и найти: MainActivity.isRootedEnvironment() native root-check через mobilelib.Mobilelib certificate pinning через res/raw/server_cert.pem GET /api/config P

Documented artifact:
{
  "key": "...",
  "algorithm": "parcel-v2"
}

**Expected:** GET  /api/config  -> challenge, expires_at, session
POST /api/parcel  -> parcel, iv, receipt
POST /api/key     -> probe: сервер жив и ждет signed route parameters

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `mobile/russian-post/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/mobile/russian-post/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
