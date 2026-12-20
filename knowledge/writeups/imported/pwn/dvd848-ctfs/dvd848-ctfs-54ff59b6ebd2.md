# Heap overflow

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-626E380DA7E0138B`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/Heap_overflow.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/Heap_overflow.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** picoCTF
**Difficulty:** 

## Description

Just pwn this using a heap overflow taking advantage of douglas malloc free program and get a flag. Hints: https://www.win.tue.nl/~aeb/linux/hh/hh-11.html

## Concept

Just pwn this using a heap overflow taking advantage of douglas malloc free program and get a flag. Hints: https://www.win.tue.nl/~aeb/linux/hh/hh-11.html

## Objective

Reproduce the documented solution for Heap overflow and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Description:
- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, pwntools, file

## Phases

### analysis: Description:

Just pwn this using a heap overflow taking advantage of douglas malloc free program and get a flag. Hints: https://www.win.tue.nl/~aeb/linux/hh/hh-11.html

```c
#include 
#include 
#include 

#define FLAGSIZE 128

void win() {
  char buf[FLAGSIZE];
  FILE *f = fopen("flag.txt","r");
  fgets(buf,FLAGSIZE,f);
  fprintf(stdout,"%s\n",buf);
  fflush(stdout);
}

int main(int argc, char *argv[])
{
   char *fullname, *name, *lastname;
   fullname = malloc(666);
   name = malloc(66);
   lastname = malloc(66);
   printf("Oops! a new developer copy pasted and printed an address as a decimal...\n");
   printf("%d\n",fullname);
   printf("Input fullname\n");
   gets(fullname);
   printf("Input lastname\n");
   gets(lastname);
   free(fullname);
   puts("That is all...\n");
   free(name);
   free(lastname);
   exit(0);
}
```

### exploitation: Solution:

This is an artificial example taken from Secure Coding in C and C++. A complete analysis of the example exists in the book (section 4.6, Doug Lea's Memory Allocator, a.k.a. dlmalloc), and this writeup is inspired by it. The vulnerability here is a classic *heap overflow*, caused by an unbound read to a heap buffer: gets(fullname). Using this vulnerability, it is possible to write a DWORD to an arbitrary memory location. In order to understand how this is done, we need to understand the dlmalloc

Documented artifact:
+------------------------+---+
                                | Size of chunk          | P |
Pointer returned by malloc -->  +------------------------+---+
                                | User Data                  |
                                |                            |
                                |                            |
                                |                            |
                                |                            |
                                +----------------------------+

**Expected:** +------------------------+---+
| -4                     | 0 | 
+------------------------+---+
...
+----------------------------+
| 100                    | 0 |
+------------------------+---+
...
root@kali:/media/sf_CTFs/pico/Heap_overflow# python exploit.py
[*] '/media/sf_CTFs/pico/Heap_overflow/vuln'
    Arch:     i386-32-little
    RELRO:    Partial RELRO
    Stack:    Canary found
    NX:       NX disabled
    PIE:      No PIE (0x8048000)
    RWX:      Has RWX segments
[+] Connecting to 2019shell1.picoctf.com on port 22: Done
[*] dvdalt@2019shell1.picoctf.com:
    Distro    Ubuntu 18.04
    OS:       linux
    Arch:     amd64
    Version:  4.15.0
    ASLR:     Enabled
[+] Opening new channel: 'pwd': Done
[+] Receiving all data: Done (13B)
[*] Closed SSH channel with 2019shell1.picoctf.com
[*] Working directory: '/tmp/tmp.79dCV2wlSk'
[+] Opening new channel: 'ln -s /home/dvdalt/* .': Done
[+] Receiving all data: Done (0B)
[*] Closed SSH channel with 2019shell1.picoctf.com
[*] Working directory: '/problems/heap-overflow_2_de0f6daa62288c9b3afb950888dc7166'
[+] Starting remote process '/problems/heap-overflow_2_de0f6daa62288c9b3afb950888dc7166/vuln' on 2019shell1.picoctf.com:

### exploitation: Solution: (command 2)

This is an artificial example taken from Secure Coding in C and C++. A complete analysis of the example exists in the book (section 4.6, Doug Lea's Memory Allocator, a.k.a. dlmalloc), and this writeup is inspired by it. The vulnerability here is a classic *heap overflow*, caused by an unbound read to a heap buffer: gets(fullname). Using this vulnerability, it is possible to write a DWORD to an arbitrary memory location. In order to understand how this is done, we need to understand the dlmalloc

Documented artifact:
+------------------------+---+
                                | Size of chunk          | P |
Pointer returned by malloc -->  +------------------------+---+
                                | Forward Pointer            |
                                +----------------------------+
                                | Back Pointer               |
                                +----------------------------+
                                | Unused                     |
                                |                            |
                                +----------------------------+
                                | Size of chunk              |
                                +----------------------------+

**Expected:** +------------------------+---+
| -4                     | 0 | 
+------------------------+---+
...
+----------------------------+
| 100                    | 0 |
+------------------------+---+
...
root@kali:/media/sf_CTFs/pico/Heap_overflow# python exploit.py
[*] '/media/sf_CTFs/pico/Heap_overflow/vuln'
    Arch:     i386-32-little
    RELRO:    Partial RELRO
    Stack:    Canary found
    NX:       NX disabled
    PIE:      No PIE (0x8048000)
    RWX:      Has RWX segments
[+] Connecting to 2019shell1.picoctf.com on port 22: Done
[*] dvdalt@2019shell1.picoctf.com:
    Distro    Ubuntu 18.04
    OS:       linux
    Arch:     amd64
    Version:  4.15.0
    ASLR:     Enabled
[+] Opening new channel: 'pwd': Done
[+] Receiving all data: Done (13B)
[*] Closed SSH channel with 2019shell1.picoctf.com
[*] Working directory: '/tmp/tmp.79dCV2wlSk'
[+] Opening new channel: 'ln -s /home/dvdalt/* .': Done
[+] Receiving all data: Done (0B)
[*] Closed SSH channel with 2019shell1.picoctf.com
[*] Working directory: '/problems/heap-overflow_2_de0f6daa62288c9b3afb950888dc7166'
[+] Starting remote process '/problems/heap-overflow_2_de0f6daa62288c9b3afb950888dc7166/vuln' on 2019shell1.picoctf.com:

### exploitation: Solution: (command 3)

This is an artificial example taken from Secure Coding in C and C++. A complete analysis of the example exists in the book (section 4.6, Doug Lea's Memory Allocator, a.k.a. dlmalloc), and this writeup is inspired by it. The vulnerability here is a classic *heap overflow*, caused by an unbound read to a heap buffer: gets(fullname). Using this vulnerability, it is possible to write a DWORD to an arbitrary memory location. In order to understand how this is done, we need to understand the dlmalloc

Documented artifact:
Allocated                       Free
                                +------------------------+---+  +------------------------+---+
                                | Size of chunk          | P |  | Size of chunk          | P |
Pointer returned by malloc -->  +------------------------+---+  +------------------------+---+
                                | User Data                  |  | Forward Pointer            |
                                +                            +  +----------------------------+
                                |                            |  | Back Pointer               |
                                +                            +  +----------------------------+
                                |                            |  | Unused                     |
                                |                            |  |                            |
                                +                            +  +---------------------

**Expected:** +------------------------+---+
| -4                     | 0 | 
+------------------------+---+
...
+----------------------------+
| 100                    | 0 |
+------------------------+---+
...
root@kali:/media/sf_CTFs/pico/Heap_overflow# python exploit.py
[*] '/media/sf_CTFs/pico/Heap_overflow/vuln'
    Arch:     i386-32-little
    RELRO:    Partial RELRO
    Stack:    Canary found
    NX:       NX disabled
    PIE:      No PIE (0x8048000)
    RWX:      Has RWX segments
[+] Connecting to 2019shell1.picoctf.com on port 22: Done
[*] dvdalt@2019shell1.picoctf.com:
    Distro    Ubuntu 18.04
    OS:       linux
    Arch:     amd64
    Version:  4.15.0
    ASLR:     Enabled
[+] Opening new channel: 'pwd': Done
[+] Receiving all data: Done (13B)
[*] Closed SSH channel with 2019shell1.picoctf.com
[*] Working directory: '/tmp/tmp.79dCV2wlSk'
[+] Opening new channel: 'ln -s /home/dvdalt/* .': Done
[+] Receiving all data: Done (0B)
[*] Closed SSH channel with 2019shell1.picoctf.com
[*] Working directory: '/problems/heap-overflow_2_de0f6daa62288c9b3afb950888dc7166'
[+] Starting remote process '/problems/heap-overflow_2_de0f6daa62288c9b3afb950888dc7166/vuln' on 2019shell1.picoctf.com:

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/Heap_overflow.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/Heap_overflow.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
