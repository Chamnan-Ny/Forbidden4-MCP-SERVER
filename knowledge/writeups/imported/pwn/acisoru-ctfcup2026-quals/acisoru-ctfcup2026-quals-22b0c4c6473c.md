# TARTAROS — writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-331F7019892FD802`
> Repository: acisoru/ctfcup2026-quals
> Original path: pwn/tartaros/solve/WRITEUP.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/pwn/tartaros/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

0x90 байт, paged lookaside, размерный класс 0xA0: Pool tag в текущей сборке генерируется per-boot, поэтому искать объект по 'TART' в дампе пула нельзя.

## Concept

0x90 байт, paged lookaside, размерный класс 0xA0: Pool tag в текущей сборке генерируется per-boot, поэтому искать объект по 'TART' в дампе пула нельзя.

## Objective

Reproduce the documented solution for TARTAROS — writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0. Кратко
- 1. Артефакты и target
- 2.1 IOCTL
- 2.2 State machine

## Tools

file

## Phases

### analysis: 0. Кратко

В драйвере есть два связанных бага: 1. BIND_VIEW отдаёт Count (до 0xC0) байт из 0x30-байтного inline-буфера TASK. Это relative OOB read за пределы 0x90-байтного объекта в соседний paged-pool чанк. 2. RETYPE + COMMIT — type confusion: Type меняется на LARGE, union не переинициализируется, COMMIT трактует байты, записанные BIND, как {Offset, Length, Data} и делает одну qword-запись relative или absolute. Из этого строится цепочка: На стенде с restricted-токеном (custom SID, только SeChangeNotifyPr

Documented artifact:
BIND OOB read  ->  найти соседний _WNF_STATE_DATA
relative write ->  раздуть AllocatedSize/DataSize до 0x1000
NtQueryWnfStateData -> relative pool read
relative read  ->  _WNF_SUBSCRIPTION.Process = наш _EPROCESS
                 + pipe attribute = arbitrary kernel read
ActiveProcessLinks -> System (PID 4) -> System token
absolute COMMIT    -> записать System token в EPROCESS.Token
                   -> SYSTEM, флаг, SYSTEM-shell

### analysis: 1. Артефакты и target

Игроку/стенду: Авторские файлы: Устройство: \\.\Tartaros, SDDL D:(A;;GA;;;WD)(A;;GA;;;AC) — открывается из low-IL/AppContainer.

Documented artifact:
exploit/exploit.c            исходник эксплойта
include/tartaros_api.h       ABI драйвера
include/offsets_26100.h      оффсеты из PDB 26100.9711
tools/ntoffsets.py           PDB -> offsets header
docs/HIDDEN-VIEW.md          описание hidden-ветки
docs/DRIVER-HARDENING.md     что усложнено в драйвере

**Expected:** tartaros.sys                 уязвимый драйвер
ntoskrnl.exe                 целевой 26100.9711 (для оффсетов)
exploit_26100.exe            reference exploit (26100)

### analysis: 2.1 IOCTL

Диспетчер не сравнивает код напрямую: он считает хэш и ищет его в таблице. В текущей сборке: Таблица g_Dispatch при DriverEntry ксорится per-boot ключом (g_DispatchKey), поэтому в бинаре лежат не готовые хэши, а encoded qword-ы. Логические IOCTL-коды: Для реверса: IRP_MJ_DEVICE_CONTROL → TarDeviceControl → TarDispatch; дальше ищем init-цикл, который ксорит таблицу, и декодируем handler-ы.

Documented artifact:
hash = byteswap(ROTL(code ^ 0xA5A5A5A5, 13) ^ ROTR(code, 7)) ^ 0x51ED270B

### analysis: 2.2 State machine

На каждый FILE_OBJECT — контекст: CREATE/RESET — бесплатны; BIND требует ARMED; RETYPE требует PRIMED; COMMIT требует RETYPED; неверный переход — TarViolation: TASK освобождается, состояние IDLE, минус один выстрел; бюджет — 8 выстрелов на handle; COMMIT тоже тратит выстрел. State в контексте хранится как real_state ^ StateKey (per-handle); TARAROS_SIMPLE_OUT.State возвращает уже логическое значение.

Documented artifact:
IDLE -> ARMED -> PRIMED -> RETYPED -> COMMIT/IDLE

### analysis: 2.3 TASK

0x90 байт, paged lookaside, размерный класс 0xA0: Pool tag в текущей сборке генерируется per-boot, поэтому искать объект по 'TART' в дампе пула нельзя.

Documented artifact:
+0x00  ULONG   Cookie       per-boot secret ^ address
+0x04  USHORT  Type         logical kind; в памяти encoded per-boot
+0x06  USHORT  Count        размер view, 0..0xC0
+0x08  union   u            inline[0x30] / large descriptor
+0x38  UCHAR   Tail[0x58]   metadata tail (в Tail[0] лежит view seed)

### analysis: 3. Баг A — BIND_VIEW OOB read

BIND принимает TARTAROS_BIND_IN: Драйвер копирует Data в TASK->u.Inline, ставит Type=SMALL, Count=user и отдаёт Count байт обратно. Источник — inline-буфер 0x30, но Count разрешён до 0xC0, а TASK — 0x90. Фактически copy идёт inline (0x30) + Tail (0x58) + сосед (0x38). Выход TARTAROS_BIND_OUT: Layout Bytes: Cookie (TASK+0x00) не попадает в утечку, поэтому её нельзя случайно испортить этим чтением. В Bytes[0x88] виден заголовок следующего чанка (например, _WNF_STATE_DATA), а в Tail[0] — view seed

Documented artifact:
+0x00  LONG  Status
+0x04  ULONG Length
+0x08  UCHAR Bytes[0xC0]     ; Bytes[0] = TASK+0x08

**Expected:** +0x00  ULONG Count         0..0xC0
+0x04  UCHAR Data[0x30]
...
[0x00..0x2F]  inline
[0x30..0x87]  Tail
[0x88..]      соседний pool-чанк (0xA0 block)

### analysis: Grooming

Цель — положить сразу за TASK _WNF_STATE_DATA: 1. NtCreateWnfStateName + NtUpdateWnfStateData создаёт state data длиной 0x80 с магией TARWNF01 + индекс. 2. TASK и state data — оба в paged pool размерного класса 0xA0. 3. Эксплойт делает interleave: CREATE TASK, затем WNF state data, затем BIND Count=0xC0 и сканирует утечку на TARWNF01. 4. Если сосед не тот — новые TASK/state data; есть retry (до 3 попыток), drain для исчерпания lookaside и --spray-holes. _WNF_STATE_DATA: В утечке DataSize и Alloc

Documented artifact:
+0x00  Header
+0x04  AllocatedSize
+0x08  DataSize
+0x0C  ChangeStamp
+0x10  Data          <- здесь лежит TARWNF01 + index

### analysis: 4. Баг B — RETYPE/COMMIT type confusion

BIND пишет 0x30 байт в union. RETYPE меняет Type на LARGE, но не переинициализирует union. COMMIT читает: и делает одну запись length=8: relative: Offset — небольшое смещение от TASK, Offset >= 0x90, Offset <= Count, Offset+8 <= Count; цель TASK+Offset; absolute: Offset — kernel VA (верхние 16 бит ненулевые), проверка MmIsAddressValid; цель — Offset. RETYPE дополнительно кладёт descriptor tag в u.Large.Reserved; COMMIT его проверяет, но это не мешает type confusion: tag считается по тем же Offse

**Expected:** u.Large.Offset  (+0x00)
u.Large.Length  (+0x08)
u.Large.Data    (+0x10)

### analysis: 5.2 Стадия 2: relative write → relative read

Нужно раздуть AllocatedSize и DataSize соседнего _WNF_STATE_DATA до 0x1000. Оба dword-а лежат рядом, поэтому одна unaligned qword-запись покрывает их: В типовом layoute CommitOffset = 0xA4, значение 0x0000100000001000 (DataSize=0x1000, AllocatedSize=0x1000). Для этого: После этого NtQueryWnfStateData считает, что данных 0x1000, и копирует 0x1000 байт из _WNF_STATE_DATA+0x10 — relative pool read.

Documented artifact:
old = *(u64 *)(leak + base);           // base = min(DataSizeOff, AllocSizeOff)
new = PatchDword(PatchDword(old, ...), ..., 0x1000);
CommitOffset = base + 0x08;             // TASK union starts at TASK+0x08

### analysis: 5.2 Стадия 2: relative write → relative read (command 2)

Нужно раздуть AllocatedSize и DataSize соседнего _WNF_STATE_DATA до 0x1000. Оба dword-а лежат рядом, поэтому одна unaligned qword-запись покрывает их: В типовом layoute CommitOffset = 0xA4, значение 0x0000100000001000 (DataSize=0x1000, AllocatedSize=0x1000). Для этого: После этого NtQueryWnfStateData считает, что данных 0x1000, и копирует 0x1000 байт из _WNF_STATE_DATA+0x10 — relative pool read.

Documented artifact:
BIND Count=0xC0 Data={Offset=0xA4, Length=8, Data=0x0000100000001000}
RETYPE
COMMIT

### analysis: 5.3 Стадия 3: subscription → EPROCESS без KASLR

NtSubscribeWnfStateChange создаёт _WNF_SUBSCRIPTION (0x88, тот же класс 0xA0). Подписки/pipe attributes грумятся так, чтобы попасть в окно relative read. _WNF_SUBSCRIPTION: Эксплойт перебирает окно, ищет Header, сверяет SubscriptionId с возвращённым NtSubscribeWnfStateChange, затем читает Process и проверяет EPROCESS.UniqueProcessId == GetCurrentProcessId(). Это даёт свой EPROCESS без знания базы ntoskrnl. Далее — обход ActiveProcessLinks: Читаем System EPROCESS->Token (+0x248).

Documented artifact:
+0x00  Header (0x00880905)
+0x10  SubscriptionId
+0x28  Process          <- наш _EPROCESS
+0x30  NameInstance
+0x38  StateName

### analysis: 5.3 Стадия 3: subscription → EPROCESS без KASLR (command 2)

NtSubscribeWnfStateChange создаёт _WNF_SUBSCRIPTION (0x88, тот же класс 0xA0). Подписки/pipe attributes грумятся так, чтобы попасть в окно relative read. _WNF_SUBSCRIPTION: Эксплойт перебирает окно, ищет Header, сверяет SubscriptionId с возвращённым NtSubscribeWnfStateChange, затем читает Process и проверяет EPROCESS.UniqueProcessId == GetCurrentProcessId(). Это даёт свой EPROCESS без знания базы ntoskrnl. Далее — обход ActiveProcessLinks: Читаем System EPROCESS->Token (+0x248).

Documented artifact:
link = eproc + OFF_EPROCESS_ACTIVEPROCESSLINKS;  // +0x1d8
next = *(u64 *)link;                              // Flink
candidate = next - 0x1d8;
pid = *(u32 *)(candidate + 0x1d0);                // UniqueProcessId
if (pid == 4) systemEproc = candidate;

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `pwn/tartaros/solve/WRITEUP.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/pwn/tartaros/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
