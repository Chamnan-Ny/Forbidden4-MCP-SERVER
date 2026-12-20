# tinyCTF 2014: Elrond32

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B203E72BD8D15E8D`
> Repository: ctfs/write-ups-2014
> Original path: tinyctf-2014/elrond32/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/elrond32/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Tinyctf 2014
**Difficulty:** 

## Description

Let’s extract the provided rev300.zip file: The extracted rev300 file is an ELF binary: We open it in IDA. As usual, the main function is the first argument to _libc_start_main. Its functionality is simple: if argv[1] is present it calls check_password(argv[1], 0). If this check succeeds it calls print_flag(argv[1]). Since print_flag depends on argv[1] we must first reverse check_password. Rename the arguments to get check_password(password, pos). At the beginning of the function it uses a jump table based on pos, meaning in the original code a switch statement was used. We have to manually tell IDA this. Go to the jump eax instruction, then _Edit_ → _Other_ → _Specify Switch Idiom_. The jum

## Concept

Let’s extract the provided rev300.zip file: The extracted rev300 file is an ELF binary: We open it in IDA. As usual, the main function is the first argument to _libc_start_main. Its functionality is simple: if argv[1] is present it calls check_password(argv[1], 0). If this check succeeds it calls print_flag(argv[1]). Since print_flag depends on argv[1] we must first reverse check_password. Rename the arguments to get check_password(password, pos). At the beginning of the function it uses a jump table based on pos, meaning in the original code a switch statement was used. We have to manually tell IDA this. Go to the jump eax instruction, then _Edit_ → _Other_ → _Specify Switch Idiom_. The jum

## Objective

Reproduce the documented solution for tinyCTF 2014: Elrond32 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)
- Alternate solution

## Tools

gdb, file

## Phases

### analysis: Write-up

Let’s extract the provided rev300.zip file: The extracted rev300 file is an ELF binary: We open it in IDA. As usual, the main function is the first argument to _libc_start_main. Its functionality is simple: if argv[1] is present it calls check_password(argv[1], 0). If this check succeeds it calls print_flag(argv[1]). Since print_flag depends on argv[1] we must first reverse check_password. Rename the arguments to get check_password(password, pos). At the beginning of the function it uses a jump

```bash
unzip rev300.zip
Archive:  rev300.zip
  inflating: rev300
```

**Expected:** reveals that in each call the first character is checked (in one of the switch cases).

### analysis: Write-up (command 2)

Let’s extract the provided rev300.zip file: The extracted rev300 file is an ELF binary: We open it in IDA. As usual, the main function is the first argument to _libc_start_main. Its functionality is simple: if argv[1] is present it calls check_password(argv[1], 0). If this check succeeds it calls print_flag(argv[1]). Since print_flag depends on argv[1] we must first reverse check_password. Rename the arguments to get check_password(password, pos). At the beginning of the function it uses a jump

```bash
file rev300
rev300: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, stripped
```

**Expected:** reveals that in each call the first character is checked (in one of the switch cases).

### analysis: Write-up (command 3)

Let’s extract the provided rev300.zip file: The extracted rev300 file is an ELF binary: We open it in IDA. As usual, the main function is the first argument to _libc_start_main. Its functionality is simple: if argv[1] is present it calls check_password(argv[1], 0). If this check succeeds it calls print_flag(argv[1]). Since print_flag depends on argv[1] we must first reverse check_password. Rename the arguments to get check_password(password, pos). At the beginning of the function it uses a jump

```c
newpos = (pos + 1) * 7 - [(pos + 1) * 7 / 11 * 11]
```

**Expected:** reveals that in each call the first character is checked (in one of the switch cases).

### exploitation: Alternate solution

Using the hint of Elrond, @MajorD4m4ge downloaded a Tolkien dictionary from and ran: Running it on rockyou.txt.gz eventually revealed the flag as well.

```bash
zcat tolkien.gz | while read line; do ./rev300 "$line"; done | grep -v denied
Access granted
<REDACTED_FLAG>
```

**Expected:** revealed the flag as well.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `tinyctf-2014/elrond32/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/elrond32/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
