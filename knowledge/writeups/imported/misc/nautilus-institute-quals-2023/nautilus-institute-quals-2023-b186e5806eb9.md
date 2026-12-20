# ELVM Compiler Infrastructure

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F3E730166623DAC7`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/README.md
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Quals 2023
**Difficulty:** 

## Description

http://shinh.skr.jp/elvm/8cc.js.html As written, ELVM toolchain itself runs on all supported language backends. The above demo runs ELVM toolchain on JavaScript (thus slow).

## Concept

http://shinh.skr.jp/elvm/8cc.js.html As written, ELVM toolchain itself runs on all supported language backends. The above demo runs ELVM toolchain on JavaScript (thus slow).

## Objective

Reproduce the documented solution for ELVM Compiler Infrastructure and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Example (for `test/basic.eir`)
- Example (for `test/basic.eir`) (command 2)
- Example (for `test/basic.eir`) (command 3)

## Tools

python, strings, file

## Phases

### analysis: Example (for `test/basic.eir`)

First, generate scratch project. Execute it from Web browser 1. Visit https://scratch.mit.edu/projects/editor. 2. Click a menu item: "File". 3. Click "Load from your computer". 4. Select and upload the generated project file: basic.scratch3.sb3. 5. Wait until the project is loaded. (It takes a long time for a hevy project.) 6. Click the "Green Flag" From the Web editor, to input special characters (LF, EOF, etc.) you have to input them explicitly by following: Note that: the escape character is

```bash
./out/elc -scratch3 test/basic.eir > basic.scratch3
./tools/gen_scratch_sb3.sh basic.scratch3
ls basic.scratch3.sb3
basic.scratch3.sb3
```

### analysis: Example (for `test/basic.eir`) (command 2)

First, generate scratch project. Execute it from Web browser 1. Visit https://scratch.mit.edu/projects/editor. 2. Click a menu item: "File". 3. Click "Load from your computer". 4. Select and upload the generated project file: basic.scratch3.sb3. 5. Wait until the project is loaded. (It takes a long time for a hevy project.) 6. Click the "Green Flag" From the Web editor, to input special characters (LF, EOF, etc.) you have to input them explicitly by following: Note that: the escape character is

```bash
cd tools
npm install scratch-vm
```

### analysis: Example (for `test/basic.eir`) (command 3)

First, generate scratch project. Execute it from Web browser 1. Visit https://scratch.mit.edu/projects/editor. 2. Click a menu item: "File". 3. Click "Load from your computer". 4. Select and upload the generated project file: basic.scratch3.sb3. 5. Wait until the project is loaded. (It takes a long time for a hevy project.) 6. Click the "Green Flag" From the Web editor, to input special characters (LF, EOF, etc.) you have to input them explicitly by following: Note that: the escape character is

```bash
echo -n '' | nodejs ./run_scratch.js ../basic.scratch3.sb3
!!@X
```

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/README.md`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
