# TLV — Сигнал из бункера

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-038A97DD15F558CE`
> Repository: acisoru/NSK-CTF-2026
> Original path: ppc/tlv/src/README.md
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/ppc/tlv/src/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

Сигнал из бункера Лаборатории X снова активен. После последнего выброса энергии связь с нижними уровнями пропала, и теперь из резервного канала приходят только обрывки телеметрии. Операторы успели выгрузить журналы до нового скачка поля: в них несколько TLV-потоков, записанных в hex. По этим данным нужно восстановить контрольный индекс. Если расчёт верный, контур откроет служебный доступ; если нет, цикл синхронизации уйдёт в блокировку.

## Concept

Сигнал из бункера Лаборатории X снова активен. После последнего выброса энергии связь с нижними уровнями пропала, и теперь из резервного канала приходят только обрывки телеметрии. Операторы успели выгрузить журналы до нового скачка поля: в них несколько TLV-потоков, записанных в hex. По этим данным нужно восстановить контрольный индекс. Если расчёт верный, контур откроет служебный доступ; если нет, цикл синхронизации уйдёт в блокировку.

## Objective

Reproduce the documented solution for TLV — Сигнал из бункера and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** TYPE (1) | LENGTH (1) | XOR_KEY (1) | ENCODED_PAYLOAD (LENGTH)

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python server.py
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
python solve_client.py
```

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `ppc/tlv/src/README.md`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/ppc/tlv/src/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
