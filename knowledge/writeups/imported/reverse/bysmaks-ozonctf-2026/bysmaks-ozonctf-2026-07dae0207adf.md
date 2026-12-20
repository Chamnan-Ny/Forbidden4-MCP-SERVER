# CleanSweep | easy | reverse

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14F4977C790724F1`
> Repository: bysmaks/OzonCTF-2026
> Original path: reverse/CleanSweep/README.md
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/CleanSweep/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

Гоша нашел на неизвестной планете полезную утилиту для очистки мусора на компьютере. Неужели инопланетная программа просто очищает мусор? Стоит проверить.

## Concept

Гоша нашел на неизвестной планете полезную утилиту для очистки мусора на компьютере. Неужели инопланетная программа просто очищает мусор? Стоит проверить.

## Objective

Reproduce the documented solution for CleanSweep | easy | reverse and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Смотрим на базовое поведение
- 3. Вытаскиваем `clean-sweep.bin
- 4. Трассируем внутренний бинарь
- 5. Восстанавливаем нужную структуру

## Tools

python, strace

## Phases

### analysis: 1. Смотрим на базовое поведение

Запускаем бинарь: Получаем обычное поведение клинера: Если положить в папку одинаковые файлы, программа действительно умеет находить и удалять дубликаты

```bash
chmod +x clean-sweep
./clean-sweep --dry-run
```

**Expected:** CleanSweep 1.3.2
[scan] root: /path/to/current/folder
[scan] duplicates not found

### analysis: 3. Вытаскиваем `clean-sweep.bin`

Один из удобных вариантов: параллельно с запуском бинаря следить за временной директорией и скопировать оттуда .bin файл. Например, вот так: После этого у нас появляется файл вида:

**Expected:** import pathlib
import shutil
import subprocess
import tempfile
import time

binary = pathlib.Path("./clean-sweep").resolve()
out_dir = pathlib.Path("captured-onefile")
if out_dir.exists():
    shutil.rmtree(out_dir)
out_dir.mkdir()

workdir = pathlib.Path(tempfile.mkdtemp(prefix="cleansweep-outer-"))
proc = subprocess.Popen(
    [str(binary), "--dry-run"],
    cwd=workdir,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
)

captured = None
deadline = time.time() + 15
tmp_root = pathlib.Path(tempfile.gettempdir())

while time.time() < deadline and proc.poll() is None:
    for onefile_dir in tmp_root.rglob("onefile_*"):
        candidate = onefile_dir / "clean-sweep.bin"
        if candidate.exists():
            dst = out_dir / onefile_dir.name
            if not dst.exists():
                shutil.copytree(onefile_dir, dst)
            captured = dst / "clean-sweep.bin"
            break
    if captured:
        break
    time.sleep(0.02)

proc.communicate(timeou
...
captured-onefile/onefile_.../clean-sweep.bin

### analysis: 4. Трассируем внутренний бинарь

Теперь запускаем уже clean-sweep.bin в пустой директории под strace_macos: В выводе много шума, но есть попытки чтения каких-то подозрительных файлов прямо в текущей директории: Из трейса становится понятно, что логика может зависеть от наличия этих файлов Далее можно пойти реверсить бинарь в IDA, и там понять, что не все их этих файлов нужны, и достаточно только наличия нескольких файлов. Но мы можем создать сразу все которые упоминаются в логе и попробовать запустить исходную программу

```bash
cd "$(mktemp -d)"
/usr/bin/python3 -m strace_macos /absolute/path/to/clean-sweep.bin --dry-run
```

**Expected:** Library/Application Support/CleanSweep/.index
Library/Logs/CleanSweep/audit.log
Users/Shared/.caches/.dupmap
private/var/tmp/.scrub/session.dat
...

### analysis: 5. Восстанавливаем нужную структуру

Создаем каталоги и пустые файлы:

```bash
mkdir -p "Library/Application Support/CleanSweep"
mkdir -p "Library/Logs/CleanSweep"
mkdir -p "Users/Shared/.caches"
mkdir -p "private/var/tmp/.scrub"
...

touch "Library/Application Support/CleanSweep/.index"
touch "Library/Logs/CleanSweep/audit.log"
touch "Users/Shared/.caches/.dupmap"
touch "private/var/tmp/.scrub/session.dat"
...
```

### analysis: 6. Повторный запуск

Теперь снова запускаем бинарь в этой же директории: И получаем: Исходники программы находятся в solve/source.py

```bash
./clean-sweep --dry-run
```

**Expected:** CleanSweep 1.3.2
[scan] root: ...
[maintenance:........] integrity profile loaded
<REDACTED_FLAG>
[scan] duplicates not found

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `reverse/CleanSweep/README.md`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/CleanSweep/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
