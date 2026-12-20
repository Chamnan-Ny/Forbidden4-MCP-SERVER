# util

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-052BE04BD75D7D85`
> Repository: jesusgavancho/CTFd
> Original path: services/HighLow/src/util.c
> Source: https://github.com/jesusgavancho/CTFd/blob/8d97031388dc7cef1e8ec1c7aeca7f85443973d8/services/HighLow/src/util.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTFd
**Difficulty:** 

## Description

include  include  include "util.h" include "client.h" define PTR_IDX(i,j) ((i)*16+(j))

## Concept

include  include  include "util.h" include "client.h" define PTR_IDX(i,j) ((i)*16+(j))

## Objective

Use the documented util script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- util
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include "util.h" include "client.h" define PTR_IDX(i,j) ((i)*16+(j))

**Expected:** The script's inputs and assumptions match the target.

### exploitation: util

Run the documented util script with challenge-specific values.

```c
#include 
#include 
#include "util.h"
#include "client.h"

void dump_hex(void * ptr, int num) {
    unsigned char * addr = (unsigned char *)ptr;
#define PTR_IDX(i,j) ((i)*16+(j))
    long i, j;
    for (i = 0; i < (num + 15) / 16; i++) {
        printf("%08lx: ", (unsigned long)addr + (i * 16));
        for (j = 0; j < 16; j++) {
            if (j == 8) {
                printf(" ");
            }
            if (PTR_IDX(i,j) < num) {
                printf("%02x ", addr[PTR_IDX(i,j)]);
            } else {
                printf("   ");
            }
        }
        printf("  ");
        for (j = 0; j < 16 && PTR_IDX(i,j) < num; j++) {
            if (j == 8) {
                printf(" ");
            }
            printf("%c", isprint(addr[PTR_IDX(i,j)]) ? addr[PTR_IDX(i,j)] : '.');
        }

        printf("\n");
    }
#undef PTR_IDX
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `jesusgavancho/CTFd`
- Path: `services/HighLow/src/util.c`
- Commit: `8d97031388dc7cef1e8ec1c7aeca7f85443973d8`
- URL: https://github.com/jesusgavancho/CTFd/blob/8d97031388dc7cef1e8ec1c7aeca7f85443973d8/services/HighLow/src/util.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
