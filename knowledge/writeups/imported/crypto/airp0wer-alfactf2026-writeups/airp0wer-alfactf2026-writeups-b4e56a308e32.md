# Закрытый дроп

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-735D442CE82A9652`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: sealed/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/sealed/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Культовый аутдор-бренд решил, что обычные промокоды недостаточно элитарны, поэтому для избранных клиентов, партнёров и прочих апостолов мембраны разослал специальные айфоны с собственным сверхзащищённым приложением. Через это приложение открывались закрытые дропы, персональные скидки и, вероятно, чувство морального превосходства над людьми в обычных худи. Никаких рассылок, никаких скриншотов, ссылкой не поделиться — только эксклюзивный доступ, шифрование данных и несколько слоёв маркетингово-оправданной криптографии. Один из этих телефонов обронили на фестивале спешелти-кофе. Конкуренты быстро прикарманили устройство и успели снять только частичный дамп, прежде чем телефон удалённо заблокиро

## Concept

Культовый аутдор-бренд решил, что обычные промокоды недостаточно элитарны, поэтому для избранных клиентов, партнёров и прочих апостолов мембраны разослал специальные айфоны с собственным сверхзащищённым приложением. Через это приложение открывались закрытые дропы, персональные скидки и, вероятно, чувство морального превосходства над людьми в обычных худи. Никаких рассылок, никаких скриншотов, ссылкой не поделиться — только эксклюзивный доступ, шифрование данных и несколько слоёв маркетингово-оправданной криптографии. Один из этих телефонов обронили на фестивале спешелти-кофе. Конкуренты быстро прикарманили устройство и успели снять только частичный дамп, прежде чем телефон удалённо заблокиро

## Objective

Reproduce the documented solution for Закрытый дроп and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Структура дампа
- Реверс DeviceVault
- loadOrCreateKeychainSecret — секрет на диске
- Post-PBKDF transform = HKDF-Expand

## Tools

python, radare2

## Phases

### analysis: Структура дампа

sync_state.dat ровно 228 байт = 12 (nonce) + 200 (ct) + 16 (tag) — классический CryptoKit AES-GCM combined layout.

Documented artifact:
private/var/containers/Bundle/Application/28D38E49-…/DeviceVault.app/DeviceVault   # бинарь
private/var/mobile/Containers/Data/Application/03E00EEB-…/Documents/sync_state.dat # 228 B AES-GCM
private/var/mobile/Containers/Data/Application/03E00EEB-…/Library/Caches/
                                              com.apple.sync.device                # 32 B keychain cache
private/var/wireless/Library/Preferences/com.apple.commcenter.plist                # ICCID, IMEI
private/var/preferences/SystemConfiguration/NetworkInterfaces.plist                # WifiAddress
private/var/hardware/FactoryData/…                                                 # UDID, Serial, ECID, BT MAC

### analysis: Реверс DeviceVault

Бинарь — Swift 5.x, cryptid=0, импортирует CryptoKit, Security, Foundation, UIKit. Радаром (r2 -A) находим master-функцию 0x10000b184:

Documented artifact:
bl readHardwareComponents     → 4 строки: UDID, Serial, ECID(hex), IMEI
bl readNetworkComponents      → 2 строки: WifiAddress, BluetoothAddress
bl readICCID                  → 1 строка: ICCID
bl readSysAppUUID             → 1 строка: data container UUID com.apple.weather
bl loadOrCreateKeychainSecret → 32 байта секрета
bl func_10000658c             → salt builder
bl func_100006e3c             → SHA256(keychain ‖ weather_uuid) password builder
bl func_1000077c4             → PBKDF2 wrapper (читает iter из config.plist)
bl func_100008838             → post-PBKDF (HKDF-Expand с info из config.plist)
bl AESGCM.open                → расшифровка

### analysis: loadOrCreateKeychainSecret — секрет на диске

func_100008d50 читает запись из keychain (SecItemCopyMatching) и параллельно дублирует 32 байта в файл через Foundation.Data.write(to: URL) по пути Library/Caches/com.apple.sync.device. Это позволяет обойти keybag: в дампе есть готовый файл, и расшифровка keychain-2.db не нужна.

```bash
xxd .../Library/Caches/com.apple.sync.device
00000000: 7acf d7d4 f197 fa41 4792 4279 4e97 7948
00000010: 33f7 065c af48 c803 6615 e552 925c 7c67
```

### analysis: Post-PBKDF transform = HKDF-Expand

func_100008838 строит info-строку: грузит vault_suffix (= .v1) из config.plist и аппендит к константе com.devicevault.app → com.devicevault.app.v1. Затем вызывает func_100007b44(prk, info_data, L=0x20). func_100007b44 — стандартный HKDF-Expand: цикл T(i) = HMAC(prk, T(i-1) ‖ info ‖ counter). Для L=32 достаточно одной итерации, поэтому:

```python
aes_key = hmac_sha256(pbkdf, b"com.devicevault.app.v1" + b"\x01")
```

### analysis: Главная ловушка: порядок аргументов PBKDF2

Команда несколько суток стучалась в стену с моделью: 22+ миллиона AES-GCM попыток — все мимо. Корректная интерпретация: Swift-обёртка func_1000077c4 принимает arg1=password, arg2=salt, а master передаёт первым аргументом результат salt-builder'а. То есть переменные надо поменять местами: С точки зрения семантики PBKDF2 это абсолютно эквивалентно (оба — 32 байта высокой энтропии), но порядок принципиально разный для финального ключа. Достаточно было перестать гипотезировать "что является password

Documented artifact:
password = <REDACTED_SECRET> ‖ weather_uuid)
salt     = HMAC-SHA256(SHA256(HW), NW1‖NW2‖ICCID)
pbkdf    = PBKDF2(password, salt, 10007, 32)

### analysis: Главная ловушка: порядок аргументов PBKDF2 (command 2)

Команда несколько суток стучалась в стену с моделью: 22+ миллиона AES-GCM попыток — все мимо. Корректная интерпретация: Swift-обёртка func_1000077c4 принимает arg1=password, arg2=salt, а master передаёт первым аргументом результат salt-builder'а. То есть переменные надо поменять местами: С точки зрения семантики PBKDF2 это абсолютно эквивалентно (оба — 32 байта высокой энтропии), но порядок принципиально разный для финального ключа. Достаточно было перестать гипотезировать "что является password

```python
# результат HMAC от HW/NW идёт как PASSWORD в PBKDF2
pbkdf_password = hmac.new(hw_hash, network_blob, sha256).digest()
# результат SHA256 от keychain/weather идёт как SALT в PBKDF2
pbkdf_salt     = sha256(keychain_secret + weather_uuid).digest()
pbkdf          = pbkdf2_hmac("sha256", pbkdf_password, pbkdf_salt, 10007, 32)
```

### exploitation: Финальный solver

solve/solve.py:

```python
import hashlib, hmac, json
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

