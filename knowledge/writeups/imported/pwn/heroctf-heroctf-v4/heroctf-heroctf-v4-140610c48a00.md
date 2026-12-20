# Generator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-085491F1656A2FA7`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Pwn/Generator/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Pwn/Generator/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

Login and get the flag! Host : pwn.heroctf.fr Port : 8000 Format : <REDACTED_FLAG> Author : SoEasY

## Concept

Login and get the flag! Host : pwn.heroctf.fr Port : 8000 Format : <REDACTED_FLAG> Author : SoEasY

## Objective

Reproduce the documented solution for Generator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

python, pwntools, checksec

## Phases

### analysis: Write up

Let's start this challenge by making a checksec on the binary: Then, an input is asked to the user on 100 bytes to fit in a char[5] --> evident buffer overflow here, but the trick is that it has to start with "yes" without what exit(1) will be called and the main return will never be called. Then, we can observe a symbol called interesting, let's see what's going on there: Nice ! we've got everything here to make our ROPchain that will execute execve("/bin/sh"). This is the plan: xor random_str

```bash
checksec ./Generator
[*] '/home/soeasy/GitHub/HeroCTF_v4/Pwn/Generator/Generator'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)
```

**Expected:** return will never be called.

### analysis: Write up (command 2)

Let's start this challenge by making a checksec on the binary: Then, an input is asked to the user on 100 bytes to fit in a char[5] --> evident buffer overflow here, but the trick is that it has to start with "yes" without what exit(1) will be called and the main return will never be called. Then, we can observe a symbol called interesting, let's see what's going on there: Nice ! we've got everything here to make our ROPchain that will execute execve("/bin/sh"). This is the plan: xor random_str

```c
int __cdecl main(int argc, const char **argv, const char **envp){
  unsigned int v3; // eax
  char s[5]; // [rsp+7h] [rbp-9h] BYREF
  int i; // [rsp+Ch] [rbp-4h]

  v3 = time(0LL);
  srand(v3);

  for ( i = 0; i <= 6; ++i )
    random_str[i] = rand() % 94 + 33;

  random_str_last_byte = 0;

  printf("Random string generated: %s\n", random_str);
  printf("Are you satisfied by this application ? (yes/no) ");
  fflush(_bss_start);
  fgets(s, 100, stdin);

  if ( strncmp(s, "yes", 3uLL) ){
    printf("Sorry to read this, we will do our best to give you a better user experience...%c", 10LL);
    fflush(_bss_start);
    exit(1);
  }

  printf("Nice ! Rate us on the playstore: %s\n", playstore_link);
  fflush(_bss_start);
  return 0;
}
```

**Expected:** return will never be called.

### analysis: Write up (command 3)

Let's start this challenge by making a checksec on the binary: Then, an input is asked to the user on 100 bytes to fit in a char[5] --> evident buffer overflow here, but the trick is that it has to start with "yes" without what exit(1) will be called and the main return will never be called. Then, we can observe a symbol called interesting, let's see what's going on there: Nice ! we've got everything here to make our ROPchain that will execute execve("/bin/sh"). This is the plan: xor random_str

```nasm
.text:0x401216     endbr64
.text:0x40121A     push    rbp
.text:0x40121B     mov     rbp, rsp
.text:0x40121E     xor     [rdi], rsi
.text:0x401221     retn

.text:0x401222     pop     rdi
.text:0x401223     pop     rsi
.text:0x401224     pop     rdx
.text:0x401225     retn

.text:0x401226     xchg    rax, rdx
.text:0x401228     retn

.text:0x401229     syscall
```

**Expected:** return will never be called.

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Pwn/Generator/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Pwn/Generator/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
