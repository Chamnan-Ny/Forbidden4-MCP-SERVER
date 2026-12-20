# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84AB49911DA6FEC1`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: pwn/[Medium] Strategist/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/pwn/[Medium]%20Strategist/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Strategist ​ 31sup>th Dec 2024 / Document No. D24.102.XX ​ Prepared By: w3th4nds ​ Challenge Author(s): w3th4nds ​ Difficulty: Medium ​ Classification: Official

## Concept

Strategist ​ 31sup>th Dec 2024 / Document No. D24.102.XX ​ Prepared By: w3th4nds ​ Challenge Author(s): w3th4nds ​ Difficulty: Medium ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Heap

## Tools

python, gdb, checksec

## Phases

### analysis: Disassembly

Starting with main(): As we can see, we have 4 options: Create Show Edit Delete Let's head into each function to analyze it.

```c
00001203  int32_t main(int32_t argc, char** argv, char** envp)

00001203  {
00001217      void* fsbase;
00001217      int64_t canary = *(uint64_t*)((char*)fsbase + 0x28);
00001231      void plans;
00001231      memset(&plans, 0, 0x320);
00001236      banner();
00001236      
00001240      while (true)
00001240      {
00001240          uint64_t choice = menu();
00001240          
00001249          if (choice == 2)
00001282              show_plan(&plans);
00001249          else if (choice <= 2)
0000124f          {
00001255              if (choice != 1)
00001255                  break;
00001255              
00001271              create_plan(&plans);
0000124f          }
0000124f          else if (choice == 3)
00001293              edit_plan(&plans);
0000125d          else
0000125d          {
00001263              if (choice != 4)
00001263                  break;
00001263              
000012a4              delete_plan(&plans);
0000125d          }
00001240      }
00001240      
000012cc      printf("%s\n[%sSir Alaric%s]: This plan …", "\x1b[1;31m", "\x1b[1;33m", "\x1b[1;31m");
000012d6      exit(0x520);  {  // {"din"}}
000012d6      /* no return */
00001203  }
```

**Expected:** Show Edit Delete Let's head into each function to analyze it.

### analysis: create_plan()

There is a call to check(arg1) which just a returns the index of an empty "plan" if exists. Then, there is a scanf() call which takes an arbitrary size of question. Then, it allocates this much size with malloc() and prompts us to to write something.

```c
00000cec  int64_t create_plan(int64_t arg1)

00000cec  {
00000cf8      void* fsbase;
00000cf8      int64_t rax = *(uint64_t*)((char*)fsbase + 0x28);
00000d0e      int32_t rax_2 = check(arg1);
00000d0e      
00000d1a      if (rax_2 == 0xffffffff)
00000d1a      {
00000d3d          printf("%s\n[%sSir Alaric%s]: Don't go a…", "\x1b[1;31m", "\x1b[1;33m", "\x1b[1;31m");
00000d47          exit(0x520);  {  // {"din"}}
00000d47          /* no return */
00000d1a      }
00000d1a      
00000d6d      printf("%s\n[%sSir Alaric%s]: How long w…", "\x1b[1;34m", "\x1b[1;33m", "\x1b[1;34m");
00000d72      int32_t var_20 = 0;
00000d8c      __isoc99_scanf(&data_25b5, &var_20);
00000d99      int64_t buf = malloc(((int64_t)var_20));
00000d99      
00000da7      if (buf == 0)
00000da7      {
00000dca          printf("%s\n[%sSir Alaric%s]: This plan …", "\x1b[1;31m", "\x1b[1;33m", "\x1b[1;31m");
00000dd4          exit(0x520);  {  // {"din"}}
00000dd4          /* no return */
00000da7      }
00000da7      
00000dfa      printf("%s\n[%sSir Alaric%s]: Please ela…", "\x1b[1;34m", "\x1b[1;33m", "\x1b[1;34m");
00000e11      read(0, buf, ((int64_t)var_20));
00000e2e      *(uint64_t*)((((int64_t)rax_2) << 3) + arg1) = buf;
00000e52      printf("%s\n[%sSir Alaric%s]: The plan m…", "\x1b[1;32m", "\x1b[1;33m", "\x1b[1;32m");
00000e5c      int64_t result = (rax ^ *(uint64_t*)((char*)fsbase + 0x28));
00000e5c      
00000e65      if (result == 0)
00000e6d          return result;
00000e6d      
00000e67      __stack_chk_fail();
00000e67      /* no return */
00000cec  }
```

**Expected:** returns the index of an empty "plan" if exists.

### analysis: show_plan()

It takes index as argument and prints the corresponding question if it exists. This function will help us leak libc address later.

