# Plaid CTF 2014: doge stege

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-774528B2E9BA042D`
> Repository: ctfs/write-ups-2014
> Original path: plaid-ctf-2014/doge-stege/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/doge-stege/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Plaid CTF 2014
**Difficulty:** 

## Description

_This write-up is made by Steven of the HacknamStyle CTF team._ Inspecting the PNG shows: An 8-bit colormap is a typical place where things are hidden in a steganography challenge. After some lazy searching, we find a tool to change the palette (or colormap) of a PNG using Python on Stack Overflow. change_palette.py is modified to allow us to write out 256 images, each one highlighting a single entry in white while blacking out the others: All the resulting images can be found in single.tar.gz. Going through these images, we notice that on single-color-127.png, some unseen text appears: Other images show similar fragments of text. Clearly, the message is composed of multiple entries in the c

## Concept

_This write-up is made by Steven of the HacknamStyle CTF team._ Inspecting the PNG shows: An 8-bit colormap is a typical place where things are hidden in a steganography challenge. After some lazy searching, we find a tool to change the palette (or colormap) of a PNG using Python on Stack Overflow. change_palette.py is modified to allow us to write out 256 images, each one highlighting a single entry in white while blacking out the others: All the resulting images can be found in single.tar.gz. Going through these images, we notice that on single-color-127.png, some unseen text appears: Other images show similar fragments of text. Clearly, the message is composed of multiple entries in the c

## Objective

Reproduce the documented solution for Plaid CTF 2014: doge stege and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file

## Phases

### analysis: Write-up

_This write-up is made by Steven of the HacknamStyle CTF team._ Inspecting the PNG shows: An 8-bit colormap is a typical place where things are hidden in a steganography challenge. After some lazy searching, we find a tool to change the palette (or colormap) of a PNG using Python on Stack Overflow. change_palette.py is modified to allow us to write out 256 images, each one highlighting a single entry in white while blacking out the others: All the resulting images can be found in single.tar.gz.

```bash
file doge_stege.png
doge_stege.png: PNG image data, 680 x 510, 8-bit colormap, non-interlaced
```

**Expected:** shows: An 8-bit colormap is a typical place where things are hidden in a steganography challenge.

### analysis: Write-up (command 2)

_This write-up is made by Steven of the HacknamStyle CTF team._ Inspecting the PNG shows: An 8-bit colormap is a typical place where things are hidden in a steganography challenge. After some lazy searching, we find a tool to change the palette (or colormap) of a PNG using Python on Stack Overflow. change_palette.py is modified to allow us to write out 256 images, each one highlighting a single entry in white while blacking out the others: All the resulting images can be found in single.tar.gz.

```bash
for i in {0..255}; do ./change_palette.py doge_stege.png "single-color-${i}.png" "${i}"; done
```

**Expected:** shows: An 8-bit colormap is a typical place where things are hidden in a steganography challenge.

### analysis: Write-up (command 3)

_This write-up is made by Steven of the HacknamStyle CTF team._ Inspecting the PNG shows: An 8-bit colormap is a typical place where things are hidden in a steganography challenge. After some lazy searching, we find a tool to change the palette (or colormap) of a PNG using Python on Stack Overflow. change_palette.py is modified to allow us to write out 256 images, each one highlighting a single entry in white while blacking out the others: All the resulting images can be found in single.tar.gz.

```bash
for i in {0..128}; do ./change_palette.py doge_stege.png "range-color-127+${i}.png" "${i}"; done
```

**Expected:** shows: An 8-bit colormap is a typical place where things are hidden in a steganography challenge.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `plaid-ctf-2014/doge-stege/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/doge-stege/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
