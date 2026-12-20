# Roulette

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D90A491227AAFAF0`
> Repository: Dvd848/CTFs
> Original path: 2021_Matrix/Roulette.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Matrix/Roulette.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** 2021 Matrix
**Difficulty:** 

## Description

nc challenges.ctfd.io 30426 A binary file was attached.

## Concept

nc challenges.ctfd.io 30426 A binary file was attached.

## Objective

Reproduce the documented solution for Roulette and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, pwntools, file, ghidra

## Phases

### exploitation: Solution

Let's run the attached binary: So this looks like a standard roulette game, where we need to guess the number that will turn up. Let's open Ghidra and see what we're dealing with under the hood: The decompilation output reveals much more than was obvious from the UI. First, we see that instead of entering a number of games between 1 and 2, we can also enter an additional value of -1 (represented as 0xffffffffffffffff in two's complement) in order to receive a practically infinite number of games

```bash
root@kali:/media/sf_CTFs/matrix/Roulette# ./roulette.bin
Welcome to Casino Royal
This is a roulette game
You have 1 point to start with.
How many games would you like to play(Up to 2)?
1
Choose your bet (1-36)
17
num is : 29
The house always wins... Bye!
```

**Expected:** root@kali:/media/sf_CTFs/matrix/Roulette# python3 exploit.py
[*] '/media/sf_CTFs/matrix/Roulette/roulette.bin'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      PIE enabled
[+] Opening connection to challenges.ctfd.io on port 30426: Done
[*] Sending bet: 202009
[*] Seed: 1613943855
[*] Sending bet: 18
[*] Sending bet: 20
[*] Sending bet: 25
[*] Sending bet: 12
[*] Sending bet: 35
[+] Receiving all data: Done (55B)
[*] Closed connection to challenges.ctfd.io port 30426
You Won!
 The Flag is: <REDACTED_FLAG>

### exploitation: Solution (command 2)

Let's run the attached binary: So this looks like a standard roulette game, where we need to guess the number that will turn up. Let's open Ghidra and see what we're dealing with under the hood: The decompilation output reveals much more than was obvious from the UI. First, we see that instead of entering a number of games between 1 and 2, we can also enter an additional value of -1 (represented as 0xffffffffffffffff in two's complement) in order to receive a practically infinite number of games

```c
int genrate_random_number(int param_1,int param_2)
{
  int iVar1;
  
  iVar1 = rand();
  return param_1 + iVar1 % ((param_2 - param_1) + 1);
}

