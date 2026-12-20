# rev x86perm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A85FBE66D98DA87F`
> Repository: google/google-ctf
> Original path: 2024/quals/rev-x86perm/solution/writeup.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/rev-x86perm/solution/writeup.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2024
**Difficulty:** 

## Description

Solving the x86perm We have around 10kB of encrypted code. So around 40 instances of each byte, assuming they are distributed evenly. It should be possible to reverse engineer quite a few bytes. We instantly see that most of the functions (we have symbols!) have similar prolog and epilogue. Prologues from 4 functions: Epilogues are fairly short: These bytes look legit, the 48 (rex.W) in particular seems to work as instruction boundaries? I also dumped the most common bytes, and it seems they are: For comparison, /bin/ls has: What about longer sequences? vs. for /bin/ls: So it seems 0x15 and 0xfe are 0xff and 0x00 respectively (they are very common and often come in pairs, with 0x00 repeated 4 times being more common than 0xff). suggests 0x86 might be 0x01? Most common after 0x48 (other than 0x89) In our binary: 0x86, 0x58, 0x4e, 0x9b, and maybe 0xf6 In grep: 0x8b, 0x83, 0x8d, 0x85 (mov,

## Concept

Solving the x86perm We have around 10kB of encrypted code. So around 40 instances of each byte, assuming they are distributed evenly. It should be possible to reverse engineer quite a few bytes. We instantly see that most of the functions (we have symbols!) have similar prolog and epilogue. Prologues from 4 functions: Epilogues are fairly short: These bytes look legit, the 48 (rex.W) in particular seems to work as instruction boundaries? I also dumped the most common bytes, and it seems they are: For comparison, /bin/ls has: What about longer sequences? vs. for /bin/ls: So it seems 0x15 and 0xfe are 0xff and 0x00 respectively (they are very common and often come in pairs, with 0x00 repeated 4 times being more common than 0xff). suggests 0x86 might be 0x01? Most common after 0x48 (other than 0x89) In our binary: 0x86, 0x58, 0x4e, 0x9b, and maybe 0xf6 In grep: 0x8b, 0x83, 0x8d, 0x85 (mov,

## Objective

Reproduce the documented solution for rev x86perm and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
5c 5c 5c 5c push rbp? [55]
9f 9f 9f 9f mov rbp, rsp? [48]
dd dd dd dd    [89]
4c 4c 4c 4c    [e5]
86 dd 9f 9f   the latter two: [48] - i.e. extended opcode
fe a1 c6 39
fe d5 78 78
fe 9b 54 3e
fe bc e1 9f
8a d5 fe dd
60 9f fe a1
bd 9a 9f 8a
fe 04 dd 9f
fe 9f f3 86
d4 33 9f 81
cc 88 ec cb
b1 dd 15 0b

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
fe 48 dd 15
d4 30 04 15
cc cc cc 2d leave? [c9]
b1 b1 b1 b1 ret? [c3]

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
λ (echo 'BITS 64'; echo 'pop rbp') > test.s; nasm test.s -o test; hexdump -C test

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** λ echo '0: 48 b8 90 90 90 90 90 90 90 90' | xxd -r | ndisasm -b 64 -

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
0x9f 1268 0x48 rex.W
0x15 1265 ?
0xfe 812 ?
0xdd 625 0x89 mov ?, ?
0x3e 490 ?
0x10 306 ?
0xbc 243 ?
0x86 240 ?
0x9b 199 ?
0x21 188 ?
0xec 157 ?
0xcb 155 ?

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
0x0 11976
0xff 5339
0x48 5295
0xf 3578
0x89 2901
0x1 2036
0x8b 1924
0x24 1885
0x83 1494
0xe8 1400

## Source

- Repository: `google/google-ctf`
- Path: `2024/quals/rev-x86perm/solution/writeup.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/rev-x86perm/solution/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
