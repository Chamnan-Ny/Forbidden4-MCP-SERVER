# makeflag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86995BF1FF076E3B`
> Repository: PWrWhiteHats/BtS-2026-Writeups
> Original path: re/flagchecker/challenge/source/src/makeflag.c
> Source: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/re/flagchecker/challenge/source/src/makeflag.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at https://mozilla.org/MPL/2.0/.

## Concept

This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at https://mozilla.org/MPL/2.0/.

## Objective

Use the documented makeflag script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- makeflag
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at https://mozilla.org/MPL/2.0/.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: makeflag

Run the documented makeflag script with challenge-specific values.

```c
/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at https://mozilla.org/MPL/2.0/. */

#include 
#include 
#include 
#include 

#include "transform.h"

const char flag[] = "<REDACTED_FLAG>";

int main(void) {
    size_t n = strlen(flag);

    mpz_t y, mask;
    mpz_inits(y, mask, NULL);
    mix(y, flag, n);

    size_t bits = n * 8;
    mpz_set_ui(mask, 1);
    mpz_mul_2exp(mask, mask, bits);
    mpz_sub_ui(mask, mask, 1);
    mpz_xor(y, y, mask);

    char *hex = mpz_get_str(NULL, 16, y);

    printf("#pragma once\n\n");
    printf("#define FLAG_LEN %zu\n\n", n);
    printf("#define FLAG_TARGET_HEX \"%s\"\n", hex);

    free(hex);
    mpz_clears(y, mask, NULL);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `PWrWhiteHats/BtS-2026-Writeups`
- Path: `re/flagchecker/challenge/source/src/makeflag.c`
- Commit: `64019cc2850bad31610780ce87689b74d3dc3977`
- URL: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/re/flagchecker/challenge/source/src/makeflag.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
