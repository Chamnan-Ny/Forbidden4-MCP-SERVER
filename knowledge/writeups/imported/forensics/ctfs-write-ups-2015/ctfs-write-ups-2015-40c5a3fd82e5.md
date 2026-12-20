# Ghost in the Shellcode 2015: The Alpha Molecule

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0E1250C71B6535C`
> Repository: ctfs/write-ups-2015
> Original path: ghost-in-the-shellcode-2015/forensics/the_alpha_molecule/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ghost-in-the-shellcode-2015/forensics/the_alpha_molecule/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Ghost In The Shellcode 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups and resources: Oscilloscoping We are given a xz compressed tar archive that we decompress with unxz and extract its contents with tar xvf alpha.tar to get a wav, Fuzyll - The Alpha Molecule.wav. The audio can be rendered with an oscilloscope as seen in this example. We can do render the individual frames using this python script to receive several frames as PNGs: We can convert these 1065 PNGs into a single GIF for an easier visualization using ffmpeg -framerate 75 -i 'test%04d0000.png' alpha.gif: Looking at the GIF, we notice letters passing by that spell out a sentence containing the flag, ARE YOU HAVING OSCILLOFUN FUZYL. The flag is FUZ

## Concept

by polym This writeup is based on following writeups and resources: Oscilloscoping We are given a xz compressed tar archive that we decompress with unxz and extract its contents with tar xvf alpha.tar to get a wav, Fuzyll - The Alpha Molecule.wav. The audio can be rendered with an oscilloscope as seen in this example. We can do render the individual frames using this python script to receive several frames as PNGs: We can convert these 1065 PNGs into a single GIF for an easier visualization using ffmpeg -framerate 75 -i 'test%04d0000.png' alpha.gif: Looking at the GIF, we notice letters passing by that spell out a sentence containing the flag, ARE YOU HAVING OSCILLOFUN FUZYL. The flag is FUZ

## Objective

Reproduce the documented solution for Ghost in the Shellcode 2015: The Alpha Molecule and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, file

## Phases

### analysis: Write-up

by polym This writeup is based on following writeups and resources: Oscilloscoping We are given a xz compressed tar archive that we decompress with unxz and extract its contents with tar xvf alpha.tar to get a wav, Fuzyll - The Alpha Molecule.wav. The audio can be rendered with an oscilloscope as seen in this example. We can do render the individual frames using this python script to receive several frames as PNGs: We can convert these 1065 PNGs into a single GIF for an easier visualization usin

```bash
python oscilloscope.py
ls -1 test*
test00000000.png
test00010000.png
test00020000.png
test00030000.png
[...]
test10620000.png
test10630000.png
test10640000.png
ls -1 test* | wc
    1065    1065   18105
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `ghost-in-the-shellcode-2015/forensics/the_alpha_molecule/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ghost-in-the-shellcode-2015/forensics/the_alpha_molecule/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
