# Catalog

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A54FAABA30313E6B`
> Repository: Naetw/CTF-pwn-tips
> Original path: README.md
> Source: https://github.com/Naetw/CTF-pwn-tips/blob/201abcf505b4129e56ca7c13ea69ea9d160dd363/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** CTF Pwn Tips
**Difficulty:** 

## Description

CTF-pwn-tips ===========================

## Concept

CTF-pwn-tips ===========================

## Objective

Reproduce the documented solution for Catalog and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- read
- gdb
- [gdb peda](https://github.com/longld/peda)
- Manually

## Tools

netcat, python, pwntools, gdb, objdump, strings, radare2

## Phases

### analysis: read

read(stdin, buf, 40) It takes 40 bytes from the input, and it doesn't put NULL byte at the end of input. It seems safe, but it may have information leak. leakable E.g. memory layout If there is a printf or puts used to output the buf, it will keep outputting until reaching NULL byte. In this case, we can get 'A'*40 + '\xcd\xe1\xff\xff\xff\x7f'. fread(buf, 1, 40, stdin) Almost the same as read. leakable

**Expected:** 0x7fffffffdd00: 0x4141414141414141      0x4141414141414141
0x7fffffffdd10: 0x4141414141414141      0x4141414141414141
0x7fffffffdd20: 0x4141414141414141      0x00007fffffffe1cd

### analysis: gdb

Use p/x ((char )environ) in gdb, and the address of argv[0] will be the output - 0x10 E.g.

Documented artifact:
(gdb) p/x (char **)environ
$9 = 0x7fffffffde38
(gdb) x/gx 0x7fffffffde38-0x10
0x7fffffffde28: 0x00007fffffffe1cd
(gdb) x/s 0x00007fffffffe1cd
0x7fffffffe1cd: "/home/naetw/CTF/seccon2016/check/checker"

**Expected:** output - 0x10 E.

### analysis: [gdb peda](https://github.com/longld/peda)

Use searchmem "/home/naetw/CTF/seccon2016/check/checker" Then use searchmem $result_address

```bash
gdb-peda$ searchmem "/home/naetw/CTF/seccon2016/check/checker"
Searching for '/home/naetw/CTF/seccon2016/check/checker' in: None ranges
Found 3 results, display max 3 items:
[stack] : 0x7fffffffe1cd ("/home/naetw/CTF/seccon2016/check/checker")
[stack] : 0x7fffffffed7c ("/home/naetw/CTF/seccon2016/check/checker")
[stack] : 0x7fffffffefcf ("/home/naetw/CTF/seccon2016/check/checker")
gdb-peda$ searchmem 0x7fffffffe1cd
Searching for '0x7fffffffe1cd' in: None ranges
Found 2 results, display max 2 items:
   libc : 0x7ffff7dd33b8 --> 0x7fffffffe1cd ("/home/naetw/CTF/seccon2016/check/checker")
[stack] : 0x7fffffffde28 --> 0x7fffffffe1cd ("/home/naetw/CTF/seccon2016/check/checker")
```

### analysis: Manually

readelf -s $libc | grep ${function}@ E.g.

```bash
readelf -s libc-2.19.so | grep system@
    620: 00040310    56 FUNC    GLOBAL DEFAULT   12 __libc_system@@GLIBC_PRIVATE
   1443: 00040310    56 FUNC    WEAK   DEFAULT   12 system@@GLIBC_2.0
```

### analysis: Automatically

Use pwntools, then you can use it in your exploit script. E.g.

```python
from pwn import *

libc = ELF('libc.so')
system_off = libc.symbols['system']
```

### analysis: Automatically

Use pwntools E.g.

```python
from pwn import *

