# unmix

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB85A12FFC17C79E`
> Repository: PWrWhiteHats/BtS-2026-Writeups
> Original path: re/flagchecker/challenge/source/src/unmix.c
> Source: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/re/flagchecker/challenge/source/src/unmix.c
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

Use the documented unmix script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- unmix
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at https://mozilla.org/MPL/2.0/.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: unmix

Run the documented unmix script with challenge-specific values.

```c
/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at https://mozilla.org/MPL/2.0/. */

//TEST if math is mathing
#include 
#include 
#include 
#include 

#include "flag_target.h"
#include "transform.h"

int main(void) {
    size_t n = FLAG_LEN;

    mpz_t x, k, M, hi, lo, kinv;
    mpz_inits(x, k, M, hi, lo, kinv, NULL);
    mpz_set_ui(M, 1);
    mpz_mul_2exp(M, M, 8 * n);

    unsigned char *buf = calloc(n + 1, 1);

    mpz_set_str(x, FLAG_TARGET_HEX, 16);

    /* undo final XOR with M-1 (done in makeflag's main) */
    mpz_sub_ui(k, M, 1);
    mpz_xor(x, x, k);

    /* undo rotate left by ROT_R */
    unsigned long r = ROT_R % (8 * n);
    mpz_fdiv_q_2exp(lo, x, r);
    mpz_mul_2exp(hi, x, 8 * n - r);
    mpz_mod(hi, hi, M);
    mpz_ior(x, lo, hi);

    /* undo add_pos (byte-level, between GMP ops) */
    to_bytes(buf, n, x);
    for (size_t i = 0; i > ROL_R) | (buf[i] << (8 - ROL_R)));
    mpz_import(x, n, 1, 1, 0, 0, buf);

    /* undo xor K2 */
    mpz_set_str(k, K2_HEX, 16);
    mpz_xor(x, x, k);

    /* undo mul K1 */
    mpz_set_str(k, K1_HEX, 16);
    mpz_invert(kinv, k, M);
    mpz_mul(x, x, kinv);
    mpz_mod(x, x, M);

    to_bytes(buf, n, x);
    printf("%s\n", buf);

    free(buf);
    mpz_clears(x, k, M, hi, lo, kinv, NULL);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `PWrWhiteHats/BtS-2026-Writeups`
- Path: `re/flagchecker/challenge/source/src/unmix.c`
- Commit: `64019cc2850bad31610780ce87689b74d3dc3977`
- URL: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/re/flagchecker/challenge/source/src/unmix.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