UDID, SERIAL, ECID, IMEI = (
    "818f51114fe9694e93b02e8ddb3534e3e71d9ec0",
    "C8PWL460JWF7",
    "000C28403808E02E",
    "352989095784185",
)
WIFI, BLUETOOTH, ICCID = (
    "647033b23730", "64:70:33:B2:70:DC", "8997103124066584148",
)
WEATHER_UUID = "2E3D73AC-3BBE-476A-9CFF-70D323D9ED27"
BUNDLE_ID, VAULT_SUFFIX, ITER = "com.devicevault.app", ".v1", 10007

secret = <REDACTED_SECRET>"Library/Caches/com.apple.sync.device", "rb").read()      # 32 B
hw     = hashlib.sha256((UDID + SERIAL + ECID + IMEI).encode()).digest()
net    = (WIFI + BLUETOOTH + ICCID).encode()

password = <REDACTED_SECRET>, net, hashlib.sha256).digest()
salt     = hashlib.sha256(secret + WEATHER_UUID.encode()).digest()
pbkdf    = hashlib.pbkdf2_hmac("sha256", password, salt, ITER, 32)
key      = hmac.new(pbkdf, (BUNDLE_ID + VAULT_SUFFIX).encode() + b"\x01",
                    hashlib.sha256).digest()

blob = open("Documents/sync_state.dat", "rb").read()
plain = AESGCM(key).decrypt(blob[:12], blob[12:], None)
print(json.loads(plain))
```

### analysis: Plaintext

GET по secret URL отдаёт HTML-страницу закрытого дропа с флагом в качестве «эксклюзивного токена»:

Documented artifact:
{
  "v": 1,
  "entries": [
    {
      "id": "259AA489-96FA-47AA-A9EB-F6458D1B2FCE",
      "label": "Link",
      "secret": "https://sealed-fzb3w9tr.alfactf.ru/drop?code=321ca343f2972fdfcfbea5d6c21f355f",
      "created_at": 1774870195.255075
    }
  ]
}

### analysis: Plaintext (command 2)

GET по secret URL отдаёт HTML-страницу закрытого дропа с флагом в качестве «эксклюзивного токена»:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `sealed/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/sealed/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
