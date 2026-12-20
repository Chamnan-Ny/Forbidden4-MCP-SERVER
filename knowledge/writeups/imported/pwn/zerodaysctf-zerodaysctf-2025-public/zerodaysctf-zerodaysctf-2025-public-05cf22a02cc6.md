# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-471B40BF12BA0602`
> Repository: ZeroDaysCTF/ZeroDaysCTF_2025_Public
> Original path: Pwn/JustAnotherReturn/src/chall.c
> Source: https://github.com/ZeroDaysCTF/ZeroDaysCTF_2025_Public/blob/5cd356dda8f8fd43c467819821f199347cd6bb27/Pwn/JustAnotherReturn/src/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** ZeroDaysCTF 2025 Public
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include  include

## Concept

define _GNU_SOURCE include  include  include  include  include

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- binary_exploitation

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#define _GNU_SOURCE
#include 
#include 
#include 
#include 
#include 

__attribute__((constructor)) void setup() {
    setbuf(stdin, NULL);
    setbuf(stdout, NULL);
    setbuf(stderr, NULL);
}

void setup_seccomp() {
    scmp_filter_ctx ctx = seccomp_init(SCMP_ACT_ALLOW); // allow all by default

    seccomp_rule_add(ctx, SCMP_ACT_KILL, SCMP_SYS(execve), 0);
    seccomp_rule_add(ctx, SCMP_ACT_KILL, SCMP_SYS(execveat), 0);

    seccomp_rule_add(ctx, SCMP_ACT_KILL, SCMP_SYS(fork), 0);
    seccomp_rule_add(ctx, SCMP_ACT_KILL, SCMP_SYS(vfork), 0);
    seccomp_rule_add(ctx, SCMP_ACT_KILL, SCMP_SYS(clone), 0);

    seccomp_load(ctx);
}

void vuln() {
    char buf[64];
    puts("Input:");
    read(0, buf, 256);
}

void freestuff(){
    asm("pop %rdi; ret;");
}

void jack();

int main() {
    setup_seccomp();
    jack();
    vuln();
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ZeroDaysCTF/ZeroDaysCTF_2025_Public`
- Path: `Pwn/JustAnotherReturn/src/chall.c`
- Commit: `5cd356dda8f8fd43c467819821f199347cd6bb27`
- URL: https://github.com/ZeroDaysCTF/ZeroDaysCTF_2025_Public/blob/5cd356dda8f8fd43c467819821f199347cd6bb27/Pwn/JustAnotherReturn/src/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
