# challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA4EF84382645E25`
> Repository: PWrWhiteHats/BtS-2026-Writeups
> Original path: re/flagchecker/challenge/source/src/challenge.c
> Source: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/re/flagchecker/challenge/source/src/challenge.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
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

Use the documented challenge script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- challenge
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at https://mozilla.org/MPL/2.0/.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```c
/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at https://mozilla.org/MPL/2.0/. */

#include 
#include 
#include 
#include 

#include "flag_target.h"
#include "transform.h"

static int verify(const char *input) {
    if (strlen(input) \n", stderr);
        return 2;
    }
    if (verify(argv[1])) {
        printf("correct: %s\n", argv[1]);
        return 0;
    }
    fputs("nope.\n", stderr);
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `PWrWhiteHats/BtS-2026-Writeups`
- Path: `re/flagchecker/challenge/source/src/challenge.c`
- Commit: `64019cc2850bad31610780ce87689b74d3dc3977`
- URL: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/re/flagchecker/challenge/source/src/challenge.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
