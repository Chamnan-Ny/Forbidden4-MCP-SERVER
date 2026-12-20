# light up the night

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3BBD0F707BA31442`
> Repository: BreizhCTF/breizhctf-2025
> Original path: reverse/light-up-the-night/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/light-up-the-night/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

Public breizhctf 2025 write-up for light up the night.

## Concept

Public breizhctf 2025 write-up for light up the night.

## Objective

Reproduce the documented solution for light up the night and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file, uncompyle6, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
strings game
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
...
pydoc_data)
pydoc_data.topics)
pygame)
pygame.colordict)
pygame.cursors)
pygame.fastevent)
pygame.ftfont)
pygame.macosx)
pygame.pkgdata)
pygame.sndarray)
pygame.sprite)
pygame.surfarray)
pygame.sysfont)
pygame.threads)
pygame.version)
...
pydata

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
python3 pyinstxtractor.py game
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** [+] Processing game
[+] Pyinstaller version: 2.1+
[+] Python version: 3.8
[+] Length of package: 1691119 bytes
[+] Found 11 files in CArchive
[+] Beginning extraction...please standby
[+] Possible entry point: pyiboot01_bootstrap.pyc
[+] Possible entry point: pyi_rth_pkgres.pyc
[+] Possible entry point: pyi_rth_inspect.pyc
[+] Possible entry point: pyi_rth_pkgutil.pyc
[+] Possible entry point: game.pyc
[!] Warning: This script is running in a different Python version than the one used to build the executable.
[!] Please run this script in Python 3.8 to prevent extraction errors during unmarshalling
[!] Skipping pyz extraction
[+] Successfully extracted pyinstaller archive: game

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
decompyle3 game_extracted/game.pyc > game.py
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** # decompyle3 version 3.9.2
# Python bytecode version base 3.8.0 (3413)
# Decompiled from: Python 3.12.3 (main, Jan 17 2025, 18:03:48) [GCC 13.3.0]
# Embedded file name: game.py
import pygame, hashlib
from Crypto.Cipher import AES
pygame.init()
GRID_SIZE = 19
CELL_SIZE = 40
WIDTH = GRID_SIZE * CELL_SIZE
HEIGHT = GRID_SIZE * CELL_SIZE
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
colors = {'wall':BLACK, 
 'path':(92, 91, 91)}
maze = [
 [0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],
 [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
 [0,1,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0],
 [0,1,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0],
 [0,1,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0],
 [0,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,1,0],
 [0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0],
 [0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0],
 [0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0],
 [0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,0],
 [0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0],
 [0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0],
 [0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0],
 [0,1,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
 [0,1,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0],
 [0,1,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0],
 [0,1,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0],
 [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `reverse/light-up-the-night/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/light-up-the-night/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
