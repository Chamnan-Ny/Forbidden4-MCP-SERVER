# TinyPlatformer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BB2C22F32FCE53EF`
> Repository: hackthebox/business-ctf-2025
> Original path: reversing/TinyPlatformer/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/reversing/TinyPlatformer/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

TinyPlatformer 4th 10 24 Prepared By: clubby789 Challenge Author: Rafa10 Difficulty: Easy Classification: Official

## Concept

TinyPlatformer 4th 10 24 Prepared By: clubby789 Challenge Author: Rafa10 Difficulty: Easy Classification: Official

## Objective

Reproduce the documented solution for TinyPlatformer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PyInstaller decompilation
- Scripting and general problem solving capabilities

## Tools

python, pwntools, strings, file, uncompyle6, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
blib-dynload/_bisect.cpython-37m-x86_64-linux-gnu.so
blib-dynload/_blake2.cpython-37m-x86_64-linux-gnu.so
blib-dynload/_bz2.cpython-37m-x86_64-linux-gnu.so
blib-dynload/_codecs_cn.cpython-37m-x86_64-linux-gnu.so
blib-dynload/_codecs_hk.cpython-37m-x86_64-linux-gnu.so
blib-dynload/_codecs_iso2022.cpython-37m-x86_64-linux-gnu.so
blib-dynload/_codecs_jp.cpython-37m-x86_64-linux-gnu.so
blib-dynload/_codecs_kr.cpython-37m-x86_64-linux-gnu.so
blib-dynload/_codecs_tw.cpython-37m-x86_64-linux-gnu.so
blib-dynload/_ctypes.cpython-37m-x86_64-linux-gnu.so
...
blib-dynload/zlib.cpython-37m-x86_64-linux-gnu.so

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python pyinstxtractor.py TinyPlatformer
[+] Processing TinyPlatformer
[+] Pyinstaller version: 2.1+
[+] Python version: 3.7
[+] Length of package: 21410735 bytes
[+] Found 113 files in CArchive
[+] Beginning extraction...please standby
[+] Possible entry point: pyiboot01_bootstrap.pyc
[+] Possible entry point: pyi_rth_subprocess.pyc
[+] Possible entry point: pyi_rth_pkgutil.pyc
[+] Possible entry point: pyi_rth_inspect.pyc
[+] Possible entry point: pyi_rth_pkgres.pyc
[+] Possible entry point: asd.pyc
[!] Warning: This script is running in a different Python version than the one used to build the executable.
[!] Please run this script in Python 3.7 to prevent extraction errors during unmarshalling
[!] Skipping pyz extraction
[+] Successfully extracted pyinstaller archive: TinyPlatformer
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
$ uncompyle6 ./TinyPlatformer_extracted/main.pyc > main.py

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** # uncompyle6 version 3.9.3.dev0
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.10.17 (main, Apr 16 2025, 20:44:37) [GCC 14.2.1 20250207]
# Embedded file name: main.py
import pygame, os, sys

def resource_path(relative_path):
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

pygame.init()
WIDTH, HEIGHT = (800, 640)
PLAYER_SIZE = 40
SCROLL_AMOUNT = 520
GRAVITY = 0.8
JUMP_ACCEL = 15
MOVEMENT_SPEED = 5
PLATFORM_COLOR = (255, 0, 0)
PLAYER_COLOR = (255, 0, 255)
BACKGROUND_COLOR = (0, 0, 0)
COLLECTIBLE_SIZE = 20
FRAMERATE = 60
COLLECTIBLE_COLOR = (255, 255, 0)
SCROLL_INTERVAL = 8000
FONT = resource_path("fonts/FreeSansBold.ttf")
LEVELS = [
 [
  pygame.Rect([300, 490, 200, 20]), pygame.Rect([277, 235, 111, 20]), pygame.Rect([662, 64, 118, 20]), pygame.Rect([467, 142, 190, 20]), pygame.Rect([121, 416, 150, 20]), pygame.Rect([443, 371, 177, 20])],
 [
  pygame.Rect([325, 440, 200, 20]), pygame.Rect([363, 277, 117, 20]), pygame.Rect([530, 163, 100, 20]), pygame.Rect([62, 341, 245, 20]), pygame.Rect([277, 90, 164, 20])],
 [
  pygame.Rect([52, 314, 213, 20]), pygame.Rect([483, 75, 170,

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
secrets = [secrets[0][0] > secrets[0][2], secrets[0][1]  secrets[0][5], secrets[0][3] > secrets[0][4], secrets[0][5] > secrets[0][3],
             secrets[1][0] > secrets[1][4], secrets[1][1]  secrets[2][1], secrets[2][2]  secrets[2][3]]

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** from z3 import *
from pwn import xor

x = [Int(f'x{i}') for i in range(10)]

s = Solver()
levels = [6, 5, 4]

constraints = [
    [x[0] > x[2], x[1]  x[5], x[3] > x[4], x[5] > x[3]],
    [x[0] > x[4], x[1]  x[1], x[2]  x[3]]
]

ans = ''

for i in range(len(levels)):
    s.push()

    for j in range(levels[i]-1):
        s.add(constraints[i][j])

    s.add(And([And(x[ii] >= 0, x[ii] < levels[i]) for ii in range(10)]))
    s.add(Distinct(x[:levels[i]]))

    for v in x[levels[i]:]:
        s.add(v == 0)

    if s.check() == sat:
        m = s.model()
        ans += ''.join([str(m.evaluate(x[ii])) for ii in range(10) if ii < levels[i]])

    s.pop()
    

print(xor(b'}dvIA_\x00FV\x01A^\x01CoG\x03BD\x00]SO', ans.encode()))

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `reversing/TinyPlatformer/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/reversing/TinyPlatformer/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
