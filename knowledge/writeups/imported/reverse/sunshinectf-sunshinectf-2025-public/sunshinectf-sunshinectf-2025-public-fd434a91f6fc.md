# Numbers Game

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49ABA9400586787D`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: RE/NumbersGame/README.md
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/NumbersGame/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

Docker and pwnmake are required to run the challenge as intended, but you can live without. Compiling the challenge from main.c using gcc and running the exe from that should work fine. Build and run challenge then connect to it: Writeup: Solver:

## Concept

Docker and pwnmake are required to run the challenge as intended, but you can live without. Compiling the challenge from main.c using gcc and running the exe from that should work fine. Build and run challenge then connect to it: Writeup: Solver:

## Objective

Reproduce the documented solution for Numbers Game and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Author: Kyle Cahalan
- Author: Kyle Cahalan (command 2)
- Author: Kyle Cahalan (command 3)

## Tools

netcat, python, pwntools, docker

## Phases

### analysis: Author: Kyle Cahalan

Docker and pwnmake are required to run the challenge as intended, but you can live without. Compiling the challenge from main.c using gcc and running the exe from that should work fine. Build and run challenge then connect to it: Writeup: Solver:

```bash
pwnmake docker-start
nc localhost 25101
```

### analysis: Author: Kyle Cahalan (command 2)

Docker and pwnmake are required to run the challenge as intended, but you can live without. Compiling the challenge from main.c using gcc and running the exe from that should work fine. Build and run challenge then connect to it: Writeup: Solver:

```bash
./numbers-game-writeup.md
```

### analysis: Author: Kyle Cahalan (command 3)

Docker and pwnmake are required to run the challenge as intended, but you can live without. Compiling the challenge from main.c using gcc and running the exe from that should work fine. Build and run challenge then connect to it: Writeup: Solver:

```bash
python3 ./solver/solver.pwntools.py
```

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `RE/NumbersGame/README.md`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/NumbersGame/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
