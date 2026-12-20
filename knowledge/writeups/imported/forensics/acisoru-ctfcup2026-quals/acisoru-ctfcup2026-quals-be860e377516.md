# My Own FS — разбор

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-619EBFEA6DE946E6`
> Repository: acisoru/ctfcup2026-quals
> Original path: forensics/my-own-fs/solve/WRITEUP.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/forensics/my-own-fs/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Из myfs/src/main.rs: Головной (первый) инод файла, заголовок 51 байт: Продолжение: u32 next, u8 тип = 0, далее 1332 байта данных. Каталог — это файл из записей u32 инод, u8 длина имени, имя. Инод 0 — корень.

## Concept

Из myfs/src/main.rs: Головной (первый) инод файла, заголовок 51 байт: Продолжение: u32 next, u8 тип = 0, далее 1332 байта данных. Каталог — это файл из записей u32 инод, u8 длина имени, имя. Инод 0 — корень.

## Objective

Reproduce the documented solution for My Own FS — разбор and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Формат ФС
- 2. Что видно сразу
- 3. Восстановление

## Tools

python

## Phases

### analysis: 1. Формат ФС

Из myfs/src/main.rs: Головной (первый) инод файла, заголовок 51 байт: Продолжение: u32 next, u8 тип = 0, далее 1332 байта данных. Каталог — это файл из записей u32 инод, u8 длина имени, имя. Инод 0 — корень.

**Expected:** N = размер_образа / 1338

[0, N)                        список инодов: 1 байт на инод, 0 = свободен, 1 = занят
[N + i*1337, N + (i+1)*1337)  инод i

### analysis: 2. Что видно сразу

Все каталоги удалены. Почти весь образ помечен свободным, но в unlink/rmdir и write_data освобождение — это только запись 0 в список инодов (Disk::mark), содержимое инодов, включая указатели next, остаётся на месте. Записи удалённых каталогов при этом тоже пропадают: rm -rf сначала удаляет файлы, и каждый unlink переписывает каталог без удалённой записи. Так что имя flag.png искать бесполезно, искать нужно по содержимому.

**Expected:** $ cargo build --release && mkdir mnt && ./target/release/myfs mount disk.img mnt &
$ ls mnt
README.txt  todo.txt

### analysis: 3. Восстановление

Иноды были перемешаны (myfs shuffle), поэтому цепочка файла разбросана по образу, и сигнатуру PNG с последующим чтением подряд использовать нельзя. Но указатели next при перемешивании переписаны корректно, значит достаточно: 1. перебрать все иноды и найти тот, у которого тип 1 и данные (смещение 51) начинаются с \x89PNG\r\n\x1a\n; 2. взять size со смещения 15; 3. идти по next, собирая данные (51 байт заголовка у первого инода, 5 — у остальных), и обрезать результат до size. На картинке — флаг: Н

```bash
python3 solve.py disk.img
inode 2979 (used=0): 214153 bytes -> carved_2979.png
```

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `forensics/my-own-fs/solve/WRITEUP.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/forensics/my-own-fs/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
