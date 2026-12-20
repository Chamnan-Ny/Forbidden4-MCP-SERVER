# miku music machine

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-83F4D2DCF89580C0`
> Repository: project-sekai-ctf/sekaictf-2025
> Original path: reverse/miku-music-machine/challenge/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2025/blob/683dd81ae520581add40ec21c4819866e28cbde4/reverse/miku-music-machine/challenge/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Sekaictf 2025
**Difficulty:** 

## Description

Activate MSVC dev environment: Compile application:

## Concept

Activate MSVC dev environment: Compile application:

## Objective

Reproduce the documented solution for miku music machine and recover the flag.

## Prerequisites

- Install: python3 -m pip install mazelib

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Compiling application
- Generating mazes
- Generating mazes (command 2)
- Patching the binary

## Tools

python, file

## Phases

### analysis: Compiling application

Activate MSVC dev environment: Compile application:

```bash
cd out
cl /Zi /O2 /guard:xfg ../main.c /link /INCREMENTAL:NO /SECTION:.text,RWE
```

**Expected:** "C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat"

### analysis: Generating mazes

Install dependencies: Adjust maze parameters (size, number of switches/waypoints). Run: Note that you may need to run the script several times before getting a valid maze. I didn't really debug it very hard.

```bash
python3 -m pip install mazelib
```

### analysis: Generating mazes (command 2)

Install dependencies: Adjust maze parameters (size, number of switches/waypoints). Run: Note that you may need to run the script several times before getting a valid maze. I didn't really debug it very hard.

```bash
python3 mazegen.py
```

### analysis: Patching the binary

Ensure you have Rust installed. Cargo will grab dependencies if needed. Construct a maze according to the following rules: Must be a square maze The outer rows/columns must be walls to avoid the user moving off-grid Text format: blank, # wall, x switch, X (capital) door opened by landing on switch The rust application assumes all switches must be visited in alphabetical order (start at a, move to b, etc). It will automatically find the optimal path. Ensure this is the only path, or you will have

Documented artifact:
#####
#a# #
# B #
#b#c#
#####

**Expected:** output path as well as the xor adjustments needed for the valid path to be encoded as the given flag.

### analysis: Patching the binary (command 2)

Ensure you have Rust installed. Cargo will grab dependencies if needed. Construct a maze according to the following rules: Must be a square maze The outer rows/columns must be walls to avoid the user moving off-grid Text format: blank, # wall, x switch, X (capital) door opened by landing on switch The rust application assumes all switches must be visited in alphabetical order (start at a, move to b, etc). It will automatically find the optimal path. Ensure this is the only path, or you will have

Documented artifact:
cargo run --release -- -i  -m  -t  -o

**Expected:** output path as well as the xor adjustments needed for the valid path to be encoded as the given flag.

## Source

- Repository: `project-sekai-ctf/sekaictf-2025`
- Path: `reverse/miku-music-machine/challenge/README.md`
- Commit: `683dd81ae520581add40ec21c4819866e28cbde4`
- URL: https://github.com/project-sekai-ctf/sekaictf-2025/blob/683dd81ae520581add40ec21c4819866e28cbde4/reverse/miku-music-machine/challenge/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
