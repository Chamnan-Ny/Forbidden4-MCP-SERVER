# weirdSnake

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FFC7FDE354304F66`
> Repository: noamgariani11/picoCTF-2024-Writeup
> Original path: Reverse Engineering/weirdSnake.md
> Source: https://github.com/noamgariani11/picoCTF-2024-Writeup/blob/a693f833275eb3afb8d272c3304d3f130d3f65da/Reverse%20Engineering/weirdSnake.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

I have a friend that enjoys coding and he hasn't stopped talking about a snake recently He left this file on my computer and dares me to uncover a secret phrase from it. Can you assist?

## Concept

I have a friend that enjoys coding and he hasn't stopped talking about a snake recently He left this file on my computer and dares me to uncover a secret phrase from it. Can you assist?

## Objective

Reproduce the documented solution for weirdSnake and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

wget, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** 2          84 LOAD_CONST              31 ('J')
             86 STORE_NAME               1 (key_str)

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
3          88 LOAD_CONST              32 ('_')
             90 LOAD_NAME                1 (key_str)
             92 BINARY_ADD
             94 STORE_NAME               1 (key_str)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
4          96 LOAD_NAME                1 (key_str)
             98 LOAD_CONST              33 ('o')
            100 BINARY_ADD
            102 STORE_NAME               1 (key_str)

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
input_list = [4, 54, 41, 0, 112, 32, 25, 49, 33, 3, 0, 0, 57, 32, 108, 23, 48, 4, 9, 70, 7, 110, 36, 8, 108, 7, 49, 10, 4, 86, 43, 108, 122, 14, 2, 71, 62, 115, 88, 78]

key_str = 't_Jo3'

key_list = [ord(char) for char in key_str]

while len(key_list) < len(input_list): 
    key_list.extend(key_list)

result = [a ^ b for a, b in zip(input_list, key_list)]
result_text = ''.join(map(chr, result))

print(result_text)

## Source

- Repository: `noamgariani11/picoCTF-2024-Writeup`
- Path: `Reverse Engineering/weirdSnake.md`
- Commit: `a693f833275eb3afb8d272c3304d3f130d3f65da`
- URL: https://github.com/noamgariani11/picoCTF-2024-Writeup/blob/a693f833275eb3afb8d272c3304d3f130d3f65da/Reverse%20Engineering/weirdSnake.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
