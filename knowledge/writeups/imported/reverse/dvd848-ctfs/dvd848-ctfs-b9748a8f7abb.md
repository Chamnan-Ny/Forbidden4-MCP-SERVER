# babyrev

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6A67A1D1074E2A91`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/babyrev.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/babyrev.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

Another brick in the wall A binary file was attached.

## Concept

Another brick in the wall A binary file was attached.

## Objective

Reproduce the documented solution for babyrev and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python, pwntools, file, ghidra

## Phases

### exploitation: Solution

Let's run the binary: The program is requesting the flag. Let's try to discover how it knows what the correct flag is. We'll open the binary with Ghidra: This is a very simple program. The expected password is initialized and compared character by character to the user input. We can easily extract the password from the binary:

```c
undefined8 main(void)

{
  long lVar1;
  long in_FS_OFFSET;
  int i;
  char user_input [27];
  char expected_pass [27];
  
  lVar1 = *(long *)(in_FS_OFFSET + 0x28);
  printf("Enter Flag: ");
  user_input._0_8_ = 0;
  user_input._8_8_ = 0;
  user_input._16_8_ = 0;
  user_input._24_2_ = 0;
  user_input[26] = '\0';
  expected_pass._0_8_ = 0;
  expected_pass._8_8_ = 0;
  expected_pass._16_8_ = 0;
  expected_pass._24_2_ = 0;
  expected_pass[26] = '\0';
  __isoc99_scanf(&DAT_00102015,user_input);
  expected_pass._0_8_ = 0x696e686365747363;
  expected_pass._8_8_ = 0x745f57306e7b6e6f;
  expected_pass._16_8_ = 0x525f73695f733148;
  expected_pass._24_2_ = 0x7633;
  expected_pass[26] = '}';
  i = 0;
  do {
    if (26 < i) {
      puts("Good job! now go ahead and submit it");
LAB_001012ec:
      if (lVar1 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
        __stack_chk_fail();
      }
      return 0;
    }
    if (expected_pass[i] != user_input[i]) {
      puts("This is not the flag...");
      goto LAB_001012ec;
    }
    i = i + 1;
  } while( true );
}
```

**Expected:** root@kali:/media/sf_CTFs/technion/babyrev# ./babyrev
Enter Flag: test
This is not the flag...

### exploitation: Solution (command 2)

Let's run the binary: The program is requesting the flag. Let's try to discover how it knows what the correct flag is. We'll open the binary with Ghidra: This is a very simple program. The expected password is initialized and compared character by character to the user input. We can easily extract the password from the binary:

```python
>>> from pwn import *
>>> p64(0x696e686365747363) + p64(0x745f57306e7b6e6f) + p64(0x525f73695f733148) + p16(0x7633) + b'}'
b'<REDACTED_FLAG>'
```

**Expected:** root@kali:/media/sf_CTFs/technion/babyrev# ./babyrev
Enter Flag: test
This is not the flag...

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/babyrev.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/babyrev.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
