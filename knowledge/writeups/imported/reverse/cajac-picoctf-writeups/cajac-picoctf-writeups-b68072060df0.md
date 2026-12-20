# unpackme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4161E4E3151BC69`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Reverse_Engineering/unpackme.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/unpackme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/313

## Concept

Challenge link: https://learn.cylabacademy.org/library/313

## Objective

Reproduce the documented solution for unpackme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Basic file anaöysis
- Unpack the binary
- Grep for the flag

## Tools

python, strings, file, john, ghidra

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/313

**Expected:** Level: Medium
Points: 300
Tags: picoCTF 2022, Reverse Engineering, binary, packed
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you get the flag?

Reverse engineer this binary.
 
Hints:
1. What is UPX?

### analysis: Basic file anaöysis

We start by analysing the given file We can confirm that the binary is packed with UPX.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ file unpackme-upx
unpackme-upx: ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, no section header

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ strings -n 8 unpackme-upx
/@ _x/Ch#/P
AWAVAUATU

PROT_EXEC|PROT_WRITE failed.
$Info: This file is packed with the UPX executable packer http://upx.sf.net $
$Id: UPX 3.95 Copyright (C) 1996-2018 the UPX Team. All Rights Reserved. $
/proc/self/exe
GCC: (Ubuntu 9.4.0-1u

y%7-id`j
0Op! _O.v

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$
```

### analysis: Unpack the binary

This packing is reversible and we can unpack the binary with upx -d. The unpacking is done "in place" and the original file is overwritten unless we add -o to unpack to a new file.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ upx -d -o unpacked unpackme-upx
                       Ultimate Packer for eXecutables
                          Copyright (C) 1996 - 2024
UPX 4.2.4       Markus Oberhumer, Laszlo Molnar & John Reiser    May 9th 2024

        File size         Ratio      Format      Name
   --------------------   ------   -----------   -----------
   1006445 <-    379188   37.68%   linux/amd64   unpacked

Unpacked 1 file.

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ file unpacked
unpacked: ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, BuildID[sha1]=b3d946c8b87ae1fd475e5dfbaa614d5f5b0006e9, for GNU/Linux 3.2.0, not stripped
```

### flag_recovery: Grep for the flag

Before we do any more analysis, we should check if the flag is available in plaintext in the unpacked binary. Nope, not that easy.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ strings -n 8 unpacked | grep picoCTF
```

### analysis: Do a test run of the binary

Let's also run the binary to learn more about it I guess the flag is printed if we select the right number.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ ./unpacked
What's my favorite number? 4711
Sorry, that's not it!
```

### analysis: Decompile the binary in Ghidra

Now the reversing really starts and we decompile the binary in Ghidra. Import the file and analyze it with the default settings. Then double-click on the main function to show the decompiled version of it. We can see that if the numer is 0xb83cb (which is decimal 754635) the flag is decoded and printed.

```c
undefined8 main(void)

{
  long in_FS_OFFSET;
  int local_44;
  char *local_40;
  undefined8 local_38;
  undefined8 local_30;
  undefined8 local_28;
  undefined4 local_20;
  undefined2 local_1c;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_38 = 0x4c75257240343a41;
  local_30 = 0x30623e306b6d4146;
  local_28 = 0x3532666630486637;
  local_20 = 0x36665f60;
  local_1c = 0x4e;
  printf("What\'s my favorite number? ");
  __isoc99_scanf(&DAT_004b3020,&local_44);
  if (local_44 == 0xb83cb) {
    local_40 = (char *)rotate_encrypt(0,&local_38);
    fputs(local_40,(FILE *)stdout);
    putchar(10);
    free(local_40);
  }
  else {
    puts("Sorry, that\'s not it!");
  }
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return 0;
}
```

**Expected:** show the decompiled version of it.

### analysis: Decompile the binary in Ghidra (command 2)

Now the reversing really starts and we decompile the binary in Ghidra. Import the file and analyze it with the default settings. Then double-click on the main function to show the decompiled version of it. We can see that if the numer is 0xb83cb (which is decimal 754635) the flag is decoded and printed.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ python -c "print(0xb83cb)"
754635
```

**Expected:** show the decompiled version of it.

### flag_recovery: Get the flag

Now that we know the favorite number, we run the binary again to get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ ./unpacked
What's my favorite number? 754635
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Reverse_Engineering/unpackme.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/unpackme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
