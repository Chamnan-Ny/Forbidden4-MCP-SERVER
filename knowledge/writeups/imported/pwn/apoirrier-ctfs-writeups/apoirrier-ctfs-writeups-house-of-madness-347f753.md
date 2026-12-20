# House of Madness

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F583B86BDDBB906F`
> Repository: apoirrier/CTFs-writeups
> Original path: AUCTF2020/PWN/HouseofMadness.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/PWN/HouseofMadness.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** AUCTF 2020
**Difficulty:** 

## Description

Welcome to the House of Madness. Can you pwn your way to the keys to get the relic? nc challenges.auctf.com 30012 Note: ASLR is disabled for this challenge The corresponding binary is given.

## Concept

Reproduce the documented solution for House of Madness and recover the flag.

## Objective

Reproduce the documented solution for House of Madness and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, pwntools, gdb, strings, file, ghidra

## Phases

### exploitation: Solution

Let's connect to the server and play a little bit with the game. We can enter rooms, get information about them. Most rooms are uninteresting, except room 4, which allow us to enter input and echoes it back. Plus when trying to quit the game, it prompts us to try to enter Stephen in room 4, and then we get to a hidden room, where we can also give an input. Let's reverse the binary with Ghidra to find vulnerabilities. Most functions behave as they should, and there are no input vulnerabilities su

```c
void room4(void)
{
  int iVar1;
  char local_2c [16];
  char local_1c [20];
  
  puts("Wow this room is special. It echoes back what you say!");
  while( true ) {
    if (unlockHiddenRoom4 != '\0') {
      puts("Welcome to the hidden room! Good Luck");
      printf("Enter something: ");
      gets(local_1c);
      return;
    }
    printf("Press Q to exit: ");
    fgets(local_2c,0x10,stdin);
    remove_newline(local_2c);
    printf("\tYou entered \'%s\'\n",local_2c);
    iVar1 = strcmp(local_2c,"Q");
    if (iVar1 == 0) break;
    iVar1 = strcmp(local_2c,"Stephen");
    if (iVar1 == 0) {
      unlockHiddenRoom4 = '\x01';
    }
  }
  return;
}
```

**Expected:** We see a function get_flag, so let's jump there with our buffer overflow.

### exploitation: Solution (command 2)

Let's connect to the server and play a little bit with the game. We can enter rooms, get information about them. Most rooms are uninteresting, except room 4, which allow us to enter input and echoes it back. Plus when trying to quit the game, it prompts us to try to enter Stephen in room 4, and then we get to a hidden room, where we can also give an input. Let's reverse the binary with Ghidra to find vulnerabilities. Most functions behave as they should, and there are no input vulnerabilities su

```c
void get_flag(void)
{
  int iVar1;
  char local_60 [64];
  FILE *local_20;
  
  local_20 = fopen("flag.txt","r");
  if (local_20 == (FILE *)0x0) {
    puts("\'flag.txt\' missing in the current directory!");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if ((((key1 != '\0') && (key2 != '\0')) && (iVar1 = strcmp(key3,"Dormammu"), iVar1 == 0)) &&
     ((key4._4_4_ ^ 0x537472 | (uint)key4 ^ 0x616e6765) == 0)) {
    fgets(local_60,0x40,local_20);
    printf("Damn you beat the house: %s\n",local_60);
    return;
  }
  if (((key1 != '\0') && (key2 != '\0')) && (iVar1 = strcmp(key3,"Dormammu"), iVar1 == 0)) {
    printf("Surrender, Stephen. Surrender to the reverser");
    return;
  }
  if ((key1 == '\0') || (key2 == '\0')) {
    printf("It\'s not going to be that easy. Come on");
  }
  else {
    puts("You think you are ready? You are ready when the relic decides you are ready.");
  }
  return;
}
```

**Expected:** We see a function get_flag, so let's jump there with our buffer overflow.

### exploitation: Solution (command 3)

Let's connect to the server and play a little bit with the game. We can enter rooms, get information about them. Most rooms are uninteresting, except room 4, which allow us to enter input and echoes it back. Plus when trying to quit the game, it prompts us to try to enter Stephen in room 4, and then we get to a hidden room, where we can also give an input. Let's reverse the binary with Ghidra to find vulnerabilities. Most functions behave as they should, and there are no input vulnerabilities su

```c
void get_key1(int param_1)
{
  int iVar1;
  
  iVar1 = __x86.get_pc_thunk.ax();
  if ((*(char *)(iVar1 + 0x296b) == '\x01') || (param_1 != -0x1123f22)) {
    if (*(char *)(iVar1 + 0x296b) == '\x01') {
      if (*(char *)(iVar1 + 0x296b) == '\0') {
        puts((char *)(iVar1 + 0xcf6));
      }
      else {
        puts((char *)(iVar1 + 0xcd9));
      }
    }
    else {
      puts((char *)(iVar1 + 0xc76));
    }
  }
  else {
    *(undefined *)(iVar1 + 0x296c) = 1;
  }
  return;
}

void get_key2(void)
{
  int iVar1;
  
  if ((key1 != '\x01') && (iVar1 = strcmp(key3,"Dormammu"), iVar1 == 0)) {
    key2 = 1;
    return;
  }
  puts("Need to get the right keys. Reverse the house harder");
  return;
}

void set_key4(void)
{
  int iVar1;
  
  if ((((isInRoom != '\x01') && (key1 != '\0')) && (key2 != '\0')) &&
     (iVar1 = strcmp(key3,"Dormammu"), iVar1 == 0)) {
    key4._0_4_ = 0x616e6765;
    key4._4_4_ = 0x537472;
    return;
  }
  puts("Need to get the right keys. Reverse the house harder");
  return;
}

void AAsDrwEk(void)
{
  int iVar1;
  
  iVar1 = __x86.get_pc_thunk.ax();
  *(int *)(iVar1 + 0x286b) = iVar1 + 0xc40;
  return;
}
```

**Expected:** We see a function get_flag, so let's jump there with our buffer overflow.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AUCTF2020/PWN/HouseofMadness.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/PWN/HouseofMadness.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
