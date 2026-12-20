# pwn444 serial

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8F25F4D8FB0C997D`
> Repository: pwning/public-writeup
> Original path: codegate2016/pwn444-serial/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2016/pwn444-serial/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Codegate 2016
**Difficulty:** 

## Description

A simple x64 problem where you can add, remove, and dump items from an array. An item is a structure similar to: then uses strlen plus memcpy to write the data. The source pointer is a 32-byte attacker controlled string, so a trivial overflow of the function pointer is possible. The function pointer gets called when we use the dump items command. It only uses the function pointer from the first item in the array, however. Also, the argument to the function is the item array, which happens to start with an attacker-controlled string. First we needed to figure out a valid key to connect to the problem. This is easily done manually or with Angr. The key is: 615066814080. Basic overview of the e

## Concept

A simple x64 problem where you can add, remove, and dump items from an array. An item is a structure similar to: then uses strlen plus memcpy to write the data. The source pointer is a 32-byte attacker controlled string, so a trivial overflow of the function pointer is possible. The function pointer gets called when we use the dump items command. It only uses the function pointer from the first item in the array, however. Also, the argument to the function is the item array, which happens to start with an attacker-controlled string. First we needed to figure out a valid key to connect to the problem. This is easily done manually or with Angr. The key is: 615066814080. Basic overview of the e

## Objective

Reproduce the documented solution for pwn444 serial and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Serial - Pwnable 444 Problem

## Phases

### analysis: Serial - Pwnable 444 Problem

A simple x64 problem where you can add, remove, and dump items from an array. An item is a structure similar to: then uses strlen plus memcpy to write the data. The source pointer is a 32-byte attacker controlled string, so a trivial overflow of the function pointer is possible. The function pointer gets called when we use the dump items command. It only uses the function pointer from the first item in the array, however. Also, the argument to the function is the item array, which happens to sta

Documented artifact:
struct item {
    char data[24];
    void (*dump_func) (struct item []);
};

**Expected:** [+] Opening connection to {target_ip} on port 23232: Done
0x7fd7480fcba0
0x7fd7480a8000
0x7fd7480ec3d0
[*] Switching to interactive mode
>> func : 0x7fd7480ec3d0
$ cat /home/serial/flag
flag is {Do_Y0u_like_Funct10n_pOint3r?:D}

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2016/pwn444-serial/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2016/pwn444-serial/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
