# ono3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8745AFE4DE1528B3`
> Repository: dicegang/dicectf-quals-2025-challenges
> Original path: rev/ono/ono3.c
> Source: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/rev/ono/ono3.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2025 Challenges
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include  include  include  include "ono4.h"

## Concept

define _GNU_SOURCE include  include  include  include  include  include  include "ono4.h"

## Objective

Use the documented ono3 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- ono3
- reverse_engineering

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include  include  include  include "ono4.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: ono3

Run the documented ono3 script with challenge-specific values.

```c
#define _GNU_SOURCE

#include 
#include 
#include 
#include 
#include 
#include 
#include "ono4.h"

unsigned long long mul = 15289878612725095770ULL;
unsigned long long add = 9093965228253084904ULL;

int main(int argc, char* argv[], char* envp[]) {
    unsigned long long prev, inp;
    sscanf(envp[0] + 5, "%llu", &prev);
    sscanf(argv[0], "%llu", &inp);
    if (inp % 1337 == 800) {
        puts("oño.");
        return 1;
    }
    inp = inp * mul + add;
    if (inp != prev) {
        puts("oño.");
        return 1;
    }
    inp = inp * mul + add;
    char env[26];
    char* const newenv[] = {env, NULL};
    snprintf(env, 26, "oño=%llu", inp);
    int fd = memfd_create("oño", 0);
    memfrob(data, sizeof(data));
    write(fd, data, sizeof(data));
    fexecve(fd, argv + 1, newenv);
    puts("oño.");
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2025-challenges`
- Path: `rev/ono/ono3.c`
- Commit: `0dc2f550a9c7666f11c4fa85efb313292dd518df`
- URL: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/rev/ono/ono3.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
