# v9

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06BA28F07EA6C46F`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: pwn/pwn-v9/README.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-v9/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

In this challenge we are given a patch for the vim source code and the objective is to exploit the new vim9script compiler/interpreter. The majority of the patch is just to ensure that we can't directly open anything that will help the exploit (/proc/self/maps was my main concern). There is just one interesting line, that, in the check_type_maybe function, returns OK if expected->tt_type is VAR_NUMBER: Also, the binary name is ridiculous_vim, which starts with a r, so we are in restricted mode and can't just use the shell.

## Concept

In this challenge we are given a patch for the vim source code and the objective is to exploit the new vim9script compiler/interpreter. The majority of the patch is just to ensure that we can't directly open anything that will help the exploit (/proc/self/maps was my main concern). There is just one interesting line, that, in the check_type_maybe function, returns OK if expected->tt_type is VAR_NUMBER: Also, the binary name is ridiculous_vim, which starts with a r, so we are in restricted mode and can't just use the shell.

## Objective

Reproduce the documented solution for v9 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, gdb, strings

## Phases

### exploitation: Solution

First of all, how does vim9 works? To be honest, I don't know. Everything I learned came from trial and errors, from the source code and a bit of documentation, thus, take everything with a grain of salt. After a bit of debugging you will find that the added line gets almost always reached when you explicitly declare all the types. This could mean that we can give to something that requires a number-like object whatever object we like. The first thing that came to my mind, was array indexes. Sin

Documented artifact:
vim9script
var s: string = "AAAA"
var arr: list = [1]
arr[s]

**Expected:** the result is.

### exploitation: Solution (command 2)

First of all, how does vim9 works? To be honest, I don't know. Everything I learned came from trial and errors, from the source code and a bit of documentation, thus, take everything with a grain of salt. After a bit of debugging you will find that the added line gets almost always reached when you explicitly declare all the types. This could mean that we can give to something that requires a number-like object whatever object we like. The first thing that came to my mind, was array indexes. Sin

```vim
vim9script
def Fun()
    var s: string = "AAAA"
    var arr: list = [1]
    arr[s]
enddef
Fun()
```

**Expected:** the result is.

### exploitation: Solution (command 3)

First of all, how does vim9 works? To be honest, I don't know. Everything I learned came from trial and errors, from the source code and a bit of documentation, thus, take everything with a grain of salt. After a bit of debugging you will find that the added line gets almost always reached when you explicitly declare all the types. This could mean that we can give to something that requires a number-like object whatever object we like. The first thing that came to my mind, was array indexes. Sin

```vim
vim9script
def Fun()
    var s: string = "AAAA"
    var n: number = s
    n += 1
    echo n
enddef
Fun()
```

**Expected:** the result is.

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `pwn/pwn-v9/README.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-v9/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
