# CTFCup 2026 — Puzzle (Forensics + Reverse) — полный разбор

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EF71E38FB7068F1F`
> Repository: acisoru/ctfcup2026-quals
> Original path: forensics/puzzle/WRITEUP.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/forensics/puzzle/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Дан единственный файл: Сюжет восстанавливается из дампа: на машине пользователя anon лежал flag.png, который «прогонялся» через набор из пяти программ (broker.exe + cl0..cl3.exe), после чего PowerShell-скрипт затирал файл случайными байтами, удалял его и вызывал purge.exe, чтобы вычистить standby-страницы файлового кэша. То есть на диске (и в кэше) файла уже нет. Но: 1. Сами бинарники и скрипты остались в памяти (как FILE-объекты / DataSectionObject). 2. Клиенты читают файл (открывают его только на чтение — GENERIC_READ) и каждый раунд отправляют по IPC сообщение DATX, внутри которого лежит преобразованный чанк файла + CRC32 исходного (непреобразованного) чанка. 3. Эти DATX-сообщения остаютс

## Concept

Дан единственный файл: Сюжет восстанавливается из дампа: на машине пользователя anon лежал flag.png, который «прогонялся» через набор из пяти программ (broker.exe + cl0..cl3.exe), после чего PowerShell-скрипт затирал файл случайными байтами, удалял его и вызывал purge.exe, чтобы вычистить standby-страницы файлового кэша. То есть на диске (и в кэше) файла уже нет. Но: 1. Сами бинарники и скрипты остались в памяти (как FILE-объекты / DataSectionObject). 2. Клиенты читают файл (открывают его только на чтение — GENERIC_READ) и каждый раунд отправляют по IPC сообщение DATX, внутри которого лежит преобразованный чанк файла + CRC32 исходного (непреобразованного) чанка. 3. Эти DATX-сообщения остаютс

## Objective

Reproduce the documented solution for CTFCup 2026 — Puzzle (Forensics + Reverse) — полный разбор and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0. Что дано и в чём суть таска
- 1. Инструменты
- 2. Первичный триаж дампа
- 2. Первичный триаж дампа (command 2)

## Tools

python, objdump, strings, file, volatility, ida

## Phases

### analysis: 0. Что дано и в чём суть таска

Дан единственный файл: Сюжет восстанавливается из дампа: на машине пользователя anon лежал flag.png, который «прогонялся» через набор из пяти программ (broker.exe + cl0..cl3.exe), после чего PowerShell-скрипт затирал файл случайными байтами, удалял его и вызывал purge.exe, чтобы вычистить standby-страницы файлового кэша. То есть на диске (и в кэше) файла уже нет. Но: 1. Сами бинарники и скрипты остались в памяти (как FILE-объекты / DataSectionObject). 2. Клиенты читают файл (открывают его только

Documented artifact:
.vmem
  └─ Volatility3: info/pslist/pstree/cmdline
       └─ filescan → FILE-объекты vm-run\vm-run\*
            └─ dumpfiles --virtaddr → orchestrate.ps1, RUN.ps1, broker.exe, cl0..cl3.exe, purge.exe
                 └─ IDA Pro / objdump: реверс протокола CTRL/DATX и 4-х преобразований
                      └─ grep физической памяти по 'CTLX' / 'DATX'
                           └─ расшифровка чанков (4 алгоритма) + проверка CRC32
                                └─ склейка flag.png → zbarimg → флаг

**Expected:** Puzzle_CTFCUP-Snapshot7.vmem   2 GiB   (снимок оперативной памяти Windows, VMware .vmem)

### analysis: 1. Инструменты

Все команды ниже выполняются из /root/dev/ctfcup-2026/puzzle/.

```bash
mkdir -p work bin out artifacts
VOL=~/tools/volatility3/vol.py
DUMP=Puzzle_CTFCUP-Snapshot7.vmem
```

### analysis: 2. Первичный триаж дампа

Volatility предупреждает, что рядом нет .vmss/.vmsn (это нормально для «плоского» .vmem — фреймворк сам строит трансляцию): Список процессов и дерево: Самое интересное — хвост дерева: explorer.exe → powershell.exe → broker/cl*/purge. windows.pslist даёт таймлайн (это важно — снимок сделан через ~3 секунды после завершения всей цепочки): Все процессы уже завершены (0 потоков), поэтому windows.memmap --pid --dump для них бесполезен: VAD/таблицы страниц освобождены и memmap отдаёт мусор другого про

```bash
python3 $VOL -f $DUMP windows.info
```

### analysis: 2. Первичный триаж дампа (command 2)

Volatility предупреждает, что рядом нет .vmss/.vmsn (это нормально для «плоского» .vmem — фреймворк сам строит трансляцию): Список процессов и дерево: Самое интересное — хвост дерева: explorer.exe → powershell.exe → broker/cl*/purge. windows.pslist даёт таймлайн (это важно — снимок сделан через ~3 секунды после завершения всей цепочки): Все процессы уже завершены (0 потоков), поэтому windows.memmap --pid --dump для них бесполезен: VAD/таблицы страниц освобождены и memmap отдаёт мусор другого про

Documented artifact:
Kernel Base   0xf80703216000
DTB           0x1a4000
Is64Bit       True
Major/Minor   15.19041          # Windows 10 20H1 / build 19041
SystemTime    2026-10-24 22:37:45+00:00
NtSystemRoot  C:\Windows

### analysis: 2. Первичный триаж дампа (command 3)

Volatility предупреждает, что рядом нет .vmss/.vmsn (это нормально для «плоского» .vmem — фреймворк сам строит трансляцию): Список процессов и дерево: Самое интересное — хвост дерева: explorer.exe → powershell.exe → broker/cl*/purge. windows.pslist даёт таймлайн (это важно — снимок сделан через ~3 секунды после завершения всей цепочки): Все процессы уже завершены (0 потоков), поэтому windows.memmap --pid --dump для них бесполезен: VAD/таблицы страниц освобождены и memmap отдаёт мусор другого про

```bash
python3 $VOL -f $DUMP windows.pstree  > work/pstree.txt
python3 $VOL -f $DUMP windows.cmdline > work/cmdline.txt
```

### analysis: 3. Почему `strings`/`grep` по «CTFCUP» и PNG-сигнатуре не сработал

Первые проверки по всему дампу: Почему: флаг — это не текст, а QR-код внутри PNG (поэтому «ctfcup» в памяти нет); исходный PNG на диске был затёрт RNGCryptoServiceProvider-мусором и удалён; purge.exe вычистил standby-страницы (файловый кэш), так что даже сигнатуры файла не осталось; единственные копии содержимого файла в RAM — это DATX-сообщения, где данные зашифрованы (XOR/ROT/xorshift/RC4). Что всё-таки находится «руками» — исходники скриптов (они хранятся в памяти как обычный текст): Например

```bash
grep -aob "CTFCUP" Puzzle_CTFCUP-Snapshot7.vmem | head      # пусто
grep -aobP "\x89PNG\r\n\x1a\n" Puzzle_CTFCUP-Snapshot7.vmem # пусто
```

### analysis: 3. Почему `strings`/`grep` по «CTFCUP» и PNG-сигнатуре не сработал (command 2)

Первые проверки по всему дампу: Почему: флаг — это не текст, а QR-код внутри PNG (поэтому «ctfcup» в памяти нет); исходный PNG на диске был затёрт RNGCryptoServiceProvider-мусором и удалён; purge.exe вычистил standby-страницы (файловый кэш), так что даже сигнатуры файла не осталось; единственные копии содержимого файла в RAM — это DATX-сообщения, где данные зашифрованы (XOR/ROT/xorshift/RC4). Что всё-таки находится «руками» — исходники скриптов (они хранятся в памяти как обычный текст): Например

```bash
grep -aob "vm-run\|orchestrate.ps1\|\[1/6\]" Puzzle_CTFCUP-Snapshot7.vmem | head
```

### recon: 4. Извлечение файлов из памяти (filescan + dumpfiles)

windows.filescan выдаёт адреса _FILE_OBJECT вместе с путями: Дампим каждый объект (--pid для завершённых процессов не работает, --virtaddr — работает): Получаем: RUN.ps1 из dumpfiles пришёл нулевым, но его текст был виден в сыром дампе рядом с flag.png, так что содержимое восстановлено.

```bash
python3 $VOL -f $DUMP windows.filescan > work/filescan.txt
grep -i "vm-run" work/filescan.txt
```

### recon: 4. Извлечение файлов из памяти (filescan + dumpfiles) (command 2)

windows.filescan выдаёт адреса _FILE_OBJECT вместе с путями: Дампим каждый объект (--pid для завершённых процессов не работает, --virtaddr — работает): Получаем: RUN.ps1 из dumpfiles пришёл нулевым, но его текст был виден в сыром дампе рядом с flag.png, так что содержимое восстановлено.

Documented artifact:
0x8004920d4b10  \Users\anon\Desktop\vm-run\vm-run\cl1.exe
0x8004923373e0  \Users\anon\Desktop\vm-run\vm-run\cl0.exe
0x800492337a20  \Users\anon\Desktop\vm-run\vm-run\broker.exe
0x8004924281b0  \Users\anon\Desktop\vm-run\vm-run\purge.exe
0x800492432d90  \Users\anon\Desktop\vm-run\vm-run\RUN.ps1
0x800492434690  \Users\anon\Desktop\vm-run\vm-run\orchestrate.ps1
0x800492437a20  \Users\anon\Desktop\vm-run\vm-run\cl3.exe
0x800492438ce0  \Users\anon\Desktop\vm-run\vm-run\cl2.exe
0x800492438e70  \Users\anon\Desktop\vm-run\vm-run\cl1.exe

### recon: 4. Извлечение файлов из памяти (filescan + dumpfiles) (command 3)

windows.filescan выдаёт адреса _FILE_OBJECT вместе с путями: Дампим каждый объект (--pid для завершённых процессов не работает, --virtaddr — работает): Получаем: RUN.ps1 из dumpfiles пришёл нулевым, но его текст был виден в сыром дампе рядом с flag.png, так что содержимое восстановлено.

```bash
mkdir -p work/files
for a in 0x8004920d4b10 0x8004923373e0 0x800492337a20 0x8004924281b0 \
         0x800492432d90 0x800492434690 0x800492437a20 0x800492438ce0 0x800492438e70; do
  python3 $VOL -f $DUMP -o work/files windows.dumpfiles --virtaddr $a
