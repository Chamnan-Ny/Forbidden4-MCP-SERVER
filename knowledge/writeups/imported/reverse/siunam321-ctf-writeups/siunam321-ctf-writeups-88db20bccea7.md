# string-cheese

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51CB4ECF651CA40C`
> Repository: siunam321/CTF-Writeups
> Original path: LA-CTF-2023/Rev/string-cheese/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/LA-CTF-2023/Rev/string-cheese/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** LA CTF 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ 644 solves / 112 points

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ 644 solves / 112 points

## Objective

Reproduce the documented solution for string-cheese and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

netcat, strings, file, ltrace

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a 64-bit ELF executable, and it's not stripped. Let's try to run it: So, we need to provide the correct favorite flavor of string cheese. Now, let's use strings to list out all the strings inside that binary: Found it! Favorite flavor of string cheese: blueberry Or, you can use ltrace to display calls that are made to shared libraries: Finally, nc to the challenge port, and read the flag: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:36:34(HKT)]
└> file string_cheese
string_cheese: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=85f5294fa950449028c1ef7655304e4e873172d2, for GNU/Linux 3.2.0, not stripped
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:36:35(HKT)]
└> chmod +x string_cheese
```

**Expected:** ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:38:22(HKT)]
└> strings string_cheese 
[...]
flag.txt
Cannot read flag.txt.
What's my favorite flavor of string cheese? 
blueberry
...how did you know? That isn't even a real flavor...
Well I guess I should give you the flag now...
Hmm... I don't think that's quite it. Better luck next time!
[...]

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's a 64-bit ELF executable, and it's not stripped. Let's try to run it: So, we need to provide the correct favorite flavor of string cheese. Now, let's use strings to list out all the strings inside that binary: Found it! Favorite flavor of string cheese: blueberry Or, you can use ltrace to display calls that are made to shared libraries: Finally, nc to the challenge port, and read the flag: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:36:37(HKT)]
└> ./string_cheese
What's my favorite flavor of string cheese? idk
Hmm... I don't think that's quite it. Better luck next time!
```

**Expected:** ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:38:22(HKT)]
└> strings string_cheese 
[...]
flag.txt
Cannot read flag.txt.
What's my favorite flavor of string cheese? 
blueberry
...how did you know? That isn't even a real flavor...
Well I guess I should give you the flag now...
Hmm... I don't think that's quite it. Better luck next time!
[...]

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: It's a 64-bit ELF executable, and it's not stripped. Let's try to run it: So, we need to provide the correct favorite flavor of string cheese. Now, let's use strings to list out all the strings inside that binary: Found it! Favorite flavor of string cheese: blueberry Or, you can use ltrace to display calls that are made to shared libraries: Finally, nc to the challenge port, and read the flag: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:38:23(HKT)]
└> ltrace ./string_cheese
printf("What's my favorite flavor of str"...)                    = 44
fflush(0x7f4fcbc7b760What's my favorite flavor of string cheese? )                                           = 0
fgets(test
"test\n", 256, 0x7f4fcbc7aa80)                             = 0x7ffc4d00c500
strcspn("test\n", "\n")                                          = 4
strcmp("test", "blueberry")                                      = 18
puts("Hmm... I don't think that's quit"...Hmm... I don't think that's quite it. Better luck next time!
)                      = 61
+++ exited (status 0) +++
```

**Expected:** ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Rev/string-cheese)-[2023.02.11|15:38:22(HKT)]
└> strings string_cheese 
[...]
flag.txt
Cannot read flag.txt.
What's my favorite flavor of string cheese? 
blueberry
...how did you know? That isn't even a real flavor...
Well I guess I should give you the flag now...
Hmm... I don't think that's quite it. Better luck next time!
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `LA-CTF-2023/Rev/string-cheese/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/LA-CTF-2023/Rev/string-cheese/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
