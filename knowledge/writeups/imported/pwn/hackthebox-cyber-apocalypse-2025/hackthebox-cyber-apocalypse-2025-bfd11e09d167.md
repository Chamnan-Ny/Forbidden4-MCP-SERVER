# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F81DED1B0BA79976`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: pwn/[Very Easy] Blessing/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/pwn/[Very%20Easy]%20Blessing/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Blessing ​ 23th April 2023 / Document No. DYY.102.XX ​ Prepared By: w3th4nds ​ Challenge Author(s): w3th4nds ​ Difficulty: Easy ​ Classification: Official

## Concept

Blessing ​ 23th April 2023 / Document No. DYY.102.XX ​ Prepared By: w3th4nds ​ Challenge Author(s): w3th4nds ​ Difficulty: Easy ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- malloc, scanf

## Tools

gdb, checksec

## Phases

### analysis: Disassembly

Starting with main(): There are some interesting things here: We get a leak of the address returned from malloc: 0000167a puts(&data_2641); isoc99_scanf(&data_26b1, &length); reads an unsigned long integer. The length we give to scanf, is used to allocate memory to another buffer: local_18 = malloc(local_30); We write up to the given length bytes to this buffer: read(0,buf,length); The last byte of the buffer (in reality, length - 1) is assigned to 0: (uint64_t*)((buf + length) - 1) = 0; Then, i

```c
000015c2  int32_t main(int32_t argc, char** argv, char** envp)

000015c2  {
000015ce      void* fsbase;
000015ce      int64_t canary = *(uint64_t*)((char*)fsbase + 0x28);
000015dd      setup();
000015e2      banner();
000015e7      uint64_t length = 0;
000015f4      int64_t* rax_1 = malloc(0x30000);
00001601      *(uint64_t*)rax_1 = 1;
00001612      printstr("In the ancient realm of Eldoria,…");
0000162d      printf(&data_263a, rax_1);
00001637      sleep(1);
00001637      
0000166e      for (int64_t i = 0; i <= 0xd; i += 1)
0000166e      {
00001655          printf(&data_263d);
0000165f          usleep(0xea60);
0000166e      }
0000166e      
0000167a      puts(&data_2641);
000016ac      printf("%s[%sBard%s]: Now, I want someth…", "\x1b[1;34m", "\x1b[1;32m", "\x1b[1;34m");
000016c7      __isoc99_scanf(&data_26b1, &length);
000016d3      int64_t buf = malloc(length);
00001709      printf("\n%s[%sBard%s]: Excellent! Now t…", "\x1b[1;34m", "\x1b[1;32m", "\x1b[1;34m");
0000171e      read(0, buf, length);
00001732      *(uint64_t*)((buf + length) - 1) = 0;
00001749      write(1, buf, length);
00001749      
00001758      if (*(uint64_t*)rax_1 != 0)
00001793          printf("\n%s[%sBard%s]: Your song was no…", "\x1b[1;31m", "\x1b[1;32m", "\x1b[1;31m");
00001758      else
0000175f          read_flag();
0000175f      
000017a1      *(uint64_t*)((char*)fsbase + 0x28);
000017a1      
000017aa      if (canary == *(uint64_t*)((char*)fsbase + 0x28))
000017b2          return 0;
000017b2      
000017ac      __stack_chk_fail();
000017ac      /* no return */
000015c2  }
```

**Expected:** returned from malloc: 0000167a puts(&data_2641); isoc99_scanf(&data_26b1, &length); reads an unsigned long integer.

### analysis: Debugging

There are some things we need to take into consideration. From the man page of malloc: RETURN VALUE The malloc() and calloc() functions return a pointer to the allocated memory, which is suitably aligned for any built-in type. On error, these functions return NULL. NULL may also be returned by a successful call to malloc() with a size of zero, or by a suc‐ cessful call to calloc() with nmemb or size equal to zero. So, malloc can return 0 if the size (which we control), is 0 or if it fails. mallo

```bash
>>> 0x7fad99950010
140383582748688
>>> 4294967295
```

**Expected:** RETURN VALUE The malloc() and calloc() functions return a pointer to the allocated memory, which is suitably aligned for any built-in type.

**Fallback:** if the size (which we control), is 0 or if it fails.

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `pwn/[Very Easy] Blessing/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/pwn/[Very%20Easy]%20Blessing/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
