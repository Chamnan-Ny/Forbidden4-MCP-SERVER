# BASEic CTF challenge writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-39412BBE5A1C79FC`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: RE/BASEic/writeup.md
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/BASEic/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

This was a challenge written by Tyler Waddell (brothersw on github)

## Concept

This was a challenge written by Tyler Waddell (brothersw on github)

## Objective

Reproduce the documented solution for BASEic CTF challenge writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction
- Solving
- Solving (command 2)
- Solving (command 3)

## Tools

ghidra

## Phases

### analysis: Introduction

The challenge description was: The goal was to make an easy base64 challenge.

**Expected:** The space base is in danger and we lost the key to get in!

### analysis: Solving

Popping the code into ghidra can show this at the entry point This is the defualt that gcc provides at the start of a program. FUN_001014d1 can be renamed to the main function. Cleaning up this function into pseudocode: With the 2 constants here, this looks like base64 and decoding gives the flag!

```c
void processEntry entry(undefined8 param_1,undefined8 param_2)

{
  undefined1 auStack_8 [8];
  
  __libc_start_main(FUN_001014d1,param_2,&stack0x00000008,0,0,param_1,auStack_8);
  do {
                    /* WARNING: Do nothing block with infinite loop */
  } while( true );
}
```

**Expected:** show this at the entry point This is the defualt that gcc provides at the start of a program.

### analysis: Solving (command 2)

Popping the code into ghidra can show this at the entry point This is the defualt that gcc provides at the start of a program. FUN_001014d1 can be renamed to the main function. Cleaning up this function into pseudocode: With the 2 constants here, this looks like base64 and decoding gives the flag!

```c
undefined8 FUN_001014d1(void)

{
  int iVar1;
  size_t sVar2;
  char *__s1;
  long in_FS_OFFSET;
  char local_56 [70];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  builtin_strncpy(local_56,"yX0I0NTM1fQ==",0xe);
  printf("What is the flag> ");
  __isoc99_scanf(&DAT_00102094,local_56 + 0xe);
  sVar2 = strlen(local_56 + 0xe);
  if (sVar2 == 0x16) {
    sVar2 = strlen(local_56 + 0xe);
    __s1 = (char *)FUN_001012c6(local_56 + 0xe,sVar2);
    iVar1 = strncmp(__s1,"c3Vue2MwdjNyMW5nX3V",0x13);
    if (iVar1 == 0) {
      sVar2 = strlen(local_56);
      iVar1 = strncmp(__s1 + 0x13,local_56,sVar2);
      if (iVar1 == 0) {
        puts("You got it, submit the flag!");
      }
      else {
        puts("Soo Close");
      }
    }
    else {
      puts("Closer");
    }
    free(__s1);
  }
  else {
    puts("You don\'t get the flag that easily");
  }
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return 0;
}
```

**Expected:** show this at the entry point This is the defualt that gcc provides at the start of a program.

### analysis: Solving (command 3)

Popping the code into ghidra can show this at the entry point This is the defualt that gcc provides at the start of a program. FUN_001014d1 can be renamed to the main function. Cleaning up this function into pseudocode: With the 2 constants here, this looks like base64 and decoding gives the flag!

Documented artifact:
const2 = c3Vue2MwdjNyMW5nX3V
main() {
    const1 = yX0I0NTM1fQ==
    scanf("%40s", input)
    if len(input) == 0x16 {
        transformed = magic_tranform(input, len(input))
        if tranformed[1st half] == const2 {
            if tranformed[2nd half] == const 1 {
                print("You got it, submit the flag!")
            } else {
                print("Soo Close")
            }
        } else {
            print("Closer")
        }
    } else {
        print("You don't get the flag that easily")
    }
}

**Expected:** show this at the entry point This is the defualt that gcc provides at the start of a program.

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `RE/BASEic/writeup.md`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/BASEic/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