libc = ELF('libc.so')
...
sh = base + next(libc.search('sh\x00'))
binsh = base + next(libc.search('/bin/sh\x00'))
```

### analysis: Leak stack address

constraints: Have already leaked libc base address Can leak the content of arbitrary address There is a symbol environ in libc, whose value is the same as the third argument of main function, char envp. The value of char envp is on the stack, thus we can leak stack address with this symbol. 0x7ffff7a0e000 is current libc base address 0x3c5f38 is offset of environ in libc This manual explains details about environ.

Documented artifact:
(gdb) list 1
1       #include 
2       #include 
3
4       extern char **environ;
5
6       int main(int argc, char **argv, char **envp)
7       {
8           return 0;
9       }
(gdb) x/gx 0x7ffff7a0e000 + 0x3c5f38
0x7ffff7dd3f38 :       0x00007fffffffe230
(gdb) p/x (char **)envp
$12 = 0x7fffffffe230

### analysis: Secret of a mysterious section - .tls

constraints: Need malloc function and you can malloc with arbitrary size Arbitrary address leaking We make malloc use mmap to allocate memory(size 0x21000 is enough). In general, these pages will be placed at the address just before .tls section. There is some useful information on .tls, such as the address of main_arena, canary (value of stack guard), and a strange stack address which points to somewhere on the stack but with a fixed offset. Before calling mmap: After call mmap:

Documented artifact:
7fecbfe4d000-7fecbfe51000 r--p 001bd000 fd:00 131210         /lib/x86_64-linux-gnu/libc-2.24.so
7fecbfe51000-7fecbfe53000 rw-p 001c1000 fd:00 131210         /lib/x86_64-linux-gnu/libc-2.24.so
7fecbfe53000-7fecbfe57000 rw-p 00000000 00:00 0
7fecbfe57000-7fecbfe7c000 r-xp 00000000 fd:00 131206         /lib/x86_64-linux-gnu/ld-2.24.so
7fecc0068000-7fecc006a000 rw-p 00000000 00:00 0              <- .tls section
7fecc0078000-7fecc007b000 rw-p 00000000 00:00 0
7fecc007b000-7fecc007c000 r--p 00024000 fd:00 131206         /lib/x86_64-linux-gnu/ld-2.24.so
7fecc007c000-7fecc007d000 rw-p 00025000 fd:00 131206         /lib/x86_64-linux-gnu/ld-2.24.so

### analysis: Secret of a mysterious section - .tls (command 2)

constraints: Need malloc function and you can malloc with arbitrary size Arbitrary address leaking We make malloc use mmap to allocate memory(size 0x21000 is enough). In general, these pages will be placed at the address just before .tls section. There is some useful information on .tls, such as the address of main_arena, canary (value of stack guard), and a strange stack address which points to somewhere on the stack but with a fixed offset. Before calling mmap: After call mmap:

Documented artifact:
7fecbfe4d000-7fecbfe51000 r--p 001bd000 fd:00 131210         /lib/x86_64-linux-gnu/libc-2.24.so
7fecbfe51000-7fecbfe53000 rw-p 001c1000 fd:00 131210         /lib/x86_64-linux-gnu/libc-2.24.so
7fecbfe53000-7fecbfe57000 rw-p 00000000 00:00 0
7fecbfe57000-7fecbfe7c000 r-xp 00000000 fd:00 131206         /lib/x86_64-linux-gnu/ld-2.24.so
7fecc0045000-7fecc006a000 rw-p 00000000 00:00 0              <- memory of mmap + .tls section
7fecc0078000-7fecc007b000 rw-p 00000000 00:00 0
7fecc007b000-7fecc007c000 r--p 00024000 fd:00 131206         /lib/x86_64-linux-gnu/ld-2.24.so
7fecc007c000-7fecc007d000 rw-p 00025000 fd:00 131206         /lib/x86_64-linux-gnu/ld-2.24.so

### analysis: Predictable RNG(Random Number Generator)

When the binary uses the RNG to make the address of important information or sth, we can guess the same value if it's predictable. Assuming that it's predictable, we can use ctypes which is a build-in module in Python. ctypes allows calling a function in DLL(Dynamic-Link Library) or Shared Library. Therefore, if binary has an init_proc like this: Then we can use ctypes to get the same value of addr.

```c
srand(time(NULL));
while(addr <= 0x10000){
    addr = rand() & 0xfffff000;
}
secret = <REDACTED_SECRET>,0x1000,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS ,-1,0);
if(secret == -1){
    puts("mmap error");
    exit(0);
}
```

### analysis: Predictable RNG(Random Number Generator) (command 2)

When the binary uses the RNG to make the address of important information or sth, we can guess the same value if it's predictable. Assuming that it's predictable, we can use ctypes which is a build-in module in Python. ctypes allows calling a function in DLL(Dynamic-Link Library) or Shared Library. Therefore, if binary has an init_proc like this: Then we can use ctypes to get the same value of addr.

```python
import ctypes
LIBC = ctypes.cdll.LoadLibrary('/path/to/dll')
LIBC.srand(LIBC.time(0))
addr = LIBC.rand() & 0xfffff000
```

### analysis: Hijack hook function

constraints: Have libc base address Write to arbitrary address The program uses malloc, free or realloc. By manual: The GNU C Library lets you modify the behavior of malloc, realloc, and free by specifying appropriate hook functions. You can use these hooks to help you debug programs that use dynamic memory allocation, for example. There are hook variables declared in malloc.h and their default values are 0x0. malloc_hook free_hook ... Since they are used to help us debug programs, they are writ

Documented artifact:
0xf77228e0 :       0x00000000
0xf7722000 0xf7727000 rw-p      mapped

## Source

- Repository: `Naetw/CTF-pwn-tips`
- Path: `README.md`
- Commit: `201abcf505b4129e56ca7c13ea69ea9d160dd363`
- URL: https://github.com/Naetw/CTF-pwn-tips/blob/201abcf505b4129e56ca7c13ea69ea9d160dd363/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
