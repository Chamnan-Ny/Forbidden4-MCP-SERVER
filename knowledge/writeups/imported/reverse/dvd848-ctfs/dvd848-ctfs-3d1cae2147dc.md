# Easy as GDB

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-154F6206841556E3`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Easy_as_GDB.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Easy_as_GDB.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

The flag has got to be checked somewhere... A binary file was attached.

## Concept

The flag has got to be checked somewhere... A binary file was attached.

## Objective

Reproduce the documented solution for Easy as GDB and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, gdb, file, ghidra

## Phases

### exploitation: Solution

Let's run the file: We need to enter a flag candidate, and the program will tell us if it's the correct flag. Obviously this means that the program needs to somehow compare our flag to the correct one. Let's check the decompiled output using Ghidra. The main function implementation: We can see that it calls check_flag to check the user input against a precalculated encoded flag: g_encoded_flag is: The program obviously somehow encodes our flag in order to compare it to g_encoded_flag. One way to

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Easy_as_GDB]
└─$ ./brute
input the flag: test
checking solution...
Incorrect.
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/Easy_as_GDB]
└─$ gdb -n -q -ex "set pagination off" -ex "source solve.py" ./brute
...
[Inferior 1 (process 4074) exited normally]
Breakpoint 1191 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4075) exited normally]
Breakpoint 1192 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4076) exited normally]
Breakpoint 1193 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4077) exited normally]
Breakpoint 1194 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4078) exited normally]
Breakpoint 1195 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4079) exited normally]
Breakpoint 1196 at 0x5655598e
input the flag: checking solution...
Correct!
[Inferior 1 (process 4080) exited normally]

<REDACTED_FLAG>

Found flag: <REDACTED_FLAG>

### exploitation: Solution (command 2)

Let's run the file: We need to enter a flag candidate, and the program will tell us if it's the correct flag. Obviously this means that the program needs to somehow compare our flag to the correct one. Let's check the decompiled output using Ghidra. The main function implementation: We can see that it calls check_flag to check the user input against a precalculated encoded flag: g_encoded_flag is: The program obviously somehow encodes our flag in order to compare it to g_encoded_flag. One way to

```c
undefined4 main(undefined1 param_1)
{
  char *user_input;
  size_t encoded_flag_len;
  int iVar1;
  
  user_input = (char *)calloc(0x200,1);
  printf("input the flag: ");
  fgets(user_input,0x200,stdin);
  encoded_flag_len = strnlen(&g_encoded_flag,0x200);
  user_input = FUN_0001082b(user_input,encoded_flag_len);
  FUN_000107c2((int)user_input,encoded_flag_len,1);
  iVar1 = check_flag(user_input,encoded_flag_len);
  if (iVar1 == 1) {
    puts("Correct!");
  }
  else {
    puts("Incorrect.");
  }
  return 0;
}
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/Easy_as_GDB]
└─$ gdb -n -q -ex "set pagination off" -ex "source solve.py" ./brute
...
[Inferior 1 (process 4074) exited normally]
Breakpoint 1191 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4075) exited normally]
Breakpoint 1192 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4076) exited normally]
Breakpoint 1193 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4077) exited normally]
Breakpoint 1194 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4078) exited normally]
Breakpoint 1195 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4079) exited normally]
Breakpoint 1196 at 0x5655598e
input the flag: checking solution...
Correct!
[Inferior 1 (process 4080) exited normally]

<REDACTED_FLAG>

Found flag: <REDACTED_FLAG>

### exploitation: Solution (command 3)

Let's run the file: We need to enter a flag candidate, and the program will tell us if it's the correct flag. Obviously this means that the program needs to somehow compare our flag to the correct one. Let's check the decompiled output using Ghidra. The main function implementation: We can see that it calls check_flag to check the user input against a precalculated encoded flag: g_encoded_flag is: The program obviously somehow encodes our flag in order to compare it to g_encoded_flag. One way to

```c
undefined4 check_flag(char *user_input,uint encoded_flag_len)

{
  char *__dest;
  char *__dest_00;
  uint i;
  
  __dest = (char *)calloc(encoded_flag_len + 1,1);
  strncpy(__dest,user_input,encoded_flag_len);
  FUN_000107c2((int)__dest,encoded_flag_len,-1);
  __dest_00 = (char *)calloc(encoded_flag_len + 1,1);
  strncpy(__dest_00,&g_encoded_flag,encoded_flag_len);
  FUN_000107c2((int)__dest_00,encoded_flag_len,-1);
  puts("checking solution...");
  i = 0;
  while( true ) {
    if (encoded_flag_len <= i) {
      return 1;
    }
    if (__dest[i] != __dest_00[i]) break;
    i = i + 1;
  }
  return 0xffffffff;
}
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/Easy_as_GDB]
└─$ gdb -n -q -ex "set pagination off" -ex "source solve.py" ./brute
...
[Inferior 1 (process 4074) exited normally]
Breakpoint 1191 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4075) exited normally]
Breakpoint 1192 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4076) exited normally]
Breakpoint 1193 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4077) exited normally]
Breakpoint 1194 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4078) exited normally]
Breakpoint 1195 at 0x5655598e
input the flag: checking solution...
Incorrect.
[Inferior 1 (process 4079) exited normally]
Breakpoint 1196 at 0x5655598e
input the flag: checking solution...
Correct!
[Inferior 1 (process 4080) exited normally]

<REDACTED_FLAG>

Found flag: <REDACTED_FLAG>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Easy_as_GDB.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Easy_as_GDB.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
