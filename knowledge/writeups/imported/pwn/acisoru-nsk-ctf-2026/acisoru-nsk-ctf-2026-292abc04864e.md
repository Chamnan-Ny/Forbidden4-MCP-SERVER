# ALICE :: Control Loop Zero solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9FD668089DCF5143`
> Repository: acisoru/NSK-CTF-2026
> Original path: admin/control-loop-zero/solve/solution.md
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/admin/control-loop-zero/solve/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

Игрок попадает не на SSH-бастион, а в консоль оператора. Ключевые компоненты: reconcilerd — root daemon на unix socket /run/control-loop-zero/reconciler.sock reconcilerctl — пользовательская CLI guardian — root-only daemon на unix socket /run/control-loop-zero/guardian.sock seal-helper — root helper, который вызывается daemon’ом только после корректной reconcile-цепочки Флаг хранится root-only и выдаётся только через guardianctl, который может использовать unix socket guardian’а только от root.

## Concept

Игрок попадает не на SSH-бастион, а в консоль оператора. Ключевые компоненты: reconcilerd — root daemon на unix socket /run/control-loop-zero/reconciler.sock reconcilerctl — пользовательская CLI guardian — root-only daemon на unix socket /run/control-loop-zero/guardian.sock seal-helper — root helper, который вызывается daemon’ом только после корректной reconcile-цепочки Флаг хранится root-only и выдаётся только через guardianctl, который может использовать unix socket guardian’а только от root.

## Objective

Reproduce the documented solution for ALICE :: Control Loop Zero solve and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Intended path
- Intended path (command 2)
- Intended path (command 3)

## Tools

file

## Phases

### analysis: Intended path

1. Посмотреть журнал и понять цепочку replay debt: 2. В правильном порядке закрыть debt: 3. Авторизовать правильную эпоху: 4. Собрать злонамеренный bundle. Формат helper’а: magic RCB1 u32 count entry type: 1 dir 2 symlink 3 file Для symlink entry: u16 name_len name u16 target_len target Для file entry: u16 name_len name u32 data_len data Bug: helper создаёт symlink, а затем file entry с тем же именем открывает обычным open() и следует по symlink. Это позволяет сделать произвольную root file writ

```bash
reconcilerctl status
reconcilerctl journal
ls /srv/control-loop-zero/archive/replays
```

**Expected:** operator ALL=(root) NOPASSWD: ALL

### analysis: Intended path (command 2)

1. Посмотреть журнал и понять цепочку replay debt: 2. В правильном порядке закрыть debt: 3. Авторизовать правильную эпоху: 4. Собрать злонамеренный bundle. Формат helper’а: magic RCB1 u32 count entry type: 1 dir 2 symlink 3 file Для symlink entry: u16 name_len name u16 target_len target Для file entry: u16 name_len name u32 data_len data Bug: helper создаёт symlink, а затем file entry с тем же именем открывает обычным open() и следует по symlink. Это позволяет сделать произвольную root file writ

```bash
reconcilerctl replay /srv/control-loop-zero/archive/replays/E2191-A.rpl
reconcilerctl replay /srv/control-loop-zero/archive/replays/E2191-C.rpl
reconcilerctl replay /srv/control-loop-zero/archive/replays/E2191-B.rpl
```

**Expected:** operator ALL=(root) NOPASSWD: ALL

### analysis: Intended path (command 3)

1. Посмотреть журнал и понять цепочку replay debt: 2. В правильном порядке закрыть debt: 3. Авторизовать правильную эпоху: 4. Собрать злонамеренный bundle. Формат helper’а: magic RCB1 u32 count entry type: 1 dir 2 symlink 3 file Для symlink entry: u16 name_len name u16 target_len target Для file entry: u16 name_len name u32 data_len data Bug: helper создаёт symlink, а затем file entry с тем же именем открывает обычным open() и следует по symlink. Это позволяет сделать произвольную root file writ

```bash
reconcilerctl authorize 2191 ghost-anchor
```

**Expected:** operator ALL=(root) NOPASSWD: ALL

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `admin/control-loop-zero/solve/solution.md`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/admin/control-loop-zero/solve/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
