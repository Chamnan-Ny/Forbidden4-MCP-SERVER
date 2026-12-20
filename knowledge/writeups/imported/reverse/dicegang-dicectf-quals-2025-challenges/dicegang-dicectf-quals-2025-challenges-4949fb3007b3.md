# ono

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC194F75FF60B71E`
> Repository: dicegang/dicectf-quals-2025-challenges
> Original path: rev/ono/ono.c
> Source: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/rev/ono/ono.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2025 Challenges
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include  include "ono2.h"

## Concept

define _GNU_SOURCE include  include  include  include  include "ono2.h"

## Objective

Use the documented ono script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- ono
- reverse_engineering

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include  include "ono2.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: ono

Run the documented ono script with challenge-specific values.

```c
#define _GNU_SOURCE

#include 
#include 
#include 
#include 
#include "ono2.h"

int main(void) {
    printf("oño? ");
    fflush(stdout);
    char inp[64];
    fgets(inp, sizeof(inp), stdin);
    size_t len = strcspn(inp, "\n");
    inp[len] = '\0';
    if (len != 32) {
        puts("oño.");
        return 1;
    }
    unsigned long long* ptr = (unsigned long long*) inp;
    unsigned long long n0 = ptr[0];
    char n1[21];
    char n2[21];
    char n3[21];
    char env[26];
    char* const argv[] = {n1, n2, n3, NULL};
    char* const envp[] = {env, NULL};
    for (int i = 0; i > 57);
        }
        if (i == 0) {
            snprintf(env, 26, "oño=%llu", n0);
        }
    }
    write(fd, data, sizeof(data));
    fexecve(fd, argv, envp);
    puts("oño.");
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2025-challenges`
- Path: `rev/ono/ono.c`
- Commit: `0dc2f550a9c7666f11c4fa85efb313292dd518df`
- URL: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/rev/ono/ono.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
