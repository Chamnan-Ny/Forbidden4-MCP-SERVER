---
id: script-util-69a87b
name: util
description: include include include "util.h" include "client.h" define PTR_IDX(i,j) ((i)*16+(j))
category: misc
triggers: [util, miscellaneous]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctfd-4d8f7808e2db
source_type: script
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# util

> Converted from a script record. **Reference only:** this is
> challenge-specific exploit or analysis code. Keep `auto: false`
> and `trusted: false` unless it is reviewed and tested against a
> fixture.

**Source:** `jesusgavancho-ctfd-4d8f7808e2db.json` (`TECH-052BE04BD75D7D85`)
**Source validation:** `imported`

## When to use

- util
- miscellaneous

## Steps

### 1. Review the documented script

include include include "util.h" include "client.h" define PTR_IDX(i,j) ((i)*16+(j))

**Expected:** The script's inputs and assumptions match the target.

### 2. util

Run the documented util script with challenge-specific values.

```bash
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

## Placeholders to review

`PTR_IDX`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
