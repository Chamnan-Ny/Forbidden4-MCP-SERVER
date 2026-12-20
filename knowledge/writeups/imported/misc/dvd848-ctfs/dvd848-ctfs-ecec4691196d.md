# Episode 1: Challenge 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E25D4CFB2C5CCE0`
> Repository: Dvd848/CTFs
> Original path: 2022_H4CK1NG_G00GL3/e01c02.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_H4CK1NG_G00GL3/e01c02.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022 H 4 CK 1 NG G 00 GL 3
**Difficulty:** 

## Description

Can you find a way to stop the hackers that encrypted your data? Hint: Find a way to switch it off. An executable was attached.

## Concept

Can you find a way to stop the hackers that encrypted your data? Hint: Find a way to switch it off. An executable was attached.

## Objective

Reproduce the documented solution for Episode 1: Challenge 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, gdb, ghidra

## Phases

### exploitation: Solution

Let's check the executable: Nothing happens. Let's open in in Ghidra and check the disassembly: Well, main is empty. What else do we have there? We can try and reverse all that, but from the looks of it, if we call print during runtime we might get some interesting output. Let's try to do that: If we access the URL fast enough, we get the flag. We can even pack it all into a single command:

```c
undefined8 main(void)
{
  return 0;
}
```

**Expected:** ┌──(user@kali)-[/media/…/h4ck1ng.google/EP001/Challenge_02/a]
└─$ ./wannacry

### exploitation: Solution (command 2)

Let's check the executable: Nothing happens. Let's open in in Ghidra and check the disassembly: Well, main is empty. What else do we have there? We can try and reverse all that, but from the looks of it, if we call print during runtime we might get some interesting output. Let's try to do that: If we access the URL fast enough, we get the flag. We can even pack it all into a single command:

```c
void print(void)
{
  char *__s;
  size_t sVar1;
  
  __s = (char *)correct_code();
  sVar1 = strlen(DOMAIN);
  write(1,DOMAIN,sVar1);
  sVar1 = strlen(__s);
  write(1,__s,sVar1);
  return;
}

undefined8 correct_code(void)

{
  long local_20;
  int local_14;
  int local_10;
  uint local_c;
  
  local_c = totp();
  local_10 = 0;
  for (local_14 = 0; local_14 > 6;
    local_10 = local_10 * 6 + (int)local_20;
  }
  return *(undefined8 *)(wordlist + (long)local_10 * 8);
}

void totp(void)
{
  undefined local_28 [19];
  byte local_15;
  undefined local_11 [8];
  byte local_9;
  
  time_now(local_11);
  sha1_hash(local_11,8,local_28);
  local_9 = local_15 & 0xf;
  extract31(local_28,local_9);
  return;
}

int extract31(long param_1,byte param_2) {/*...*/}
long count_ones(byte param_1) {/*...*/}
void sha1_hash(undefined8 param_1,undefined8 param_2,long param_3) {/*...*/}
```

**Expected:** ┌──(user@kali)-[/media/…/h4ck1ng.google/EP001/Challenge_02/a]
└─$ ./wannacry

### exploitation: Solution (command 3)

Let's check the executable: Nothing happens. Let's open in in Ghidra and check the disassembly: Well, main is empty. What else do we have there? We can try and reverse all that, but from the looks of it, if we call print during runtime we might get some interesting output. Let's try to do that: If we access the URL fast enough, we get the flag. We can even pack it all into a single command:

```bash
┌──(user@kali)-[/media/…/h4ck1ng.google/EP001/Challenge_02/a]
└─$ gdb -nx --silent ./wannacry
Reading symbols from ./wannacry...
(No debugging symbols found in ./wannacry)
(gdb) b main
Breakpoint 1 at 0x2f87a
(gdb) r
Starting program: /media/sf_CTFs/h4ck1ng.google/EP001/Challenge_02/a/wannacry

Breakpoint 1, 0x000055555558387a in main ()
(gdb) info functions ^print$
All functions matching regular expression "^print$":

Non-debugging symbols:
0x0000555555583817  print
(gdb) call ((void(*)())0x0000555555583817)()
https://wannacry-killswitch-dot-gweb-h4ck1ng-g00gl3.uc.r.appspot.com//spindle
```

**Expected:** ┌──(user@kali)-[/media/…/h4ck1ng.google/EP001/Challenge_02/a]
└─$ ./wannacry

## Source

- Repository: `Dvd848/CTFs`
- Path: `2022_H4CK1NG_G00GL3/e01c02.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_H4CK1NG_G00GL3/e01c02.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
