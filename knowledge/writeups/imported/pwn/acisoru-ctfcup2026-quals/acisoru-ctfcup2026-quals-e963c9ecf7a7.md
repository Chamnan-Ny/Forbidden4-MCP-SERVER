# filter | pwn, beginner

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E94A03CC50686217`
> Repository: acisoru/ctfcup2026-quals
> Original path: pwn/filter/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/pwn/filter/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Optimus Prime reporting for duty. Мы больше не пишем фаерволы руками. Наш новый shellcode-фаервол — это маленький трансформер: он прочитал все эксплойты в интернете и сам решает, какой код безопасно запускать. Если модель считает твой шелл-код безвредным — сервис его выполнит. Модель ещё ни разу не ошибалась. Наверное.

## Concept

Optimus Prime reporting for duty. Мы больше не пишем фаерволы руками. Наш новый shellcode-фаервол — это маленький трансформер: он прочитал все эксплойты в интернете и сам решает, какой код безопасно запускать. Если модель считает твой шелл-код безвредным — сервис его выполнит. Модель ещё ни разу не ошибалась. Наверное.

## Objective

Reproduce the documented solution for filter | pwn, beginner and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Идея
- Решение

## Tools

python, docker

## Phases

### analysis: Идея

Классический shellcode-таск с «нейросетевым» фильтром. Сервис принимает шелл-код и прогоняет его через крошечный байтовый трансформер-классификатор; если модель считает код безопасным, он исполняется из RWX-буфера. Протокол: Трансформер обучен (а точнее — аналитически сконструирован) детектировать байтовые биграммы, которыми на x86-64 входят в ядро: Любой шелл-код, содержащий такую биграмму буквально, получает score +20 и отклоняется. Другого способа сделать системный вызов на x86-64 нет, поэтом

**Expected:** [4 байта длины little-endian][шелл-код]     # длина <= 0x1000

### analysis: Решение

Задуманное решение — self-modifying shellcode, который нигде не содержит байты 0f 05 буквально: 1. кладём в поток два безобидных байта 90 90 (nop; nop); 2. в рантайме двумя отдельными записями пишем поверх них 0f и затем 05, так что 0f и 05 нигде в отправленном коде не стоят рядом; 3. проваливаемся исполнением в эти байты, которые теперь декодируются как syscall. Статически модель видит там только 90 90, ставит score -10 и исполняет код. Собранный пейлоад (42 байта) не содержит ни 0f 05, ни cd 8

```bash
python3 solve/exploit.py  
# [+] looks harmless to me. Executing...
# uid=...
# ctfcup{...}
```

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `pwn/filter/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/pwn/filter/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
