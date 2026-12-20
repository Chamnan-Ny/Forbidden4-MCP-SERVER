---
id: picoctf-2022-unpackme-upx-unpacking
name: picoCTF 2022 — unpackme (UPX unpacking)
description: # unpackme - Challenge information - Solution - References ## Challenge information Challenge link: https://learn.cylabacademy.org/library/313 ## Solution ### Basic file anaöysis We start by analysing the given file We can confirm that the binary is packed with UPX. ### Unpack the binary This packing is reversible and we can unpack the binary with `upx -d`. The unpacking is done "in place" and the original file is overwritten unless we add `-o ` to unpack to a new file. ### Grep for the flag Before we do any more analysis, we should check if the flag is available in plaintext in the unpacked b
category: reverse
triggers: [picoctf 2022 unpackme upx unpacking, challenge information, solution, basic file ana ysis, unpack the binary, grep for the flag, do a test run of the binary, decompile the binary in ghidra, get the flag, picoctf]
tools: [IDA]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: cajac-picoctf-writeups-b68072060df0
source_type: technique
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# picoCTF 2022 — unpackme (UPX unpacking)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `cajac-picoctf-writeups-b68072060df0.json` (`TECH-E4161E4E3151BC69`)
**Source validation:** `imported`

## When to use

- picoCTF 2022 — unpackme (UPX unpacking)
- Challenge information
- Solution
- Basic file anaöysis
- Unpack the binary
- Grep for the flag
- Do a test run of the binary
- Decompile the binary in Ghidra
- Get the flag

## Steps

### 1. Basic file anaöysis

We start by analysing the given file We can confirm that the binary is packed with UPX.

```python
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ file unpackme-upx                         
unpackme-upx: ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, no section header

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ strings -n 8 unpackme-upx                    
/@ _x/Ch#/P
AWAVAUATU
<---snip--->
PROT_EXEC|PROT_WRITE failed.
$Info: This file is packed with the UPX executable packer http://upx.sf.net $
$Id: UPX 3.95 Copyright (C) 1996-2018 the UPX Team. All Rights Reserved. $
/proc/self/exe
GCC: (Ubuntu 9.4.0-1u
<---snip--->
y%7-id`j
0Op! _O.v

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$
```

**Expected:** Produce the intermediate result described in this section.

### 2. Unpack the binary

This packing is reversible and we can unpack the binary with `upx -d`. The unpacking is done "in place" and the original file is overwritten unless we add `-o ` to unpack to a new file.

```python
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

**Expected:** Produce the intermediate result described in this section.

### 3. Grep for the flag

Before we do any more analysis, we should check if the flag is available in plaintext in the unpacked binary. Nope, not that easy.

```python
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ strings -n 8 unpacked | grep picoCTF
```

**Expected:** Produce the intermediate result described in this section.

### 4. Do a test run of the binary

Let's also run the binary to learn more about it I guess the flag is printed if we select the right number.

```python
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ ./unpacked 
What's my favorite number? 4711
Sorry, that's not it!
```

**Expected:** Produce the intermediate result described in this section.

### 5. Decompile the binary in Ghidra

Now the reversing really starts and we decompile the binary in Ghidra. Import the file and analyze it with the default settings. Then double-click on the `main` function to show the decompiled version of it. We can see that if the numer is `0xb83cb` (which is decimal 754635) the flag is decoded and printed.

```python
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

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ python -c "print(0xb83cb)"        
754635
```

**Expected:** Produce the intermediate result described in this section.

### 6. Get the flag

Now that we know the favorite number, we run the binary again to get the flag For additional information, please see the references below.

```python
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/unpackme]
└─$ ./unpacked                
What's my favorite number? 754635
<REDACTED_FLAG>
```

**Expected:** Produce the intermediate result described in this section.

## Placeholders to review

`LSB`, `GNU`, `AWAVAUATU`, `PROT_EXEC`, `PROT_WRITE`, `UPX`, `GCC`, `FILE`, `WARNING`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
