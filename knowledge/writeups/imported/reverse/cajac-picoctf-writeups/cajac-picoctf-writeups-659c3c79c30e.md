# reverse cipher

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C21D15D38B03E25`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Reverse_Engineering/reverse_cipher.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/reverse_cipher.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** hard

## Description

Challenge link: https://learn.cylabacademy.org/library/79

## Concept

Challenge link: https://learn.cylabacademy.org/library/79

## Objective

Reproduce the documented solution for reverse cipher and recover the flag.

## Prerequisites

- Let's start by checking what we were given. Ah, we've got an 64-bit ELF binary and a text-file with a scrambled flag. Next, let's decompile the file in Ghidra and study the code. Import the file in Ghidra and analyze it with the default settings. Double-click on the main function to show the decompiled version of it. We can see that the code loops through the flag data and makes some minor modific

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyse the setup
- Analyse the setup (command 2)
- Write a Python decoder

## Tools

python, objdump, file, ghidra

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/79

**Expected:** Level: Hard
Tags: picoCTF 2019, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DANNY TUNITIS
 
Description:
We have recovered a binary and a text file. Can you reverse the flag.

Hints:
1. objdump and Gihdra are some tools that could assist with this

### analysis: Analyse the setup

Let's start by checking what we were given. Ah, we've got an 64-bit ELF binary and a text-file with a scrambled flag. Next, let's decompile the file in Ghidra and study the code. Import the file in Ghidra and analyze it with the default settings. Double-click on the main function to show the decompiled version of it. We can see that the code loops through the flag data and makes some minor modifications:

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Reverse_cipher]
└─$ file rev
rev: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 3.2.0, BuildID[sha1]=523d51973c11197605c76f84d4afb0fe9e59338c, not stripped

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Reverse_cipher]
└─$ file rev_this
rev_this: ASCII text, with no line terminators

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Reverse_cipher]
└─$ cat rev_this
<REDACTED_FLAG>
```

**Expected:** show the decompiled version of it.

### analysis: Analyse the setup (command 2)

Let's start by checking what we were given. Ah, we've got an 64-bit ELF binary and a text-file with a scrambled flag. Next, let's decompile the file in Ghidra and study the code. Import the file in Ghidra and analyze it with the default settings. Double-click on the main function to show the decompiled version of it. We can see that the code loops through the flag data and makes some minor modifications:

```c
void main(void)

{
  size_t sVar1;
  char local_58 [23];
  char local_41;
  int local_2c;
  FILE *local_28;
  FILE *local_20;
  uint local_14;
  int local_10;
  char local_9;
  
  local_20 = fopen("flag.txt","r");
  local_28 = fopen("rev_this","a");
  if (local_20 == (FILE *)0x0) {
    puts("No flag found, please make sure this is run on the server");
  }
  if (local_28 == (FILE *)0x0) {
    puts("please run this on the server");
  }
  sVar1 = fread(local_58,0x18,1,local_20);
  local_2c = (int)sVar1;
  if ((int)sVar1 < 1) {
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  for (local_10 = 0; local_10 < 8; local_10 = local_10 + 1) {
    local_9 = local_58[local_10];
    fputc((int)local_9,local_28);
  }
  for (local_14 = 8; (int)local_14 < 0x17; local_14 = local_14 + 1) {
    if ((local_14 & 1) == 0) {
      local_9 = local_58[(int)local_14] + '\x05';
    }
    else {
      local_9 = local_58[(int)local_14] + -2;
    }
    fputc((int)local_9,local_28);
  }
  local_9 = local_41;
  fputc((int)local_41,local_28);
  fclose(local_28);
  fclose(local_20);
  return;
}
```

**Expected:** show the decompiled version of it.

### exploitation: Write a Python decoder

Let's write a small python script to re-create the flag:

```python
#!/usr/bin/python

with open("rev_this", 'rb') as f:
    encoded_flag = bytearray(f.read())

flag = ''
# for (local_10 = 0; local_10 < 8; local_10 = local_10 + 1) {
#    local_9 = local_58[local_10];
#    fputc((int)local_9,local_28);
# }
for local_10 in range(0,8):
    flag += chr(encoded_flag[local_10])

# for (local_14 = 8; (int)local_14 < 0x17; local_14 = local_14 + 1) {
#    if ((local_14 & 1) == 0) {
#       local_9 = local_58[(int)local_14] + '\x05';
#    }
#    else {
#       local_9 = local_58[(int)local_14] + -2;
#    }
#    fputc((int)local_9,local_28);
#  }
for local_14 in range(8, 0x17):
    if local_14 % 2 == 0:
        flag += chr(encoded_flag[local_14] - 5)
    else:
        flag += chr(encoded_flag[local_14] + 2)

# local_9 = local_41;
# fputc((int)local_41,local_28);
flag += chr(encoded_flag[0x17])
print(flag)
```

### flag_recovery: Get the flag

Then we run the script to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Reverse_cipher]
└─$ ./decode.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Reverse_Engineering/reverse_cipher.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/reverse_cipher.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