```c
00000fb9  int64_t show_plan(void* arg1)

00000fb9  {
00000fc5      void* fsbase;
00000fc5      int64_t rax = *(uint64_t*)((char*)fsbase + 0x28);
00000ff5      printf("%s\n[%sSir Alaric%s]: Which plan…", "\x1b[1;34m", "\x1b[1;33m", "\x1b[1;34m");
00000ffa      int32_t var_14 = 0;
00001014      __isoc99_scanf(&data_25b5, &var_14);
00001014      
00001042      if ((var_14  0x63 || *(uint64_t*)((char*)arg1 + (((int64_t)var_14) << 3)) == 0)))
00001042      {
00001065          printf("%s\n[%sSir Alaric%s]: There is n…", "\x1b[1;31m", "\x1b[1;33m", "\x1b[1;31m");
0000106f          exit(0x520);  {  // {"din"}}
0000106f          /* no return */
00001042      }
00001042      
000010b5      printf("%s\n[%sSir Alaric%s]: Plan [%d]:…", "\x1b[1;34m", "\x1b[1;33m", "\x1b[1;34m", ((uint64_t)var_14), *(uint64_t*)((char*)arg1 + (((int64_t)var_14) << 3)));
000010bf      int64_t result = (rax ^ *(uint64_t*)((char*)fsbase + 0x28));
000010bf      
000010c8      if (result == 0)
000010d0          return result;
000010d0      
000010ca      __stack_chk_fail();
000010ca      /* no return */
00000fb9  }
```

### analysis: edit_plan()

It takes as argument the index of the corresponding question and if it exists, it asks for new content. We will use this to overwrite free_hook with system().

```c
00000e6e  int64_t edit_plan(void* arg1)

00000e6e  {
00000e7a      void* fsbase;
00000e7a      int64_t rax = *(uint64_t*)((char*)fsbase + 0x28);
00000eaa      printf("%s\n[%sSir Alaric%s]: Which plan…", "\x1b[1;34m", "\x1b[1;33m", "\x1b[1;34m");
00000eaf      int32_t var_14 = 0;
00000ec9      __isoc99_scanf(&data_25b5, &var_14);
00000ec9      
00000ef7      if ((var_14  0x63 || *(uint64_t*)((char*)arg1 + (((int64_t)var_14) << 3)) == 0)))
00000ef7      {
00000f1a          printf("%s\n[%sSir Alaric%s]: There is n…", "\x1b[1;31m", "\x1b[1;33m", "\x1b[1;31m");
00000f24          exit(0x520);  {  // {"din"}}
00000f24          /* no return */
00000ef7      }
00000ef7      
00000f4a      printf("%s\n[%sSir Alaric%s]: Please ela…", "\x1b[1;34m", "\x1b[1;33m", "\x1b[1;34m");
00000f69      uint64_t nbytes = strlen(*(uint64_t*)((char*)arg1 + (((int64_t)var_14) << 3)));
00000f93      read(0, *(uint64_t*)((char*)arg1 + (((int64_t)var_14) << 3)), nbytes);
00000f9d      putchar(0xa);
00000fa7      int64_t result = (rax ^ *(uint64_t*)((char*)fsbase + 0x28));
00000fa7      
00000fb0      if (result == 0)
00000fb8          return result;
00000fb8      
00000fb2      __stack_chk_fail();
00000fb2      /* no return */
00000e6e  }
```

### analysis: delete_plan()

In order to remove - free a question, we need to insert its index. This functions deletes - frees a question according to the index we insert, if it exists.

```c
000010d1  int64_t delete_plan(void* arg1)

000010d1  {
000010dd      void* fsbase;
000010dd      int64_t rax = *(uint64_t*)((char*)fsbase + 0x28);
0000110d      printf("%s\n[%sSir Alaric%s]: Which plan…", "\x1b[1;34m", "\x1b[1;33m", "\x1b[1;34m");
00001112      int32_t var_14 = 0;
0000112c      __isoc99_scanf(&data_25b5, &var_14);
0000112c      
0000115a      if ((var_14  0x63 || *(uint64_t*)((char*)arg1 + (((int64_t)var_14) << 3)) == 0)))
0000115a      {
0000117d          printf("%s\n[%sSir Alaric%s]: There is n…", "\x1b[1;31m", "\x1b[1;33m", "\x1b[1;31m");
00001187          exit(0x520);  {  // {"din"}}
00001187          /* no return */
0000115a      }
0000115a      
000011a6      free(*(uint64_t*)((char*)arg1 + (((int64_t)var_14) << 3)));
000011bf      *(uint64_t*)((char*)arg1 + (((int64_t)var_14) << 3)) = 0;
000011e7      printf("%s\n[%sSir Alaric%s]: We will re…", "\x1b[1;32m", "\x1b[1;33m", "\x1b[1;32m");
000011f1      int64_t result = (rax ^ *(uint64_t*)((char*)fsbase + 0x28));
000011f1      
000011fa      if (result == 0)
00001202          return result;
00001202      
000011fc      __stack_chk_fail();
000011fc      /* no return */
000010d1  }
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `pwn/[Medium] Strategist/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/pwn/[Medium]%20Strategist/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
