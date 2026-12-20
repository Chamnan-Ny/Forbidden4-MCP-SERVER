# ono2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-325C71693E01F884`
> Repository: dicegang/dicectf-quals-2025-challenges
> Original path: rev/ono/ono2.c
> Source: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/rev/ono/ono2.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2025 Challenges
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include  include "ono3.h"

## Concept

define _GNU_SOURCE include  include  include  include  include "ono3.h"

## Objective

Use the documented ono2 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- ono2
- reverse_engineering

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include  include "ono3.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: ono2

Run the documented ono2 script with challenge-specific values.

```c
#define _GNU_SOURCE

#include 
#include 
#include 
#include 
#include "ono3.h"

int main(int argc, char* argv[], char* envp[]) {
    unsigned long long n, orig;
    sscanf(argv[0], "%llu", &n);
    orig = n;
    char* cptr = envp[0] + 5;
    while (*cptr) {
        if (*cptr % 2) {
            n = (n > 45);
        } else {
            n *= 1337;
        }
        cptr ++;
    }
    if (n != 17705312960230358457ULL) {
        puts("oño.");
        return 1;
    }
    int fd = memfd_create("oño", 0);
    unsigned long long* ptr;
    for (int i = 0; i < sizeof(data) - sizeof(*ptr); i ++) {
        ptr = (unsigned long long*)(data + i);
        *ptr *= orig;
    }
    write(fd, data, sizeof(data));
    char env[26];
    char* const newenv[] = {env, NULL};
    unsigned long long prev;
    sscanf(envp[0] + 5, "%llu", &prev);
    prev ^= orig;
    snprintf(env, 26, "oño=%llu", prev);
    fexecve(fd, argv + 1, newenv);
    puts("oño.");
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2025-challenges`
- Path: `rev/ono/ono2.c`
- Commit: `0dc2f550a9c7666f11c4fa85efb313292dd518df`
- URL: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/rev/ono/ono2.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
