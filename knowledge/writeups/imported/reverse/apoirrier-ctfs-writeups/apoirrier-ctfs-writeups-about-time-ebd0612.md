# About Time

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86B567204117589E`
> Repository: apoirrier/CTFs-writeups
> Original path: TAMUCTF2020/Reversing/About time.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TAMUCTF2020/Reversing/About%20time.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** TAMUCTF 2020
**Difficulty:** 

## Description

Let's see if you can figure out this password.. Use the following command to connect to the server and interact with the binary! nc challenges.tamuctf.com 4321 Tha binary corresponding to the service is provided.

## Concept

Reproduce the documented solution for About Time and recover the flag.

## Objective

Reproduce the documented solution for About Time and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, file, ghidra

## Phases

### exploitation: Solution

Let's connect to the service. So we get the current time, an encrypted password, and we need to enter the password. We need to understand how the password is encrypted. Let's reverse the code using Ghidra. Ghidra doesn't recognize the main function, but there is an entry function calling FUN_001015c7, so we'll assume this is the main function. Its code is the following: Let's see in detail what this program does. First it sets an alarm in 5 seconds, and this alarm triggers FUN_00101569. This fun

```c
undefined8 FUN_001015c7(void)

{
  uint uVar1;
  int iVar2;
  time_t tVar3;
  size_t sVar4;
  long in_FS_OFFSET;
  int local_9c;
  int local_98;
  time_t local_90;
  tm *local_88;
  FILE *local_80;
  code *local_78 [3];
  char local_5d [5];
  char local_58 [56];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  signal(0xe,FUN_00101569);
  alarm(5);
  tVar3 = time((time_t *)0x0);
  srand((uint)tVar3);
  local_90 = time((time_t *)0x0);
  local_88 = localtime(&local_90);
  strftime(local_58,0x32,"%Y-%m-%dT%H:%M:%S%Z",local_88);
  strftime(local_5d,5,"%M",local_88);
  iVar2 = atoi(local_5d);
  iVar2 = iVar2 % 6;
  uVar1 = iVar2 + 2;
  DAT_00104100 = uVar1;
  local_80 = fopen("flag.txt","r");
  if (local_80 == (FILE *)0x0) {
    puts("Flag.txt not found. Exiting...");
  }
  else {
    fgets(&DAT_00104080,0x32,local_80);
    fclose(local_80);
    local_9c = 0;
    while( true ) {
      sVar4 = strlen(&DAT_00104080);
      if (sVar4  Encrypted password: %s\n",local_58,&DAT_001040c0);
    fflush(stdout);
    printf("Enter the password: ");
    fflush(stdout);
    fgets(&DAT_00104104,0x32,stdin);
    local_98 = 0;
    while( true ) {
      sVar4 = strlen(&DAT_00104104);
      if (sVar4 <= (ulong)(long)local_98) break;
      if ((&DAT_00104104)[local_98] == '\n') {
        (&DAT_00104104)[local_98] = 0;
      }
      local_98 = local_98 + 1;
    }
    (*local_78[(int)uVar1 % 3])(&DAT_00104104,(ulong)uVar1,local_78[(int)uVar1 % 3]);
    (*local_78[(iVar2 + 3) % 3])(&DAT_00104104,(ulong)uVar1,local_78[(iVar2 + 3) % 3]);
    (*local_78[(iVar2 + 4) % 3])(&DAT_00104104,(ulong)uVar1,local_78[(iVar2 + 4) % 3]);
    FUN_001014fb(&DAT_001040c0,&DAT_00104104);
  }
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return 0;
}
```

### exploitation: Solution (command 2)

Let's connect to the service. So we get the current time, an encrypted password, and we need to enter the password. We need to understand how the password is encrypted. Let's reverse the code using Ghidra. Ghidra doesn't recognize the main function, but there is an entry function calling FUN_001015c7, so we'll assume this is the main function. Its code is the following: Let's see in detail what this program does. First it sets an alarm in 5 seconds, and this alarm triggers FUN_00101569. This fun

```c
signal(0xe,FUN_00101569);
  alarm(5);
```

### exploitation: Solution (command 3)

Let's connect to the service. So we get the current time, an encrypted password, and we need to enter the password. We need to understand how the password is encrypted. Let's reverse the code using Ghidra. Ghidra doesn't recognize the main function, but there is an entry function calling FUN_001015c7, so we'll assume this is the main function. Its code is the following: Let's see in detail what this program does. First it sets an alarm in 5 seconds, and this alarm triggers FUN_00101569. This fun

```c
tVar3 = time((time_t *)0x0);
  srand((uint)tVar3);
  local_90 = time((time_t *)0x0);
  local_88 = localtime(&local_90);
  strftime(local_58,0x32,"%Y-%m-%dT%H:%M:%S%Z",local_88);
  strftime(local_5d,5,"%M",local_88);
  iVar2 = atoi(local_5d);
  iVar2 = iVar2 % 6;
  uVar1 = iVar2 + 2;
  DAT_00104100 = uVar1;
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TAMUCTF2020/Reversing/About time.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TAMUCTF2020/Reversing/About%20time.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
