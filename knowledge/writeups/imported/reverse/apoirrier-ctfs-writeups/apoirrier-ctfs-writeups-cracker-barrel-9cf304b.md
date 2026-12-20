# Cracker Barrel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5336A3E20CE04B4F`
> Repository: apoirrier/CTFs-writeups
> Original path: AUCTF2020/Reversing/Cracker_Barrel.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Reversing/Cracker_Barrel.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** AUCTF 2020
**Difficulty:** 

## Description

I found a USB drive under the checkers board at cracker barrel. My friends told me not to plug it in but surely nothing bad is on it? I found this file, but I can't seem to unlock it's secrets. Can you help me out? Also.. once you think you've got it I think you should try to connect to challenges.auctf.com at port 30000 not sure what that means, but it written on the flash drive.. A binary is given.

## Concept

Reproduce the documented solution for Cracker Barrel and recover the flag.

## Objective

Reproduce the documented solution for Cracker Barrel and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file, ghidra

## Phases

### exploitation: Solution

When we connect to challenges.auctf.com:30000, we are asked for a key. Let's reverse the binary with Ghidra. The main function just calls check, and if doesn't return 0 it prints the flag. The check function takes three inputs, and checks them using check_i functions with i from 1 to 3. check_1 checks if the input is starwars. check_2 reads the string backwards and verifies if it is si siht egassem terces. check_3 takes the input, adds 2 and xors the result with 0x14, then verifies if this is eq

```c
ulong main(void)
{
  int iVar1;
  
  setvbuf(stdout,(char *)0x0,2,0);
  iVar1 = check();
  if (iVar1 == 0) {
    puts("That\'s not it!");
  }
  else {
    print_flag();
  }
  return (ulong)(iVar1 == 0);
}
```

**Expected:** return 0 it prints the flag.

### exploitation: Solution (command 2)

When we connect to challenges.auctf.com:30000, we are asked for a key. Let's reverse the binary with Ghidra. The main function just calls check, and if doesn't return 0 it prints the flag. The check function takes three inputs, and checks them using check_i functions with i from 1 to 3. check_1 checks if the input is starwars. check_2 reads the string backwards and verifies if it is si siht egassem terces. check_3 takes the input, adds 2 and xors the result with 0x14, then verifies if this is eq

```c
undefined8 check(void)
{
  int iVar1;
  undefined8 uVar2;
  long in_FS_OFFSET;
  char local_2018 [8200];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  puts("Give me a key!");
  fgets(local_2018,0x2000,stdin);
  remove_newline(local_2018);
  iVar1 = check_1(local_2018);
  if (iVar1 != 0) {
    puts("You have passed the first test! Now I need another key!");
    fgets(local_2018,0x2000,stdin);
    remove_newline(local_2018);
    iVar1 = check_2(local_2018);
    if (iVar1 != 0) {
      puts("Nice work! You\'ve passes the second test, we aren\'t done yet!");
      fgets(local_2018,0x2000,stdin);
      remove_newline(local_2018);
      iVar1 = check_3(local_2018);
      if (iVar1 != 0) {
        puts("Congrats you finished! Here is your flag!");
        uVar2 = 1;
        goto LAB_00101450;
      }
    }
  }
  uVar2 = 0;
LAB_00101450:
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return uVar2;
}
```

**Expected:** return 0 it prints the flag.

### exploitation: Solution (command 3)

When we connect to challenges.auctf.com:30000, we are asked for a key. Let's reverse the binary with Ghidra. The main function just calls check, and if doesn't return 0 it prints the flag. The check function takes three inputs, and checks them using check_i functions with i from 1 to 3. check_1 checks if the input is starwars. check_2 reads the string backwards and verifies if it is si siht egassem terces. check_3 takes the input, adds 2 and xors the result with 0x14, then verifies if this is eq

```c
undefined8 check_1(char *param_1)
{
  int iVar1;
  undefined8 uVar2;
  
  iVar1 = strcmp(param_1,"starwars");
  if (iVar1 == 0) {
    iVar1 = strcmp(param_1,"startrek");
    if (iVar1 == 0) {
      uVar2 = 0;
    }
    else {
      uVar2 = 1;
    }
  }
  else {
    uVar2 = 0;
  }
  return uVar2;
}
```

**Expected:** return 0 it prints the flag.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AUCTF2020/Reversing/Cracker_Barrel.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Reversing/Cracker_Barrel.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
