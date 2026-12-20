# alu

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-126091B2C0C7953C`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: rev/ghost_in_the_machine/solution/vm_src/src/alu.c
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/rev/ghost_in_the_machine/solution/vm_src/src/alu.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

include "alu.h" include  include "alu.h" include

## Concept

include "alu.h" include  include "alu.h" include

## Objective

Use the documented alu script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- alu
- reverse_engineering

## Phases

### analysis: Review the documented script

include "alu.h" include  include "alu.h" include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: alu

Run the documented alu script with challenge-specific values.

```c
#include "alu.h"
#include 

#include "alu.h"
#include 

void ALU(ALU_IN* in, ALU_OUT* out) {
    uint8_t flag = in->flag;
    uint16_t x = in->x;
    uint16_t y = in->y;
    uint16_t result;
    uint32_t sum;

    if (zx(flag)) {
        x = 0;
    }
    if (nx(flag)) {
        x = ~x;
    }

    if (zy(flag)) {
        y = 0;
    }
    if (ny(flag)) {
        y = ~y;
    }

    if (f(flag)) {
        result = x & y;
        out->out_flag = 0;
    } else {
        sum = (uint32_t)x + (uint32_t)y + ((uint32_t) (cin(flag)));
        result = (uint16_t)sum;
        out->out_flag = (sum >> 16) & 0x1 ? (1 out = result;

    out->out_flag |= (result == 0) ? 1 : 0;
    out->out_flag |= ((result >> 15) & 1) << 1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `rev/ghost_in_the_machine/solution/vm_src/src/alu.c`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/rev/ghost_in_the_machine/solution/vm_src/src/alu.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
