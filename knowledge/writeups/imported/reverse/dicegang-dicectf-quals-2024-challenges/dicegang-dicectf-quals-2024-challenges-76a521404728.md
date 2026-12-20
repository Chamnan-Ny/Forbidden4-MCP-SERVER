# pshufb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D219FD2787815BF8`
> Repository: dicegang/dicectf-quals-2024-challenges
> Original path: rev/scrambled-up/src/harness/src/modules/pshufb.c
> Source: https://github.com/dicegang/dicectf-quals-2024-challenges/blob/d7f5441edb95f3a98cb49e61b1a608938dacb2a0/rev/scrambled-up/src/harness/src/modules/pshufb.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2024 Challenges
**Difficulty:** 

## Description

include  include  include  include "interface.h"

## Concept

include  include  include  include "interface.h"

## Objective

Use the documented pshufb script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- pshufb
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  include  include "interface.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: pshufb

Run the documented pshufb script with challenge-specific values.

```c
#include 
#include 
#include 

#include "interface.h"

struct module_args pshufb(struct module_args args, struct module_env env) {
    uint8_t mapping[] = {15, 13, 7, 8, 5, 3, 6, 4, 14, 0, 2, 11, 9, 12, 10, 1};
    _Static_assert(sizeof(mapping) == 16);

    uint8_t real_selector[16];
    for (uint8_t i = 0; i < 16; ++i) {
        real_selector[i] = mapping[args.args[1].string.data[i] ^ 78];
    }

    __m128i source = _mm_loadu_si128((__m128i *) args.args[0].string.data);
    __m128i selector = _mm_loadu_si128(real_selector);

    __m128i result = _mm_shuffle_epi8(source, selector);

    uint8_t *result_out = env.malloc(16);
    _mm_storeu_si128((__m128i *) result_out, result);

    return (struct module_args){
        .num_args = 1,
        .args = {
            [0] = create_value_string(result_out, 16),
        },
    };
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2024-challenges`
- Path: `rev/scrambled-up/src/harness/src/modules/pshufb.c`
- Commit: `d7f5441edb95f3a98cb49e61b1a608938dacb2a0`
- URL: https://github.com/dicegang/dicectf-quals-2024-challenges/blob/d7f5441edb95f3a98cb49e61b1a608938dacb2a0/rev/scrambled-up/src/harness/src/modules/pshufb.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
