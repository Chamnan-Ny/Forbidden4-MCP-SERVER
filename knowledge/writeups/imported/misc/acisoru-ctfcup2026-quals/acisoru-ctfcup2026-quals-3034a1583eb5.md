# GoMobileNativeLib

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5FF5C6BB5B248059`
> Repository: acisoru/ctfcup2026-quals
> Original path: mobile/russian-post/sources/GoMobileNativeLib/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/mobile/russian-post/sources/GoMobileNativeLib/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

isRootedEnvironment(fingerprint, model, product, tags) verifySealedParcel(parcelB64, ivB64, keyB64) fF1..fF12 возвращают только decoy-строки в формате флага Настоящий plaintext-флаг в native-библиотеке не хранится. Он остается на backend и попадает к игроку только как encrypted parcel.

## Concept

isRootedEnvironment(fingerprint, model, product, tags) verifySealedParcel(parcelB64, ivB64, keyB64) fF1..fF12 возвращают только decoy-строки в формате флага Настоящий plaintext-флаг в native-библиотеке не хранится. Он остается на backend и попадает к игроку только как encrypted parcel.

## Objective

Reproduce the documented solution for GoMobileNativeLib and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Сборка AAR
- Интеграция С APK
- Что Не Коммитить

## Phases

### analysis: Сборка AAR

Для локальной сборки нужны gomobile, gobind, Android SDK и Android NDK.

```bash
gomobile bind -target=android -androidapi=23 -trimpath -ldflags='-s -w' -o mobilelib.aar .
```

### analysis: Интеграция С APK

android/build_apk.sh по умолчанию берет: Скрипт проверяет, что AAR содержит методы: Если AAR отсутствует или устарел, сборка APK остановится с ошибкой.

**Expected:** GoMobileNativeLib/mobilelib.aar
...
isRootedEnvironment(String, String, String, String)
verifySealedParcel(String, String, String)

### analysis: Что Не Коммитить

Эти файлы генерируются локально и игнорируются: Перед публикацией handout пересоберите AAR, затем APK, и обновите sealed-prefs.apk в корне таска.

**Expected:** mobilelib.aar
mobilelib-sources.jar
mylib_unpacked/

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `mobile/russian-post/sources/GoMobileNativeLib/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/mobile/russian-post/sources/GoMobileNativeLib/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
