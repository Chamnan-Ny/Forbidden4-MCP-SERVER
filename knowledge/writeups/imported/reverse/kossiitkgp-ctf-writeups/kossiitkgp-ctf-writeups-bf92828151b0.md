# Praise our RNG Gods

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1E2C1CF2D27122B5`
> Repository: kossiitkgp/ctf-writeups
> Original path: BITSCTF/rev/rnggods/README.md
> Source: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/BITSCTF/rev/rnggods/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** BITSCTF
**Difficulty:** 

## Description

Public bitsctf write-up for Praise our RNG Gods.

## Concept

Public bitsctf write-up for Praise our RNG Gods.

## Objective

Reproduce the documented solution for Praise our RNG Gods and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ❯ file chall.txt 
chall.txt: Dyalog APL transfer

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
0 LOAD_GLOBAL 1 (NULL + random)
 2 LOAD_ATTR 2 (getrandbits)
 4 LOAD_CONST 1 (32)
 6 CALL 1
 8 load_fast 0 (i)
10 load_const 2 (195894762)
12 binary_op 12 (^)
14 LOAD_CONST 3 (322420958)
16 BINARY_OP 12 (^)
18 BINARY_OP 5 ()
20 LOAD_CONST 4 (2969596945L)
22 BINARY_OP 5 ()
24 STORE_FAST 1 (password)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```py
return (random.getrandbits(32) ^ 195894762 ^ 322420958) % 2969596945
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
0 LOAD_GLOBAL 1 (NULL + random)
 2 LOAD_ATTR 2 (getrandbits)
 4 LOAD_CONST 1 (32)
 6 CALL 1

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
8 load_fast 0 (i)
10 load_const 2 (195894762)
12 binary_op 12 (^)
14 LOAD_CONST 3 (322420958)
16 BINARY_OP 12 (^)

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```py
return (random.getrandbits(32) * ((i ^ 195894762) ^ 322420958) * 2969596945)
```

## Source

- Repository: `kossiitkgp/ctf-writeups`
- Path: `BITSCTF/rev/rnggods/README.md`
- Commit: `6bf2baabd59a04a140692ba724ae05ba08198d00`
- URL: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/BITSCTF/rev/rnggods/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
