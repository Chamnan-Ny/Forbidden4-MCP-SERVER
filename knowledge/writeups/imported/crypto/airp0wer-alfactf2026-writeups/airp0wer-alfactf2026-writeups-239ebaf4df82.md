# Диджитал-рюкзак

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D9D9C3AADF931BB`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: backpack/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/backpack/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

"Nothing beats a Digital Backpack! And right now you can save 50 pounds per person !" Диджитал-рюкзак — новое приспособление для всех хайкеров, защищённое от всех хакеров. В него можно сложить не только обычные вещи, но и свои данные в шифрованном виде. Подключайте флешку и пакуйте в рюкзак все нужные файлы, чтобы удобно их переносить. Ваш товарищ недавно купил этот рюкзак, но тот невовремя обновился, и теперь он не может достать свои данные. Помогите ему! nc backpack-t32vei5w.alfactf.ru 30034 Unzip the backpack: 6D5LCc1QprneFFb5adiPOQ Исходный код: backpack_398b99e.tar.gz

## Concept

"Nothing beats a Digital Backpack! And right now you can save 50 pounds per person !" Диджитал-рюкзак — новое приспособление для всех хайкеров, защищённое от всех хакеров. В него можно сложить не только обычные вещи, но и свои данные в шифрованном виде. Подключайте флешку и пакуйте в рюкзак все нужные файлы, чтобы удобно их переносить. Ваш товарищ недавно купил этот рюкзак, но тот невовремя обновился, и теперь он не может достать свои данные. Помогите ему! nc backpack-t32vei5w.alfactf.ru 30034 Unzip the backpack: 6D5LCc1QprneFFb5adiPOQ Исходный код: backpack_398b99e.tar.gz

## Objective

Reproduce the documented solution for Диджитал-рюкзак and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Уязвимость — PKCS#7 padding oracle
- 3. Workflow одного запроса к оракулу
- 5. Запуск
- 5. Запуск (command 2)

## Tools

netcat, python, pwntools, file, openssl, docker

## Phases

### analysis: 2. Уязвимость — PKCS#7 padding oracle

Команда get запускает pipeline: Ответы клиенту: Подстрока failed to decrypt присутствует только в первом случае → однобитовый оракул.

**Expected:** aes_decrypt_cbc(PKCS#7 check) → inspect_gzip_header → gzip_decompress

### analysis: 3. Workflow одного запроса к оракулу

Файлы сортируются по hex id (qsort в collect_file_entries), поэтому наш blob может быть unknown_file_1 или unknown_file_2 — disambiguate по размеру через get-raw.

Documented artifact:
put-raw 32          # IV' (16 байт) || target_ct (16 байт)
ls                  # видим 2 файла: флаг (96B) и наш blob (32B)
get-raw       # по размеру определяем, какое имя наше
get        # оракул: есть/нет "failed to decrypt"
rm         # cleanup, чтобы счётчик unknown_file_N не рос

### analysis: 5. Запуск

Локальный sanity (docker): Удалённо с VPS (геоблок обходится через Финляндию): Метрики: ~90–130s/блок на srv-01, 6 блоков × ~120s ≈ 10.5 минут. ~4096 oracle-запросов на блок (256 × 16 + disambiguation). Скрипт: solve/solve.py — pwntools, класс Backpack, функция attack_one_block. Опции --block N, --from-block N, --save .

```bash
cd tasks-2026/backpack/files/backpack_398b99e/backpack && docker compose up -d --build
cd ../../.. && python3 solve/solve.py --host 127.0.0.1 --port 30034 --block 1
# Block 1 = b'VIP ticket to Na'  (~12s)
```

### analysis: 5. Запуск (command 2)

Локальный sanity (docker): Удалённо с VPS (геоблок обходится через Финляндию): Метрики: ~90–130s/блок на srv-01, 6 блоков × ~120s ≈ 10.5 минут. ~4096 oracle-запросов на блок (256 × 16 + disambiguation). Скрипт: solve/solve.py — pwntools, класс Backpack, функция attack_one_block. Опции --block N, --from-block N, --save .

```bash
scp tasks-2026/backpack/solve/solve.py root@{target_ip}:/root/backpack_solve.py
scripts/srv.sh 01 "nohup python3 /root/backpack_solve.py \
    --host backpack-t32vei5w.alfactf.ru --port 30034 \
    --save /root/backpack_pt.bin > /root/backpack_run.log 2>&1 &"

# мониторинг:
scripts/srv.sh 01 "tail -25 /root/backpack_run.log; xxd /root/backpack_pt.bin"

# выкачать результат:
scp root@{target_ip}:/root/backpack_pt.bin tasks-2026/backpack/artifacts/pt.bin
```

### analysis: 6. Извлечение флага

PKCS#7 unpad (pad byte \x0f = 15 × 0x0f), grep alfa{ → флаг.

Documented artifact:
Full plaintext (112B с padding):
b'VIP ticket to Nadezhda Kadysheva\'s concert. Date: April 25, 7:00 PM. '
b'Location: <REDACTED_FLAG>.\x0f\x0f\x0f...'

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `backpack/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/backpack/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
