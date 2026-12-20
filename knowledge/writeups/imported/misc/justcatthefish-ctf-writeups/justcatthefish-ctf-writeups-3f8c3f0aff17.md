# pwn Paragraph

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AFEA78380DFF22B8`
> Repository: justcatthefish/ctf-writeups
> Original path: 2024-11-23-Seccon-Quals13/pwn_Paragraph.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/pwn_Paragraph.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2024 11 23 Seccon Quals 13
**Difficulty:** 

## Description

Challenge code: checksec output: There is an obvious format string vulnerability. We overwrote GOT entry printf with scanf, so next printf is going to load our payload to the name variable which lives on stack. All we need to do is to ensure that our payload message matches format that scanf expets. This allowed us to perform a ROP to leak libc address and call main again. Using the same technique we did ROP to call system with /bin/sh as an argument. We overwrote the GOT entry for printf with scanf, so the next call to printf will load our payload into the name variable, which resides on the stack. All we need to do is ensure that our payload matches the format expected by scanf. This allow

## Concept

Challenge code: checksec output: There is an obvious format string vulnerability. We overwrote GOT entry printf with scanf, so next printf is going to load our payload to the name variable which lives on stack. All we need to do is to ensure that our payload message matches format that scanf expets. This allowed us to perform a ROP to leak libc address and call main again. Using the same technique we did ROP to call system with /bin/sh as an argument. We overwrote the GOT entry for printf with scanf, so the next call to printf will load our payload into the name variable, which resides on the stack. All we need to do is ensure that our payload matches the format expected by scanf. This allow

## Objective

Reproduce the documented solution for pwn Paragraph and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Paragraph
- Paragraph (command 2)

## Tools

checksec

## Phases

### analysis: Paragraph

Challenge code: checksec output: There is an obvious format string vulnerability. We overwrote GOT entry printf with scanf, so next printf is going to load our payload to the name variable which lives on stack. All we need to do is to ensure that our payload message matches format that scanf expets. This allowed us to perform a ROP to leak libc address and call main again. Using the same technique we did ROP to call system with /bin/sh as an argument. We overwrote the GOT entry for printf with s

```c
#include 

int main() {
  char name[24];
  setbuf(stdin, NULL);
  setbuf(stdout, NULL);

  printf("\"What is your name?\", the black cat asked.\n");
  scanf("%23s", name);
  printf(name);
  printf(" answered, a bit confused.\n\"Welcome to SECCON,\" the cat greeted %s warmly.\n", name);

  return 0;
}
```

**Expected:** output: There is an obvious format string vulnerability.

### analysis: Paragraph (command 2)

Challenge code: checksec output: There is an obvious format string vulnerability. We overwrote GOT entry printf with scanf, so next printf is going to load our payload to the name variable which lives on stack. All we need to do is to ensure that our payload message matches format that scanf expets. This allowed us to perform a ROP to leak libc address and call main again. Using the same technique we did ROP to call system with /bin/sh as an argument. We overwrote the GOT entry for printf with s

Documented artifact:
Arch:       amd64-64-little
    RELRO:      Partial RELRO
    Stack:      No canary found
    NX:         NX enabled
    PIE:        No PIE (0x400000)

**Expected:** output: There is an obvious format string vulnerability.

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2024-11-23-Seccon-Quals13/pwn_Paragraph.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/pwn_Paragraph.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
