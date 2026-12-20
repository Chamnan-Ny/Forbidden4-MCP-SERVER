# Attachment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B28389AA4C4D0789`
> Repository: Hope0351/CTF-collection
> Original path: 01-pwn/archives/PwnLand/Heap/GLIBC 2.23/Unsafe Unlink/dream-diary-chapter-1.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/Heap/GLIBC%202.23/Unsafe%20Unlink/dream-diary-chapter-1.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** CTF Collection
**Difficulty:** 

## Description

This is a writeup of a retired Pwn challenge on HackTheBox, although I wanted to do it earlier but couldn't get time for this writeup, so I will write it here.

## Concept

First of, all we will see the binary and the security mechanisms on the binary and see the workflow of it. Let's identify the file:- So, this is a 64 bit binary and on top of that it is stripped, which means reverse engineering it'll take quite sometime, let's check the security mechanisms:- Canary and NX Enabled means that overflow is not gonna happen easily considering iff any kind of overflow exists, and it has Partial RELRO which Global Offset Table would be in r/w section which means we can overwrite the GOT entries. All things, aside let's run the binary:- So, it seems like it allocates a specific amount of size in memory and then let us store the data at allocated region. On top of th

## Objective

Reproduce the documented solution for Attachment and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, gdb, checksec, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
0 [05:10:38] vagrant@oracle(oracle) HackTheBox> file chapter1
chapter1: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 2.6.32, BuildID[sha1]=5fd205b7bbec91799613399634a187d1ca71e1a3, stripped

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** 0 [05:10:41] vagrant@oracle(oracle) HackTheBox> checksec chapter1
[*] '/media/sf_Pwning/HackTheBox/chapter1'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
2 [05:12:09] vagrant@oracle(oracle) HackTheBox> ./chapter1 

+------------------------------+
|         Dream Diary          |
+------------------------------+
| [1] Allocate                 |
| [2] Edit                     |
| [3] Delete                   |
| [4] Exit                     |
+------------------------------+
>> 1

Size: 100
Data: AAA
Success!

+------------------------------+
|         Dream Diary          |
+------------------------------+
| [1] Allocate                 |
| [2] Edit                     |
| [3] Delete                   |
| [4] Exit                     |
+------------------------------+
>> 2
Index: 0
Data: AKSSKSK
Done!

+------------------------------+
|         Dream Diary          |
+------------------------------+
| [1] Allocate                 |
| [2] Edit                     |
| [3] Delete                   |
| [4] Exit                     |
+------------------------------+
>> Invalid choice!

+------------------------------+
|         Dream Diary          |
+------------------------------+
| [1] Allocate                 |
| [2] Edit                     |
| [3] Delete                   |
| [4] Exit                     |
+------------------------

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
void __fastcall __noreturn main(__int64 a1, char **a2, char **a3)
{
  int v3; // eax
  __int64 buf; // [rsp+0h] [rbp-10h]
  unsigned __int64 real_canary; // [rsp+8h] [rbp-8h]

  real_canary = canary;
  buf = 0LL;
  setvbuf(stdout, 0LL, 2, 0LL);
  setvbuf(stdin, 0LL, 2, 0LL);
  setvbuf(stderr, 0LL, 2, 0LL);
  while ( 1 )
  {
    while ( 1 )
    {
      print_menu();
      read(0, &buf, 4uLL);
      v3 = atoi((const char *)&buf);
      if ( v3 != 2 )
        break;
      edit();
    }
    if ( v3 > 2 )
    {
      if ( v3 == 3 )
      {
        delete();
      }
      else
      {
        if ( v3 == 4 )
          exit(0);
LABEL_13:
        puts("Invalid choice!");
      }
    }
    else
    {
      if ( v3 != 1 )
        goto LABEL_13;
      allocate();
    }
  }
}
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```c
unsigned __int64 allocate()
{
  signed int i; // [rsp+4h] [rbp-1Ch]
  size_t size; // [rsp+8h] [rbp-18h]
  char nptr[8]; // [rsp+10h] [rbp-10h]
  unsigned __int64 real_canary; // [rsp+18h] [rbp-8h]

  real_canary = canary;
  *(_QWORD *)nptr = 0LL;
  for ( i = 0; ; ++i )
  {
    if ( i > 15 )
    {
      puts("Too many notes!");
      return canary ^ real_canary;
    }
    if ( !ptr[i] )
      break;
  }
  printf("\nSize: ");
  read_string(nptr, 6uLL);
  size = atoi(nptr);
  ptr[i] = (char *)malloc(size);
  if ( !ptr[i] )
  {
    puts("Malloc error!");
    exit(-1);
  }
  printf("Data: ", 6LL);
  read_string(ptr[i], size);
  puts("Success!");
  return canary ^ real_canary;
}
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```c
unsigned __int64 delete()
{
  int v1; // [rsp+Ch] [rbp-14h]
  __int64 buf; // [rsp+10h] [rbp-10h]
  unsigned __int64 real_canary; // [rsp+18h] [rbp-8h]

  real_canary = canary;
  buf = 0LL;
  printf("Index: ");
  read(0, &buf, 4uLL);
  v1 = atoi((const char *)&buf);
  if ( v1 >= 0 && v1 <= 15 )
  {
    if ( ptr[v1] )
    {
      free(ptr[v1]);
      ptr[v1] = 0LL;
      puts("Done!");
    }
    else
    {
      puts("No double-free for you!");
    }
  }
  else
  {
    puts("Out of bounds!");
  }
  return canary ^ real_canary;
}
```

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `01-pwn/archives/PwnLand/Heap/GLIBC 2.23/Unsafe Unlink/dream-diary-chapter-1.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/Heap/GLIBC%202.23/Unsafe%20Unlink/dream-diary-chapter-1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
