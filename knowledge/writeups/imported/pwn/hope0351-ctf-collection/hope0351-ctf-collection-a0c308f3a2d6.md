# The UAF Vulnerability

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C08FC318BA11133E`
> Repository: Hope0351/CTF-collection
> Original path: 01-pwn/archives/PwnLand/Heap/GLIBC 2.23/UAF/data_bank.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/Heap/GLIBC%202.23/UAF/data_bank.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** CTF Collection
**Difficulty:** 

## Description

To understand pwning, you have to do it practical, no amount of theoretical knowledge can make you master of this. Now, coming to the question, I don't know which CTF does the binary attached belongs to as I saw lying in my CTFs folder and since it was within heap folder, it made me curious enough to try. First, the binary is not stripped, so it saves time over reverse engineering and then if you see the security mechanisms, it has all of the usual protections enabled, from Canary to PIE. Considering the security mechanisms, we won't be dealing with any of them, it's one of the awesome thing about heap pwn.

## Concept

This is a simple pwn challenge with an introduction to the double free and what it could lead to. You don't need to know all the heap internals to know everything, I'll explain small bits of eveything involved, so sit back and enjoy.

## Objective

Reproduce the documented solution for The UAF Vulnerability and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reverse Engineering
- Reverse Engineering (command 2)
- Reverse Engineering (command 3)
- LIBC Leak

## Tools

python, gdb, checksec

## Phases

### analysis: Reverse Engineering

It has all the typical function a "normal" heap pwn challenge has with an extra attachment of edit, we will see what it does and how it is key during the exploitation. add Let's see the add function and see what it does:- So, we can give index between the 0 and 6(exclusive) then we can give the size of the heap which would alwas be less than 1024, hah, we won't need that big chunk. It's just a simple add function which just takes index and according to that index save it to the table then we can

```c
int add()
{
  int result; // eax
  signed int v1; // [rsp+Ch] [rbp-4h]

  puts("Enter the index:");
  result = get_int("Enter the index:");
  v1 = result;
  while ( v1 >= 0 && v1 <= 6 )
  {
    if ( table[v1] )
      return puts("The idx is occupied\n");
    puts("Enter the size:");
    size[v1] = get_int("Enter the size:");
    if ( (size[v1] & 0x80000000) == 0 && (signed int)size[v1] <= 1024 )
    {
      table[v1] = malloc((signed int)size[v1]);
      if ( !table[v1] )
        return puts("malloc_error");
      puts("Enter data:");
      return get_inp(table[v1], size[v1]);
    }
    result = puts("Invalid size");
  }
  return result;
}
```

### analysis: Reverse Engineering (command 2)

It has all the typical function a "normal" heap pwn challenge has with an extra attachment of edit, we will see what it does and how it is key during the exploitation. add Let's see the add function and see what it does:- So, we can give index between the 0 and 6(exclusive) then we can give the size of the heap which would alwas be less than 1024, hah, we won't need that big chunk. It's just a simple add function which just takes index and according to that index save it to the table then we can

```c
int delete()
{
  int result; // eax
  int v1; // eax
  signed int v2; // [rsp+Ch] [rbp-4h]

  puts("Enter the index:");
  result = get_int("Enter the index:");
  v2 = result;
  while ( v2 >= 0 && v2 <= 6 )
  {
    if ( !table[v2] )
      return puts("The index is empty");
    v1 = count--;
    if ( v1 )
    {
      free((void *)table[v2]);
      return puts("done");
    }
    result = puts("Sorry no more removal\n");
  }
  return result;
}
```

### analysis: Reverse Engineering (command 3)

It has all the typical function a "normal" heap pwn challenge has with an extra attachment of edit, we will see what it does and how it is key during the exploitation. add Let's see the add function and see what it does:- So, we can give index between the 0 and 6(exclusive) then we can give the size of the heap which would alwas be less than 1024, hah, we won't need that big chunk. It's just a simple add function which just takes index and according to that index save it to the table then we can

```c
int edit()
{
  int result; // eax
  int v1; // [rsp+8h] [rbp-8h]

  puts("Enter the index:");
  result = get_int("Enter the index:");
  v1 = result;
  if ( result >= 0 && result <= 6 )
  {
    if ( table[result] )
    {
      puts("Please update the data:");
      if ( (unsigned int)get_inp(table[v1], size[v1]) )
        result = puts("update successful\n");
      else
        result = puts("update unsuccessful");
    }
    else
    {
      result = puts("The index is empty\n");
    }
  }
  return result;
}
```

### analysis: LIBC Leak

Okay, so like fastbins we have unsorted bins, these bins are taken into the consideration when a chunk which has been free'd doesn't fit within the range of fastbins size, now when we free the chunk which doesn't fit in fastbins. So, for this, we need to understand the chunk structure:- Chunk Layout When we allocate a chunk using a function like malloc the internal layout of chunk looks like:- There's not much to explain here, so I'll explain it via example:- So, when this will be allocated and

Documented artifact:
chunk-> +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
	    |             Size of previous chunk, if unallocated (P clear)  |
	    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
	    |             Size of chunk, in bytes                     |A|M|P|
      mem-> +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
	    |             User data starts here...                          .
	    .                                                               .
	    .             (malloc_usable_size() bytes)                      .
	    .                                                               |
nextchunk-> +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
	    |             (size of chunk, but used for application data)    |
	    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
	    |             Size of next chunk, in bytes                |A|0|1|
	    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+

**Expected:** 130 [15:05:19] vagrant@oracle(oracle) doublefree> python3 data_bank.py 
[+] Starting program './data_bank': PID 4109
[*] Analyzing /lib/x86_64-linux-gnu/libc-2.23.so
[*] main_arena:   0x7fd835b6fb78
[*] LIBC:         0x7fd8357ab000
[*] Switching to interactive mode
1) Add data
2) Edit data
3) Remove data
4) View data
5) Exit
>> $

### analysis: LIBC Leak (command 2)

Okay, so like fastbins we have unsorted bins, these bins are taken into the consideration when a chunk which has been free'd doesn't fit within the range of fastbins size, now when we free the chunk which doesn't fit in fastbins. So, for this, we need to understand the chunk structure:- Chunk Layout When we allocate a chunk using a function like malloc the internal layout of chunk looks like:- There's not much to explain here, so I'll explain it via example:- So, when this will be allocated and

```c
char *name;
name = (char *)(malloc(0x10));
strncpy(name, "Hello World\n", 12);
```

**Expected:** 130 [15:05:19] vagrant@oracle(oracle) doublefree> python3 data_bank.py 
[+] Starting program './data_bank': PID 4109
[*] Analyzing /lib/x86_64-linux-gnu/libc-2.23.so
[*] main_arena:   0x7fd835b6fb78
[*] LIBC:         0x7fd8357ab000
[*] Switching to interactive mode
1) Add data
2) Edit data
3) Remove data
4) View data
5) Exit
>> $

### analysis: LIBC Leak (command 3)

Okay, so like fastbins we have unsorted bins, these bins are taken into the consideration when a chunk which has been free'd doesn't fit within the range of fastbins size, now when we free the chunk which doesn't fit in fastbins. So, for this, we need to understand the chunk structure:- Chunk Layout When we allocate a chunk using a function like malloc the internal layout of chunk looks like:- There's not much to explain here, so I'll explain it via example:- So, when this will be allocated and

Documented artifact:
chunk-> +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
	    |                       NULL                                    |
	    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
	    |             0x20                                         |A|0|1|
      mem-> +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
	    |                                      .
	    .                                                               .
	    .             "Hello World\n"                      .
	    .                                                               |
nextchunk-> +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
	    |             (size of chunk, but used for application data)    |
	    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
	    |             Size of next chunk, in bytes                |A|0|1|
	    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+

**Expected:** 130 [15:05:19] vagrant@oracle(oracle) doublefree> python3 data_bank.py 
[+] Starting program './data_bank': PID 4109
[*] Analyzing /lib/x86_64-linux-gnu/libc-2.23.so
[*] main_arena:   0x7fd835b6fb78
[*] LIBC:         0x7fd8357ab000
[*] Switching to interactive mode
1) Add data
2) Edit data
3) Remove data
4) View data
5) Exit
>> $

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `01-pwn/archives/PwnLand/Heap/GLIBC 2.23/UAF/data_bank.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/Heap/GLIBC%202.23/UAF/data_bank.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
