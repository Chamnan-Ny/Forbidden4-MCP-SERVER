# hash extender test

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D573DF6856EBA78`
> Repository: pwning/plaidctf2014
> Original path: crypto/parlor/hash_extender/hash_extender_test.c
> Source: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/crypto/parlor/hash_extender/hash_extender_test.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** PlaidCTF 2014
**Difficulty:** 

## Description

include "formats.h" include "hash_extender_engine.h" include "test.h"

## Concept

include "formats.h" include "hash_extender_engine.h" include "test.h"

## Objective

Use the documented hash extender test script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- hash extender test
- crypto

## Phases

### analysis: Review the documented script

include "formats.h" include "hash_extender_engine.h" include "test.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: hash extender test

Run the documented hash extender test script with challenge-specific values.

```c
#include "formats.h"
#include "hash_extender_engine.h"
#include "test.h"

int main(void)
{
  hash_test();
  format_test();
  test_report();

  return EXIT_SUCCESS;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `pwning/plaidctf2014`
- Path: `crypto/parlor/hash_extender/hash_extender_test.c`
- Commit: `1bf225f52a6501dac74044b176df39538de34c43`
- URL: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/crypto/parlor/hash_extender/hash_extender_test.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
