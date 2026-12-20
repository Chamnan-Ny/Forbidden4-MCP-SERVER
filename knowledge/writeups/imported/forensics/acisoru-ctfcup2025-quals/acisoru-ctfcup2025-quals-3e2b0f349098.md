# Начальный анализ

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-26BF25C052DBBC6D`
> Repository: acisoru/ctfcup2025-quals
> Original path: tasks/forensic/brokilon/solve/README.md
> Source: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/forensic/brokilon/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Ctfcup 2025 Quals
**Difficulty:** 

## Description

Первое что нужно понять это как получаются указатели на функции которые вызываются. Для этого используется техника поиска в уже подгруженных модулях необходимых функций по хэшам. Это довольно стандартный и популярный метод скрыть какие именно функции будут использованы и немного замедлить статический анализ. Немного преобразим функцию sub_250 которая на самом деле достаёт из нужного модуля нужную функцию и получим примерно такое. В целом можно добавить стандартные структуры Windows и всё встанет на свои места, но если вы уже видели такую технику, то это не обязательно, так как понятно, что нам надо просто забрать функции и посчитать все возможные хэши. Наши функции получения хэша от строки в

## Concept

Первое что нужно понять это как получаются указатели на функции которые вызываются. Для этого используется техника поиска в уже подгруженных модулях необходимых функций по хэшам. Это довольно стандартный и популярный метод скрыть какие именно функции будут использованы и немного замедлить статический анализ. Немного преобразим функцию sub_250 которая на самом деле достаёт из нужного модуля нужную функцию и получим примерно такое. В целом можно добавить стандартные структуры Windows и всё встанет на свои места, но если вы уже видели такую технику, то это не обязательно, так как понятно, что нам надо просто забрать функции и посчитать все возможные хэши. Наши функции получения хэша от строки в

## Objective

Reproduce the documented solution for Начальный анализ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Получение функций по хэшам
- Шифрование файлов

## Tools

ida

## Phases

### analysis: Получение функций по хэшам

Первое что нужно понять это как получаются указатели на функции которые вызываются. Для этого используется техника поиска в уже подгруженных модулях необходимых функций по хэшам. Это довольно стандартный и популярный метод скрыть какие именно функции будут использованы и немного замедлить статический анализ. Немного преобразим функцию sub_250 которая на самом деле достаёт из нужного модуля нужную функцию и получим примерно такое. В целом можно добавить стандартные структуры Windows и всё встанет

Documented artifact:
DWORD HashStringA(LPCSTR String) {
    DWORD Hash = 0xDEADBEEF;

    for (int i = 0; *String; String++, i++) {
        Hash = (Hash > 25);
        Hash ^= (Hash > 1 | (Hash & 0x55555555) > 3);
    }

    Hash ^= Hash > 7;
    Hash ^= Hash > 21);
        Hash ^= (Hash > 2 | (Hash & 0x33333333) > 1);
    }

    Hash ^= Hash > 11;
    Hash ^= Hash << 3;
    return Hash;
}

### analysis: Шифрование файлов

Анализируем код дальше и находим функцию которая шифрует файлы. Как мы видим опять используется SID для получения ключа. На этот раз от него берётся MD5. Также имя файла изменяется, это md5 от полного пути до файла. Смотрим функцию которая непосредственно шифрует блоки. Надо сделать обратную функцию для этой.

```c
void decrypt(const uint8_t* key, const uint8_t* input, uint8_t* output, size_t data_len) {
	for (size_t pos = 0; pos > 8) & 0xFF;
		
		byte ^= key[(pos + 7) % 16] ^ (pos & 0xFF);
		
		byte ^= 0xAA;
		byte = ((byte >> 3) | (byte > rot_amount) | (byte << (8 - rot_amount)));
		
		byte ^= key[pos % 16];
		
		output[pos] = byte;
	}
}
```

## Source

- Repository: `acisoru/ctfcup2025-quals`
- Path: `tasks/forensic/brokilon/solve/README.md`
- Commit: `299f6cbd94b6f094eb4c8323d306c7478fdb799a`
- URL: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/forensic/brokilon/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
