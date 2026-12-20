# Crackme1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8A4AA3519CBE702`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/TryHackMe/ReversingELF/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/ReversingELF/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** TryHackMe
**Difficulty:** 

## Description

The relevent functions when decompiled with the o key are here: the argument is passed to a compare_pwd function from there, it looks like it is compared to the output of a get_pwd function luckily, this is running locally, so let's use gdb to get the password

## Concept

The relevent functions when decompiled with the o key are here: the argument is passed to a compare_pwd function from there, it looks like it is compared to the output of a get_pwd function luckily, this is running locally, so let's use gdb to get the password

## Objective

Reproduce the documented solution for Crackme1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ghidra

## Tools

python, gdb, strings, file, ghidra

## Phases

### analysis: ghidra

The relevent functions when decompiled with the o key are here: the argument is passed to a compare_pwd function from there, it looks like it is compared to the output of a get_pwd function luckily, this is running locally, so let's use gdb to get the password

```c
void get_pwd(long param_1)

{
  int local_c;
  
  local_c = -1;
  while (local_c = local_c + 1, *(char *)(param_1 + local_c) != '\0') {
    *(byte *)(local_c + param_1) = *(byte *)(param_1 + local_c) ^ 0x24;
  }
  return;
}

void compare_pwd(char *param_1)

{
  int iVar1;
  long in_FS_OFFSET;
  undefined8 local_28;
  undefined8 local_20;
  undefined2 local_18;
  undefined local_16;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_28 = 0x7b175614497b5d49;
  local_20 = 0x547b175651474157;
  local_18 = 0x4053;
  local_16 = 0;
  get_pwd(&local_28);
  puts("THIS IS ME");
  puts(local_28);
  iVar1 = strcmp((char *)&local_28,param_1);
  if (iVar1 == 0) {
    puts("password OK");
  }
  else {
    printf("password \"%s\" not OK\n",param_1);
  }
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}

undefined8 main(int param_1,undefined8 *param_2)

{
  if (param_1 == 2) {
    compare_pwd(param_2[1]);
  }
  else {
    printf("Usage : %s password\nThis time the string is hidden and we used strcmp\n",*param_2);
  }
  return 0;
}

}
```

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/TryHackMe/ReversingELF/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/ReversingELF/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
