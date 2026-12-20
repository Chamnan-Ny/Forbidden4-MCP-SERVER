# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02AE970BAD3C8C0E`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: binex/ieee_dancer/challenge/chall.c
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/binex/ieee_dancer/challenge/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

include  include  include  include  include  include  include

## Concept

include  include  include  include  include  include  include

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

void enable_seccomp() {
    scmp_filter_ctx ctx = seccomp_init(SCMP_ACT_KILL);
    if (!ctx) {
        perror("seccomp_init");
        exit(1);
    }

    seccomp_arch_remove(ctx, SCMP_ARCH_X32);

    seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(read), 0);
    seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(write), 0);
    seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(open), 0);
    seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(exit), 0);
    seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(exit_group), 0);

    if (seccomp_load(ctx)  100) {
        puts("too much");
        exit(0);
    }

    double *buf = calloc(n, sizeof(double));
    if (!buf) {
        perror("calloc");
        return 1;
    }

    for (int i = 0; i < n; i++) {
        scanf("%lf", &buf[i]);
    }

    size_t pagesize = sysconf(_SC_PAGESIZE);
    void *aligned = (void *) ((uintptr_t)buf & ~(pagesize - 1));

    if (mprotect(aligned, pagesize, PROT_READ | PROT_WRITE | PROT_EXEC) < 0) {
        perror("mprotect");
        return 1;
    }

    enable_seccomp();

    puts("draining in progress...");
    void (*func)() = (void *) buf;
    func();

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `binex/ieee_dancer/challenge/chall.c`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/binex/ieee_dancer/challenge/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
