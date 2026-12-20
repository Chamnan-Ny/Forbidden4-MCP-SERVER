# Sunshine CTF 2017 Alternate Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0B537E78CB81B7DE`
> Repository: guyinatuxedo/nightmare
> Original path: modules/11-index/sunshinectf2017_alternatesolution/readme.md
> Source: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/11-index/sunshinectf2017_alternatesolution/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Sunshine CTF 2017 Alternate Solution.

## Concept

Public write-up for Sunshine CTF 2017 Alternate Solution.

## Objective

Reproduce the documented solution for Sunshine CTF 2017 Alternate Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

checksec, file, ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file alternate_solution
alternate_solution: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/l, for GNU/Linux 3.2.0, BuildID[sha1]=71145a1bcd538b6d000dfce2357c01cfe53a3db9, not stripped
pwn checksec alternate_solution
[*] '/Hackery/pod/modules/index/sunshinectf2017_alternatesolution/alternate_solution'
    Arch:     amd64-64-little
    RELRO:    Full RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      PIE enabled
./alternate_solution
15935728
Too high just like your hopes of reaching the bottom.
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
undefined8 main(void)

{
  long lVar1;
  FILE *flagFile;
  char *pcVar2;
  long in_FS_OFFSET;
  double inpFloat;
  char input [10];
  char flagBuf [56];
  long canary;
 
  lVar1 = *(long *)(in_FS_OFFSET + 0x28);
  fgets(input,10,stdin);
  inpFloat = atof(input);
  if ((float)inpFloat < 37.35928345) {
    puts("Too low just like you\'re chances of reaching the bottom.");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (37.35928345 < (float)inpFloat) {
    puts("Too high just like your hopes of reaching the bottom.");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  flagFile = fopen("flag.txt","r");
  while( true ) {
    pcVar2 = fgets(flagBuf,0x32,flagFile);
    if (pcVar2 == (char *)0x0) break;
    printf("%s",flagBuf);
  }
  if (lVar1 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return 0;
}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
./alternate_solution
37.35928345
Too low just like you're chances of reaching the bottom.
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
./alternate_solution
nan
<REDACTED_FLAG>
```

## Source

- Repository: `guyinatuxedo/nightmare`
- Path: `modules/11-index/sunshinectf2017_alternatesolution/readme.md`
- Commit: `c1d643aeade6893944fea413694dbd46f56fa197`
- URL: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/11-index/sunshinectf2017_alternatesolution/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
