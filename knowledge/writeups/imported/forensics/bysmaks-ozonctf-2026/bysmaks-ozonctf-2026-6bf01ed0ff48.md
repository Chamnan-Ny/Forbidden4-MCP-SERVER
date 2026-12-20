# Капуста | Hard | forensic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11243DBDA8B201F9`
> Repository: bysmaks/OzonCTF-2026
> Original path: forensic/kapusta/README.md
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/forensic/kapusta/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

Гоша во время одной из вылазок нашёл заброшенную радио-станцию. Внутри уцелел терминал с непонятной программой шифрования и файл с записями радио-сигналов. В одном из каталогов была записка, гласящая что сигналы хранят в себе рецеп приготовления межгалактической капусты. Гоша мечтает его заполучить. Помогите ему раздобыть столь ценное сокровище.

## Concept

Гоша во время одной из вылазок нашёл заброшенную радио-станцию. Внутри уцелел терминал с непонятной программой шифрования и файл с записями радио-сигналов. В одном из каталогов была записка, гласящая что сигналы хранят в себе рецеп приготовления межгалактической капусты. Гоша мечтает его заполучить. Помогите ему раздобыть столь ценное сокровище.

## Objective

Reproduce the documented solution for Капуста | Hard | forensic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Решение
- Решение (command 2)
- Решение (command 3)

## Tools

python, file

## Phases

### analysis: Решение

Используя инструмент для анализа записанных сигналов inspectrum, можно увидеть форму сигнала Сразу или по поиску по картинам, можно определить что это FHSS, который используется в LoRa чипов sx127x. Дальше составим pipeline в gnuradio для декодирования сигнала, используя, например модуль tapparelj/gr-lora_sdr для LoRa. Sample rate возьмём с картинки, 1 MSPS - 1000000 SPS Мы получим защифрованные сообщения. Эксплоит

```python
import os as _0IIlIl

from cryptography.hazmat.backends import default_backend as _lIIlIlI
from cryptography.hazmat.primitives import hashes as _IlIlIIl
from cryptography.hazmat.primitives import padding as _lIIlIll
from cryptography.hazmat.primitives.ciphers import Cipher as _IIlIllI, algorithms as _lIlIlIl, modes as _IllIIlI
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC as _IIllIIl

IlIIlIl = b'\x59\x61\x5f\x43\x62\x45\x4a\x4c\x5f\x42\x63\x75\x5f\x43\x4d\x45\x54\x41\x4e\x59\x5f\x48\x4f\x5f\x48\x45\x5f\x48\x41\x45\x4a\x4c\x43\x39'

def _lIIIIll(_IlllIIl: str) -> bytes:
    _llIIIIl = _0IIlIl.urandom(16)
    _IlIIIIl = _0IIlIl.urandom(16)
    _IlllIlI = _IIllIIl(
        algorithm=_IlIlIIl.SHA256(),
        length=32,
        salt=_llIIIIl,
        iterations=100000,
        backend=_lIIlIlI()
    )
    _IIlIlII = _IlllIlI.derive(IlIIlIl)
    _IIlIIll = _lIIlIll.PKCS7(_lIlIlIl.AES.block_size).padder()
    _llIIlIl = _IIlIIll.update(_IlllIIl.encode('utf-8')) + _IIlIIll.finalize()
    _IllIIll = _IIlIllI(_lIlIlIl.AES(_IIlIlII), _IllIIlI.CBC(_IlIIIIl), backend=_lIIlIlI())
    _lIlIllI = _IllIIll.encryptor()
    _IlIIlIl = _lIlIllI.update(_llIIlIl) + _lIlIllI.finalize()
    return _llIIIIl + _IlIIIIl + _IlIIlIl

while 1:
    print(_lIIIIll(input()).hex())
```

**Expected:** ******* MESSAGE DEBUG PRINT ********
85e6a2c97315e869794d0d6ea1b04f088e4e832d45b2cec19ef62a08d9070569ea77c1e5144867c4f12a7f763e31012a
************************************
******* MESSAGE DEBUG PRINT ********
85e6a2c97315e869794d0d6ea1b04f088e4e832d45b2cec19ef62a08d9070569ea77c1e5144867c4f12a7f763e31012a
************************************
******* MESSAGE DEBUG PRINT ********
7f04552878f20be8017347ca3f09e6ce3964e32486c787d66bddce19b12c0b4b766d44445de721e4368aaeebf5b3cb2d
************************************
******* MESSAGE DEBUG PRINT ********
30ee580d1464f06d0ab68c93de545c2443c971070fb91d71e583cc8219ce491e98785e6e52b932c693fdaed3cb75502bc8e74359c1acf622127739cf4a49e4a66235433eed2608c0fcaaa20a7a9568eb
************************************
******* MESSAGE DEBUG PRINT ********
7f04552878f20be8017347ca3f09e6ce3964e32486c787d66bddce19b12c0b4b766d44445de721e4368aaeebf5b3cb2d
************************************
******* MESSAGE DEBUG PRINT ********
3121f674c872b0c60f9c760fab200e133c5d7aaed6bd

### analysis: Решение (command 2)