undefined8 main(void)
{
  int rand_num;
  int res1;
  int res2;
  ssize_t sVar1;
  uint bet;
  ulong num_games;
  int local_3c;
  long time_seed;
  uint expected_num;
  undefined4 local_2c;
  uint *p_points;
  undefined8 local_20;
  char *p_command;
  int i;
  
  p_command = (char *)0x0;
  local_20 = 0;
  p_points = (uint *)0x0;
  local_2c = 0;
  num_games = 2;
  bet = 0;
  expected_num = 0;
  time_seed = 0;
  p_points = (uint *)malloc(4);
  *p_points = 1;
  time_seed = time((time_t *)0x0);
  srand((uint)time_seed);
  rand_num = genrate_random_number(1000,10000);
  time_seed = time_seed + rand_num;
  srand((uint)time_seed);
  fflush(stdout);
  puts("Welcome to Casino Royal");
  fflush(stdout);
  printf("This is a roulette game\nYou have %d point to start with.\n",(ulong)*p_points);
  fflush(stdout);
  puts("How many games would you like to play(Up to 2)?");
  fflush(stdout);
  res1 = __isoc99_scanf(&DAT_00102090,&num_games);
  if (res1 == 1) {
    fflush(stdin);
    if ((num_games < 3) || (num_games == 0xffffffffffffffff)) {
      i = 0;
      while ((ulong)(long)i < num_games) {
        puts("Choose your bet (1-36)");
        fflush(stdout);
        res2 = __isoc99_scanf(&DAT_001020f1,&bet);
        if (res2 != 1) {
          printf("Something went wrong!");
          fflush(stdout);
        }
        fflush(stdin);
        if (((int)bet < 1) || (36 < (int)bet)) {
          if (bet == 202009) {
            puts(
                "Please enter your command (it will be printed to make sure you entered the right one):"
                );
            fflush(stdout);
            p_command = (char *)malloc(0x40);
            sVar1 = read(0,p_command,0x40);
            local_3c = (int)sVar1;
            fflush(stdout);
            if (local_3c == -1) {
              puts("something went wrong with your command");
              fflush(stdout);
            }
            printf(p_command);
            fflush(stdout);
            free(p_command);
            goto LAB_00101588;
          }
          puts("Bet is out of range... choose another");
          fflush(stdout);
        }
        else {
          expected_num = genrate_random_number(1,0x24);
          printf("num is : %d\n",(ulong)expected_num);
          fflush(stdout);
          if (expected_num != bet) {
            puts("The house always wins... Bye!");
            fflush(stdout);
            free(p_points);
            return 0;
          }
          *p_points = *p_points * 0x24;
          printf("You won this round\nPoints: %d\n",(ulong)*p_points);
          fflush(stdout);
LAB_00101588:
          if (10000000 < (int)*p_points) {
            free(p_points);
            puts("You Won!\n The Flag is: <REDACTED_FLAG>");
            fflush(stdout);
            return 0;
          }
        }
        i = i + 1;
      }
    }
    else {
      puts("You\'re trying to trick me! I\'m leaving...");
      fflush(stdout);
    }
  }
  else {
    puts("Something went wrong!");
    fflush(stdout);
  }
  return 0;
}
```

**Expected:** root@kali:/media/sf_CTFs/matrix/Roulette# python3 exploit.py
[*] '/media/sf_CTFs/matrix/Roulette/roulette.bin'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      PIE enabled
[+] Opening connection to challenges.ctfd.io on port 30426: Done
[*] Sending bet: 202009
[*] Seed: 1613943855
[*] Sending bet: 18
[*] Sending bet: 20
[*] Sending bet: 25
[*] Sending bet: 12
[*] Sending bet: 35
[+] Receiving all data: Done (55B)
[*] Closed connection to challenges.ctfd.io port 30426
You Won!
 The Flag is: <REDACTED_FLAG>

### exploitation: Solution (command 3)

Let's run the attached binary: So this looks like a standard roulette game, where we need to guess the number that will turn up. Let's open Ghidra and see what we're dealing with under the hood: The decompilation output reveals much more than was obvious from the UI. First, we see that instead of entering a number of games between 1 and 2, we can also enter an additional value of -1 (represented as 0xffffffffffffffff in two's complement) in order to receive a practically infinite number of games

```c
if (bet == 202009) {
    puts(
        "Please enter your command (it will be printed to make sure you entered the right one):"
        );
    fflush(stdout);
    p_command = (char *)malloc(0x40);
    sVar1 = read(0,p_command,0x40);
    local_3c = (int)sVar1;
    fflush(stdout);
    if (local_3c == -1) {
        puts("something went wrong with your command");
        fflush(stdout);
    }
    printf(p_command);
    fflush(stdout);
    free(p_command);
    goto LAB_00101588;
}
```

**Expected:** root@kali:/media/sf_CTFs/matrix/Roulette# python3 exploit.py
[*] '/media/sf_CTFs/matrix/Roulette/roulette.bin'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      PIE enabled
[+] Opening connection to challenges.ctfd.io on port 30426: Done
[*] Sending bet: 202009
[*] Seed: 1613943855
[*] Sending bet: 18
[*] Sending bet: 20
[*] Sending bet: 25
[*] Sending bet: 12
[*] Sending bet: 35
[+] Receiving all data: Done (55B)
[*] Closed connection to challenges.ctfd.io port 30426
You Won!
 The Flag is: <REDACTED_FLAG>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Matrix/Roulette.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Matrix/Roulette.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