done
ls -la work/files
```

### analysis: 4.1. Что делает `orchestrate.ps1`

Ключевые фрагменты: RUN.ps1 (восстановлен из сырого дампа) — обёртка, которая запускает всё с -Rounds 8: А фактические аргументы broker.exe видны прямо в памяти (блок параметров процесса, смещение ~1623749000): Итого: 8 раундов, 4 клиента, -wirelog не использовался.

```bash
param([int]$Rounds = 8)
$kit  = $PSScriptRoot
$flag = Join-Path $kit 'flag.png'
if (-not (Test-Path -LiteralPath $flag)) {
    throw "flag.png not found here (after a previous final run it is deleted - re-extract the kit)"
}
& (Join-Path $kit 'orchestrate.ps1') -ImageFile $flag -BinDir $kit -Rounds $Rounds
```

**Expected:** param(
    [string]$ImageFile = '',
    [string]$BinDir  = '',
    [int]$Rounds     = 4,
    ...
)
...
$brokerArgs = @("`"$ImageFile`"", '--rounds', "$Rounds")
...
Write-Host "[1/6] starting broker ..."
$bp = Start-OurProcess $broker $brokerArgs
Write-Host "[2/6] starting cl0..cl3 ..."
foreach ($n in 0..3) { $clients += Start-OurProcess (Join-Path $BinDir "cl$n.exe") @("`"$ImageFile`"") }
...
if (-not $KeepImage) {
    Write-Host "[5/6] securely deleting $ImageFile ..."
    $len = (Get-Item -LiteralPath $ImageFile).Length
    $rng = [System.Security.Cryptography.RNGCryptoServiceProvider]::new()
    $fs = [System.IO.File]::Open($ImageFile, [System.IO.FileMode]::Open,
                                 [System.IO.FileAccess]::ReadWrite, [System.IO.FileShare]::None)
    ... $fs.Write($buf, 0, [int]$n) ...     # затирание случайными байтами
    Remove-Item -LiteralPath $ImageFile -Force
}
if (-not $SkipPurge) {
    Write-Host "[6/6] purging standby list ..."
    $pp = Start-Process -FilePath
...
"C:\Users\anon\Desktop\vm-run\vm-run\broker.exe" "...\flag.png" --rounds 8

### analysis: 5. Реверс `broker.exe` (IDA Pro)

Открываем в IDA (MCP): start → sub_7FF7A8153A20 → sub_7FF7A81515B0 — это main (0x7FF7A81515B0).

**Expected:** ida_mcp_open_idb(path=".../bin/broker.exe", auto_analyse=true)

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `forensics/puzzle/WRITEUP.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/forensics/puzzle/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
