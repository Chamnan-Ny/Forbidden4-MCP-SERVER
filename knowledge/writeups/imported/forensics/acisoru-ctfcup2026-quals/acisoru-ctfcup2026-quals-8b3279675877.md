# Mobile Treasure Hunters | forensics, mobile, reverse

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BADEC0DEE5894B21`
> Repository: acisoru/ctfcup2026-quals
> Original path: forensics/mobile-forensics/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/forensics/mobile-forensics/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Изъят телефон курьера. Переписка велась в мессенджере Burnt Note, где сообщения самоуничтожаются после прочтения. После тотальной чистки таблица сообщений пуста, а синхронизация с сервером sync.burntnote.onion недоступна. Восстановите последнее сообщение переписки и найдите в нём контрольную фразу.

## Concept

Изъят телефон курьера. Переписка велась в мессенджере Burnt Note, где сообщения самоуничтожаются после прочтения. После тотальной чистки таблица сообщений пуста, а синхронизация с сервером sync.burntnote.onion недоступна. Восстановите последнее сообщение переписки и найдите в нём контрольную фразу.

## Objective

Reproduce the documented solution for Mobile Treasure Hunters | forensics, mobile, reverse and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Выдать участникам
- 1. Собрать seed
- 2. Восстановить сообщения
- 3. Расшифровать цепочку

## Tools

python

## Phases

### analysis: Выдать участникам

evidence.tar.gz burntnote.apk В архиве находятся: release.lock, контакты, Wi-Fi, Chrome-история и tombstone создают шум. APK нужен для восстановления форматов seed и криптографических параметров; запускать его бессмысленно — сервер мёртв.

**Expected:** handout/evidence.tar.gz  — forensic-образ с артефактами устройства
handout/burntnote.apk    — APK Burnt Note для реверса
...
/data/data/com.ctf.burntnote/databases/messages.db
/data/data/com.ctf.burntnote/databases/messages.db-wal
/data/data/com.ctf.burntnote/shared_prefs/burnt_settings.xml
/data/data/com.ctf.burntnote/files/diagnostics.log
/data/data/com.ctf.burntnote/files/release.lock
/data/data/com.android.chrome/app_chrome/Default/History
/data/data/com.android.providers.contacts/databases/contacts2.db
/data/data/com.whatsapp/databases/msgstore.db
/data/misc/wifi/WifiConfigStore.xml
/data/secure/0/settings_secure.xml
/data/tombstones/tombstone_00
/sdcard/DCIM/Camera/IMG_20260113_192401.jpg

### analysis: 1. Собрать seed

Найти четыре 12-символьных hex-фрагмента: Привести все метки к UTC, отсортировать фрагменты по времени и склеить их через . Для текущей выдачи порядок такой: Для Chrome: Затем найти ANDROID_ID в settings_secure.xml и получить master key:

**Expected:** WhatsApp (16:02:11Z)
Фото (16:24:01Z)
diagnostics.log (16:31:02.011Z)
Chrome (16:45:33Z)
...
utc_ms = visit_time / 1000 - 11644473600000
...
seed_string = "---"
salt        = Settings.Secure.ANDROID_ID
master      = PBKDF2-HMAC-SHA256(seed_string, salt, 100000, 32)

### analysis: 2. Восстановить сообщения

Схема таблицы: Нужно собрать 12 строк из всех физических источников: сообщения 1, 3, 5, 6 и 7 видны в основной базе; сообщения 2 и 4 находятся в freeblock-остатках и удалённых ячейках; freelist содержит удалённую таблицу drafts и шум; сообщения 8–12 находятся в ранних кадрах WAL до финального DELETE. Первые 8 байт WAL обнулены, поэтому стандартный SQLite игнорирует WAL. Его нужно разобрать вручную: 32-байтный заголовок, затем 24-байтные заголовки кадров и страницы. Для поиска строк полезна сигна

Documented artifact:
CREATE TABLE messages(
  id INTEGER PRIMARY KEY,
  created_at INTEGER NOT NULL,
  sender TEXT NOT NULL,
  nonce BLOB NOT NULL,
  frame BLOB NOT NULL
);

**Expected:** 00 05 0f 24 96 1c

### analysis: 3. Расшифровать цепочку

frame_i содержит ciphertext || tag. Открывать сообщения нужно строго по порядку: ключ сообщения 12 зависит от полного 1400-байтного plaintext сообщения 11, включая нулевой padding.

**Expected:** key_1 = HMAC-SHA256(master, "burnt-note/root")
key_i = HMAC-SHA256(key_{i-1}, padded_plain_{i-1} + "|burnt-note/step|" + i)

padded_plain_i = UTF-8(text_i), zero-padded до 1400 байт
aad_i          = "burnt-note/msg/" + i
frame_i        = AES-256-GCM(key_i, nonce_i, aad_i, padded_plain_i)
...
k1 <- HMAC(master, "burnt-note/root")
p1 <- GCM-open(k1, row1)
k2 <- HMAC(k1, p1 || "|burnt-note/step|2")
p2 <- GCM-open(k2, row2)
...

### analysis: Сборка и проверка

Из корня burnt-note: Сборка APK: Для публикации используется R8. Полный release pipeline: Авторский solver использует Python stdlib и Pillow для чтения EXIF; AES-256-GCM реализован локально в tools/aesgcm.py.

```bash
cd tools
python3 build_evidence.py
python3 check_parity.py
cd ..
python3 solve/solve.py handout/evidence.tar.gz
```

### analysis: Сборка и проверка (command 2)

Из корня burnt-note: Сборка APK: Для публикации используется R8. Полный release pipeline: Авторский solver использует Python stdlib и Pillow для чтения EXIF; AES-256-GCM реализован локально в tools/aesgcm.py.

```bash
cd android
./build_apk.sh
```

### analysis: Сборка и проверка (command 3)

Из корня burnt-note: Сборка APK: Для публикации используется R8. Полный release pipeline: Авторский solver использует Python stdlib и Pillow для чтения EXIF; AES-256-GCM реализован локально в tools/aesgcm.py.

```bash
R8_VERSION=9.5.26 tools/build_release.sh
```

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `forensics/mobile-forensics/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/forensics/mobile-forensics/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
