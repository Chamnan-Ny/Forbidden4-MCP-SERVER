# 33. Atropos' Thread

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A68A42CACD4D4C12`
> Repository: Cryptonite-MIT/LabyrinthCTF-2026
> Original path: 33_Atropos'_Thread/README.md
> Source: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/33_Atropos'_Thread/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** LabyrinthCTF 2026
**Difficulty:** 

## Description

It seems that your break in and escape attempt have been noticed by the higher ups at Minos Corp. They command Atropos of the three fates to cut the thread of your life. Will you let it end like this?

## Concept

It seems that your break in and escape attempt have been noticed by the higher ups at Minos Corp. They command Atropos of the three fates to cut the thread of your life. Will you let it end like this?

## Objective

Reproduce the documented solution for 33. Atropos' Thread and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

python, pwntools, checksec, file, docker

## Phases

### exploitation: Solve

We get a single binary chall and a Dockerfile. Checking the Dockerfile we get that glibc is 2.35. Checking out the binary we see that its a normal x86-64 dynamically linked binary. Now we look at the protections, doing checksec on the binary reveals that, It's non-PIE and it isn't stripped, so we have fixed address for data inside the binary itself. Then we see Full RELRO and a canary, so GOT overwrite is not possible and no stack smash. Now checking out the decomp the whole program is tiny, the

```bash
file chall
chall: ELF 64-bit LSB executable, x86-64, version 1 (SYSV),
       dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2,
       ... not stripped
```

**Expected:** __tls_get_addr   @ 0x181d0
l_info[13]       @ 0x3b3f0   (DT_FINI slot inside _rtld_global)

### exploitation: Solve (command 2)

We get a single binary chall and a Dockerfile. Checking the Dockerfile we get that glibc is 2.35. Checking out the binary we see that its a normal x86-64 dynamically linked binary. Now we look at the protections, doing checksec on the binary reveals that, It's non-PIE and it isn't stripped, so we have fixed address for data inside the binary itself. Then we see Full RELRO and a canary, so GOT overwrite is not possible and no stack smash. Now checking out the decomp the whole program is tiny, the

```bash
checksec ./chall
Arch:     amd64-64-little
RELRO:    Full RELRO
Stack:    Canary found
NX:       NX enabled
PIE:      No PIE (0x400000)
```

**Expected:** __tls_get_addr   @ 0x181d0
l_info[13]       @ 0x3b3f0   (DT_FINI slot inside _rtld_global)

### exploitation: Solve (command 3)

We get a single binary chall and a Dockerfile. Checking the Dockerfile we get that glibc is 2.35. Checking out the binary we see that its a normal x86-64 dynamically linked binary. Now we look at the protections, doing checksec on the binary reveals that, It's non-PIE and it isn't stripped, so we have fixed address for data inside the binary itself. Then we see Full RELRO and a canary, so GOT overwrite is not possible and no stack smash. Now checking out the decomp the whole program is tiny, the

```c
int __fastcall __noreturn main(int argc, const char **argv, const char **envp)
{
  _QWORD *v3; // [rsp+8h] [rbp-18h] BYREF
  __int64 v4[2]; // [rsp+10h] [rbp-10h] BYREF

  v4[1] = __readfsqword(0x28u);
  setup(argc, argv, envp);
  printf("a thread of fate reveals itself: %p\n", &_tls_get_addr);
  printf("an offering to the moirai: ");
  read(0, &bruh, 0x18uLL);
  puts("Tell me the thread and the fate which should be replaced");
  printf("Thread fate: ");
  if ( (unsigned int)__isoc99_scanf("%llu %llu", &v3, v4) != 2 )
    exit(1);
  *v3 = v4[0];
  exit(0);
}
```

**Expected:** __tls_get_addr   @ 0x181d0
l_info[13]       @ 0x3b3f0   (DT_FINI slot inside _rtld_global)

## Source

- Repository: `Cryptonite-MIT/LabyrinthCTF-2026`
- Path: `33_Atropos'_Thread/README.md`
- Commit: `0eb9e29e23806224cfb92a1fe439726b29a17ce6`
- URL: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/33_Atropos'_Thread/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
