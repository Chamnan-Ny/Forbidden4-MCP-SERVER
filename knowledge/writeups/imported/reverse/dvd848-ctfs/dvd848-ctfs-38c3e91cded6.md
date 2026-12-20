# Patches' Punches

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-783E8A46C6676528`
> Repository: Dvd848/CTFs
> Original path: 2019_SunshineCTF/Patches_Punches.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_SunshineCTF/Patches_Punches.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2019 SunshineCTF
**Difficulty:** 

## Description

That moment when you go for a body slam and you realize you jump too far. Adjust your aim, and you'll crush this challenge! A binary file was attached.

## Concept

That moment when you go for a body slam and you realize you jump too far. Adjust your aim, and you'll crush this challenge! A binary file was attached.

## Objective

Reproduce the documented solution for Patches' Punches and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

strings, file, ghidra, radare2

## Phases

### exploitation: Solution

Let's run the file: Not much there. If we jumped over the flag though, it might be available via strings: The flag seems encrypted, but there is hope - There's a string that hints that it is supposed to print the flag. Let's open the binary with Ghidra. The decompilation of main shows: There's not much to work with here. However, the disassembly is much longer than what we are seeing (pasted from radare2 since it supports text mode): It turns out that by default, Ghidra removes unreachable code

```bash
root@kali:/media/sf_CTFs/sunshine/Patches_Punches# strings patches
...
Hurray the flag is %s
Woah there! you jumped over the flag.
;*2$"
zyq|Xu3Px~_{Uo}TmfUq2E3piVtJ2nf!}
...
```

**Expected:** root@kali:/media/sf_CTFs/sunshine/Patches_Punches# ./patches
Woah there! you jumped over the flag.
...
[0x0000051d]> VV @ main (nodes 7 edges 8 zoom 100%) BB-NORM mouse:canvas-y mov-speed:5
                                         .-----------------------------------------------.
                                         |  0x51d                                        |
                                         | (fcn) main 169                                |
                                         |   main (int argc, char **argv, char **envp);  |
                                         | ; var unsigned int local_10h @ ebp-0x10       |
                                         | ; var signed int local_ch @ ebp-0xc           |
                                         | ; var int local_8h @ ebp-0x8                  |
                                         | ; arg int arg_4h @ esp+0x4                    |
                                         | lea ecx, [arg_4h]                             |
                                         | and esp, 0xfffffff0                           |
   
...
root@kali:/media/sf_CTFs/sunshine/Patches_Punches# ./patches2.bin
Segmentation fault
...
[0x

### exploitation: Solution (command 2)

Let's run the file: Not much there. If we jumped over the flag though, it might be available via strings: The flag seems encrypted, but there is hope - There's a string that hints that it is supposed to print the flag. Let's open the binary with Ghidra. The decompilation of main shows: There's not much to work with here. However, the disassembly is much longer than what we are seeing (pasted from radare2 since it supports text mode): It turns out that by default, Ghidra removes unreachable code

```c
/* WARNING: Removing unreachable block (ram,0x00010546) */
/* WARNING: Removing unreachable block (ram,0x00010580) */
/* WARNING: Removing unreachable block (ram,0x0001054f) */
/* WARNING: Removing unreachable block (ram,0x00010586) */

undefined4 main(undefined1 param_1)

{
  int iVar1;
  
  iVar1 = __x86.get_pc_thunk.ax();
  printf((char *)(iVar1 + 0x134));
  return 0;
}
```

**Expected:** root@kali:/media/sf_CTFs/sunshine/Patches_Punches# ./patches
Woah there! you jumped over the flag.
...
[0x0000051d]> VV @ main (nodes 7 edges 8 zoom 100%) BB-NORM mouse:canvas-y mov-speed:5
                                         .-----------------------------------------------.
                                         |  0x51d                                        |
                                         | (fcn) main 169                                |
                                         |   main (int argc, char **argv, char **envp);  |
                                         | ; var unsigned int local_10h @ ebp-0x10       |
                                         | ; var signed int local_ch @ ebp-0xc           |
                                         | ; var int local_8h @ ebp-0x8                  |
                                         | ; arg int arg_4h @ esp+0x4                    |
                                         | lea ecx, [arg_4h]                             |
                                         | and esp, 0xfffffff0                           |
   
...
root@kali:/media/sf_CTFs/sunshine/Patches_Punches# ./patches2.bin
Segmentation fault
...
[0x

### exploitation: Solution (command 3)

Let's run the file: Not much there. If we jumped over the flag though, it might be available via strings: The flag seems encrypted, but there is hope - There's a string that hints that it is supposed to print the flag. Let's open the binary with Ghidra. The decompilation of main shows: There's not much to work with here. However, the disassembly is much longer than what we are seeing (pasted from radare2 since it supports text mode): It turns out that by default, Ghidra removes unreachable code

```c
undefined4 main(undefined1 param_1)

{
  int iVar1;
  int local_14;
  
  iVar1 = __x86.get_pc_thunk.ax();
  if (true) {
    printf((char *)(iVar1 + 0x134));
  }
  else {
    local_14 = 0;
    while (local_14 < 0x1f) {
      *(char *)(local_14 + iVar1 + 0x1b6c) =
           *(char *)(local_14 + iVar1 + 0x1b6c) -
           (char)*(undefined4 *)(iVar1 + 0x1aec + local_14 * 4);
      local_14 = local_14 + 1;
    }
    printf((char *)(iVar1 + 0x11c),iVar1 + 0x1b6c);
  }
  return 0;
}
```

**Expected:** root@kali:/media/sf_CTFs/sunshine/Patches_Punches# ./patches
Woah there! you jumped over the flag.
...
[0x0000051d]> VV @ main (nodes 7 edges 8 zoom 100%) BB-NORM mouse:canvas-y mov-speed:5
                                         .-----------------------------------------------.
                                         |  0x51d                                        |
                                         | (fcn) main 169                                |
                                         |   main (int argc, char **argv, char **envp);  |
                                         | ; var unsigned int local_10h @ ebp-0x10       |
                                         | ; var signed int local_ch @ ebp-0xc           |
                                         | ; var int local_8h @ ebp-0x8                  |
                                         | ; arg int arg_4h @ esp+0x4                    |
                                         | lea ecx, [arg_4h]                             |
                                         | and esp, 0xfffffff0                           |
   
...
root@kali:/media/sf_CTFs/sunshine/Patches_Punches# ./patches2.bin
Segmentation fault
...
[0x

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_SunshineCTF/Patches_Punches.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_SunshineCTF/Patches_Punches.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
