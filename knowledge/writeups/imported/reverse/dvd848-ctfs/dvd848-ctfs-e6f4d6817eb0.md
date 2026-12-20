# Faculta Necshevet Identifier v2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FDE997922E97635A`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/Faculta_Necshevet_Identifier_v2.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/Faculta_Necshevet_Identifier_v2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

After the failure of the previous version, DuckyDebugDuck created a new version which he says is "quack-proof", and even hid a new flag in it! A binary file was attached.

## Concept

After the failure of the previous version, DuckyDebugDuck created a new version which he says is "quack-proof", and even hid a new flag in it! A binary file was attached.

## Objective

Reproduce the documented solution for Faculta Necshevet Identifier v2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, file, ghidra

## Phases

### exploitation: Solution

Let's run the attached file: Just like in the previous challenge, we must enter the correct name in order to be identified as worthy to get the flag. Let's check the decompilation with Ghidra: Again, the program does not limit the user input, allowing us to override variables on the stack: We need to override expected_name, which starts with a value of TWEET and needs to be QUACK in order for us to read the flag. So, what we'll do is send 59 filler characters to fill up user_input, followed by a

```bash
root@kali:/media/sf_CTFs/technion/Faculta_Necshevet_Identifier_v2# ./facultaNecshevetIdentifier
My name is DuckyDebugDuck, what's yours? test
Hi test, checking...
You're not from a faculta necshevet, you won't get the flag
```

### exploitation: Solution (command 2)

Let's run the attached file: Just like in the previous challenge, we must enter the correct name in order to be identified as worthy to get the flag. Let's check the decompilation with Ghidra: Again, the program does not limit the user input, allowing us to override variables on the stack: We need to override expected_name, which starts with a value of TWEET and needs to be QUACK in order for us to read the flag. So, what we'll do is send 59 filler characters to fill up user_input, followed by a

```c
undefined8 main(void)

{
  int is_equal;
  char user_input [59];
  char expected_name [5];
  
  expected_name._0_4_ = 0x45455754;
  expected_name[4] = 'T';
  printf("My name is DuckyDebugDuck, what\'s yours? ");
  __isoc99_scanf(&DAT_00102032,user_input);
  printf("Hi %s, checking...\n",user_input);
  is_equal = strcmp(expected_name,"QUACK");
  if (is_equal == 0) {
    puts("YOU\'RE FROM A FACULTA NECHSEVET, here\'s the flag: ###############");
  }
  else {
    puts("You\'re not from a faculta necshevet, you won\'t get the flag");
  }
  return 0;
}
```

### exploitation: Solution (command 3)

Let's run the attached file: Just like in the previous challenge, we must enter the correct name in order to be identified as worthy to get the flag. Let's check the decompilation with Ghidra: Again, the program does not limit the user input, allowing us to override variables on the stack: We need to override expected_name, which starts with a value of TWEET and needs to be QUACK in order for us to read the flag. So, what we'll do is send 59 filler characters to fill up user_input, followed by a

Documented artifact:
DAT_00102032                                    XREF[1]:     main:001011d8(*)  
        00102032 25              ??         25h    %
        00102033 73              ??         73h    s
        00102034 00              ??         00h

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/Faculta_Necshevet_Identifier_v2.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/Faculta_Necshevet_Identifier_v2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