Используя инструмент для анализа записанных сигналов inspectrum, можно увидеть форму сигнала Сразу или по поиску по картинам, можно определить что это FHSS, который используется в LoRa чипов sx127x. Дальше составим pipeline в gnuradio для декодирования сигнала, используя, например модуль tapparelj/gr-lora_sdr для LoRa. Sample rate возьмём с картинки, 1 MSPS - 1000000 SPS Мы получим защифрованные сообщения. Эксплоит

```python
import os

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

SECRET_PASSWORD = b'Ya_CbEJL_Bcu_CMETANY_HO_HE_HAEJLC9'

def encrypt_message(plaintext: str) -> bytes:
    salt = os.urandom(16)
    iv = os.urandom(16)

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    key = kdf.derive(SECRET_PASSWORD)

    padder = padding.PKCS7(algorithms.AES.block_size).padder()
    padded_data = padder.update(plaintext.encode('utf-8')) + padder.finalize()

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    encrypted = encryptor.update(padded_data) + encryptor.finalize()

    return salt + iv + encrypted

while 1:
    print(encrypt_message(input()).hex())
```

**Expected:** ******* MESSAGE DEBUG PRINT ********
85e6a2c97315e869794d0d6ea1b04f088e4e832d45b2cec19ef62a08d9070569ea77c1e5144867c4f12a7f763e31012a
************************************
******* MESSAGE DEBUG PRINT ********
85e6a2c97315e869794d0d6ea1b04f088e4e832d45b2cec19ef62a08d9070569ea77c1e5144867c4f12a7f763e31012a
************************************
******* MESSAGE DEBUG PRINT ********
7f04552878f20be8017347ca3f09e6ce3964e32486c787d66bddce19b12c0b4b766d44445de721e4368aaeebf5b3cb2d
************************************
******* MESSAGE DEBUG PRINT ********
30ee580d1464f06d0ab68c93de545c2443c971070fb91d71e583cc8219ce491e98785e6e52b932c693fdaed3cb75502bc8e74359c1acf622127739cf4a49e4a66235433eed2608c0fcaaa20a7a9568eb
************************************
******* MESSAGE DEBUG PRINT ********
7f04552878f20be8017347ca3f09e6ce3964e32486c787d66bddce19b12c0b4b766d44445de721e4368aaeebf5b3cb2d
************************************
******* MESSAGE DEBUG PRINT ********
3121f674c872b0c60f9c760fab200e133c5d7aaed6bd

### analysis: Решение (command 3)

Используя инструмент для анализа записанных сигналов inspectrum, можно увидеть форму сигнала Сразу или по поиску по картинам, можно определить что это FHSS, который используется в LoRa чипов sx127x. Дальше составим pipeline в gnuradio для декодирования сигнала, используя, например модуль tapparelj/gr-lora_sdr для LoRa. Sample rate возьмём с картинки, 1 MSPS - 1000000 SPS Мы получим защифрованные сообщения. Эксплоит

```python
import sys

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding, hashes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

SECRET_PASSWORD = b'Ya_CbEJL_Bcu_CMETANY_HO_HE_HAEJLC9'

def decrypt_message(encrypted_data: bytes) -> str:
    if len(encrypted_data)  1:
        hex_input = sys.argv[1].strip()
    else:
        hex_input = sys.stdin.read().strip()

    if not hex_input:
        print("Ошибка: не переданы зашифрованные данные (hex-строка)", file=sys.stderr)
        sys.exit(1)

    try:
        encrypted_bytes = bytes.fromhex(hex_input)
    except ValueError:
        print("Ошибка: неверный hex-формат", file=sys.stderr)
        sys.exit(1)

    try:
        plaintext = decrypt_message(encrypted_bytes)
        print(plaintext)
    except Exception as e:
        print(f"Ошибка расшифровки: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
```

**Expected:** ******* MESSAGE DEBUG PRINT ********
85e6a2c97315e869794d0d6ea1b04f088e4e832d45b2cec19ef62a08d9070569ea77c1e5144867c4f12a7f763e31012a
************************************
******* MESSAGE DEBUG PRINT ********
85e6a2c97315e869794d0d6ea1b04f088e4e832d45b2cec19ef62a08d9070569ea77c1e5144867c4f12a7f763e31012a
************************************
******* MESSAGE DEBUG PRINT ********
7f04552878f20be8017347ca3f09e6ce3964e32486c787d66bddce19b12c0b4b766d44445de721e4368aaeebf5b3cb2d
************************************
******* MESSAGE DEBUG PRINT ********
30ee580d1464f06d0ab68c93de545c2443c971070fb91d71e583cc8219ce491e98785e6e52b932c693fdaed3cb75502bc8e74359c1acf622127739cf4a49e4a66235433eed2608c0fcaaa20a7a9568eb
************************************
******* MESSAGE DEBUG PRINT ********
7f04552878f20be8017347ca3f09e6ce3964e32486c787d66bddce19b12c0b4b766d44445de721e4368aaeebf5b3cb2d
************************************
******* MESSAGE DEBUG PRINT ********
3121f674c872b0c60f9c760fab200e133c5d7aaed6bd

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `forensic/kapusta/README.md`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/forensic/kapusta/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
