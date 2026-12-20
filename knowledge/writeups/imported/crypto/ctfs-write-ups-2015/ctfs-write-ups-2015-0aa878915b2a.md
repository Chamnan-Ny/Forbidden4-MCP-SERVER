# Vancouver BSides CTF 2015: ts/sci/nz

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E24C090A1DDBBC2`
> Repository: ctfs/write-ups-2015
> Original path: bsides-vancouver-ctf-2015/crypto/ts-sci-nz/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/bsides-vancouver-ctf-2015/crypto/ts-sci-nz/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Bsides Vancouver CTF 2015
**Difficulty:** 

## Description

by polym Please read the writeup by the CTF organisers/task author here. This writeup is based on the original writeup. In this task, we had to notice that these supposed MD5 hashes do have a certain pattern (number and letter pairs) and that this is a keypad cipher using the Australian keypad as key. On the one side, we have the following substitution: Given a string of even length, we can split the string into number-letter pairs: The number of each pair is the key for the substitution, the letter is the position of the value (A=0, B=1, C=2, D=0, E=1, F=2): To counter frequency analysis, a shift parameter is used that adds an increasing shift value (modulo 10), starting at e.g. 2, to the n

## Concept

by polym Please read the writeup by the CTF organisers/task author here. This writeup is based on the original writeup. In this task, we had to notice that these supposed MD5 hashes do have a certain pattern (number and letter pairs) and that this is a keypad cipher using the Australian keypad as key. On the one side, we have the following substitution: Given a string of even length, we can split the string into number-letter pairs: The number of each pair is the key for the substitution, the letter is the position of the value (A=0, B=1, C=2, D=0, E=1, F=2): To counter frequency analysis, a shift parameter is used that adds an increasing shift value (modulo 10), starting at e.g. 2, to the n

## Objective

Reproduce the documented solution for Vancouver BSides CTF 2015: ts/sci/nz and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python

## Phases

### analysis: Write-up

by polym Please read the writeup by the CTF organisers/task author here. This writeup is based on the original writeup. In this task, we had to notice that these supposed MD5 hashes do have a certain pattern (number and letter pairs) and that this is a keypad cipher using the Australian keypad as key. On the one side, we have the following substitution: Given a string of even length, we can split the string into number-letter pairs: The number of each pair is the key for the substitution, the le

Documented artifact:
0 - Space
1 - QZ
2 - ABC
3 - DEF
4 - GHI
5 - JKL
6 - MNO
7 - PRS
8 - TUV
9 - WXY

**Expected:** 4B:
4 => 4 - GHI
B => Second position of GHI => H

3B:
3 => 3 - DEF
B => Second position of DEF => E
[...]

Result: HELLO

### analysis: Write-up (command 2)

by polym Please read the writeup by the CTF organisers/task author here. This writeup is based on the original writeup. In this task, we had to notice that these supposed MD5 hashes do have a certain pattern (number and letter pairs) and that this is a keypad cipher using the Australian keypad as key. On the one side, we have the following substitution: Given a string of even length, we can split the string into number-letter pairs: The number of each pair is the key for the substitution, the le

Documented artifact:
4B3B5C5C6C => 4B 3B 5C 5C 6C

**Expected:** 4B:
4 => 4 - GHI
B => Second position of GHI => H

3B:
3 => 3 - DEF
B => Second position of DEF => E
[...]

Result: HELLO

### analysis: Write-up (command 3)

by polym Please read the writeup by the CTF organisers/task author here. This writeup is based on the original writeup. In this task, we had to notice that these supposed MD5 hashes do have a certain pattern (number and letter pairs) and that this is a keypad cipher using the Australian keypad as key. On the one side, we have the following substitution: Given a string of even length, we can split the string into number-letter pairs: The number of each pair is the key for the substitution, the le

Documented artifact:
4B3B5C5C6C
+2 3 4 5 6 
-----------
 6B6B9C0C2C

**Expected:** 4B:
4 => 4 - GHI
B => Second position of GHI => H

3B:
3 => 3 - DEF
B => Second position of DEF => E
[...]

Result: HELLO

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `bsides-vancouver-ctf-2015/crypto/ts-sci-nz/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/bsides-vancouver-ctf-2015/crypto/ts-sci-nz/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
