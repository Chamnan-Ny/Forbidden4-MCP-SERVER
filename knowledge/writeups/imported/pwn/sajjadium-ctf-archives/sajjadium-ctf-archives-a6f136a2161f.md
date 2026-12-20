# Backdooredness

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7C434C04B8711724`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/ASIS/2023/Finals/pwn/Backdooredness/src/challenge/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/ASIS/2023/Finals/pwn/Backdooredness/src/challenge/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

SimpleNES ============= An NES emulator written in C++ for nothing but fun. Roughly 40-50% of games should work (ie. games that use either no mapper or mappers 1, 2, 3 and experimental support for 4, 7, 66 and 11). Examples of games that have been tested to run (but NOT limited to): (USA/Japan or World versions only i.e. NTSC compatible) Super Mario Bros. Contra Adventure Island Ninja Gaiden Wrecking Crew Megaman and Megaman 2 Mario Bros. Donky Kong and Donkey Kong Jr. Battle City Paperboy Legend of Zelda Pacman Tennis Excitebike Nightmare Elm Street Cabal Battletoads Arch Rivals etc... Screenshots Videos YouTube Playlist Compiling You need: SFML 2.0+ development headers and library C++11 compliant compiler CMake build system Compiling is straight forward with cmake, just run cmake on the project directory with CMAKE_BUILD_TYPE=Release and you'll get Makefile or equivalent for your platf

## Concept

SimpleNES ============= An NES emulator written in C++ for nothing but fun. Roughly 40-50% of games should work (ie. games that use either no mapper or mappers 1, 2, 3 and experimental support for 4, 7, 66 and 11). Examples of games that have been tested to run (but NOT limited to): (USA/Japan or World versions only i.e. NTSC compatible) Super Mario Bros. Contra Adventure Island Ninja Gaiden Wrecking Crew Megaman and Megaman 2 Mario Bros. Donky Kong and Donkey Kong Jr. Battle City Paperboy Legend of Zelda Pacman Tennis Excitebike Nightmare Elm Street Cabal Battletoads Arch Rivals etc... Screenshots Videos YouTube Playlist Compiling You need: SFML 2.0+ development headers and library C++11 compliant compiler CMake build system Compiling is straight forward with cmake, just run cmake on the project directory with CMAKE_BUILD_TYPE=Release and you'll get Makefile or equivalent for your platf

## Objective

Reproduce the documented solution for Backdooredness and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
git clone https://github.com/amhndu/SimpleNES
cd SimpleNES
mkdir build/ && cd build/
cmake -DCMAKE_BUILD_TYPE=Release ..
make -j4    #Replace 4 with however many cores you have to spare
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
./SimpleNES ~/Games/SuperMarioBros.nes
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
./SimpleNES -w 600 ~/Games/Contra.nes
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
./SimpleNES -h
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/ASIS/2023/Finals/pwn/Backdooredness/src/challenge/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/ASIS/2023/Finals/pwn/Backdooredness/src/challenge/README.md
- Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/ASIS/2023/Finals/pwn/Backdooredness/src/original/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
