# Time's Up, For the Last Time!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11D6E00BA8D443C6`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/Times_Up_For_the_Last_Time.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/Times_Up_For_the_Last_Time.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

You've solved things fast. You've solved things faster! Now do the impossible.

## Concept

You've solved things fast. You've solved things faster! Now do the impossible.

## Objective

Reproduce the documented solution for Time's Up, For the Last Time! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

gdb, file, ghidra, strace

## Phases

### exploitation: Solution:

This is the follow-up for Time's Up, Again!. Let's run the attached file: We got a mathematical expression (with new and weird operators), and shortly after, the program got killed by an alarm. How long is the alarm? Let's use strace to see: 10 uSeconds? There's nothing really we can do in such a short period. There must be a workaround. Searching for methods to disable an alarm(), a repository named preeny surfaces. Preeny helps you pwn noobs by making it easier to interact with services locall

```bash
root@kali:/media/sf_CTFs/pico/Times_Up_For_the_Last_Time# ./times-up-one-last-time
Challenge: (((((-1584302183) + (-971218067)) / ((1583603162) + (-545554333))) * (((1232213110) % (196087411)) t (((-1081550733) - (-182471578)) / ((-661669944) ^ (-1055552917))))) ^ ((((663349295) o (-1576825584)) r ((430910707) + (-1708745368))) * (((-169273934) % ((-1532525736) o (1490257609))) x ((-1897158128) ^ (-1518431513)))))
Setting alarm...
Solution? Alarm clock
```

**Expected:** dvdalt@pico-2019-shell1:/problems/time-s-up--for-the-last-time-_1_a7830af9d51a361ee5d3b9eece69c22f$ ls -al
total 92
drwxr-xr-x   2 root       root                             4096 Sep 28 21:53 .
drwxr-x--x 684 root       root                            69632 Oct 10 18:02 ..
-r--r-----   1 hacksports time-s-up--for-the-last-time-_1    46 Sep 28 21:52 flag.txt
-rwxr-sr-x   1 hacksports time-s-up--for-the-last-time-_1 10224 Sep 28 21:52 times-up-one-last-time

### exploitation: Solution: (command 2)

This is the follow-up for Time's Up, Again!. Let's run the attached file: We got a mathematical expression (with new and weird operators), and shortly after, the program got killed by an alarm. How long is the alarm? Let's use strace to see: 10 uSeconds? There's nothing really we can do in such a short period. There must be a workaround. Searching for methods to disable an alarm(), a repository named preeny surfaces. Preeny helps you pwn noobs by making it easier to interact with services locall

```bash
root@kali:/media/sf_CTFs/pico/Times_Up_For_the_Last_Time# strace ./times-up-one-last-time  2>&1 | grep setitimer
setitimer(ITIMER_REAL, {it_interval={tv_sec=0, tv_usec=0}, it_value={tv_sec=0, tv_usec=10}}, {it_interval={tv_sec=0, tv_usec=0}, it_value={tv_sec=0, tv_usec=0}}) = 0
```

**Expected:** dvdalt@pico-2019-shell1:/problems/time-s-up--for-the-last-time-_1_a7830af9d51a361ee5d3b9eece69c22f$ ls -al
total 92
drwxr-xr-x   2 root       root                             4096 Sep 28 21:53 .
drwxr-x--x 684 root       root                            69632 Oct 10 18:02 ..
-r--r-----   1 hacksports time-s-up--for-the-last-time-_1    46 Sep 28 21:52 flag.txt
-rwxr-sr-x   1 hacksports time-s-up--for-the-last-time-_1 10224 Sep 28 21:52 times-up-one-last-time

### exploitation: Solution: (command 3)

This is the follow-up for Time's Up, Again!. Let's run the attached file: We got a mathematical expression (with new and weird operators), and shortly after, the program got killed by an alarm. How long is the alarm? Let's use strace to see: 10 uSeconds? There's nothing really we can do in such a short period. There must be a workaround. Searching for methods to disable an alarm(), a repository named preeny surfaces. Preeny helps you pwn noobs by making it easier to interact with services locall

```bash
root@kali:~/utils/preeny# cat src/dealarm.c
#include "logging.h"
#include 

unsigned int alarm(unsigned int seconds)
{
        preeny_info("alarm blocked\n");
        return 0;
}

useconds_t ualarm(useconds_t usecs, useconds_t interval)
{
        preeny_info("ualarm blocked\n");
        return 0;
}
```

**Expected:** dvdalt@pico-2019-shell1:/problems/time-s-up--for-the-last-time-_1_a7830af9d51a361ee5d3b9eece69c22f$ ls -al
total 92
drwxr-xr-x   2 root       root                             4096 Sep 28 21:53 .
drwxr-x--x 684 root       root                            69632 Oct 10 18:02 ..
-r--r-----   1 hacksports time-s-up--for-the-last-time-_1    46 Sep 28 21:52 flag.txt
-rwxr-sr-x   1 hacksports time-s-up--for-the-last-time-_1 10224 Sep 28 21:52 times-up-one-last-time

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/Times_Up_For_the_Last_Time.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/Times_Up_For_the_Last_Time.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
