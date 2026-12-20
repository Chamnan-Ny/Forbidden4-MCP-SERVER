# cartridge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9D5092B50226F3AE`
> Repository: TechDudie/uiuctf2026
> Original path: sparxie-vanishing-encore/source/src/cartridge.c
> Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/sparxie-vanishing-encore/source/src/cartridge.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uiuctf 2026
**Difficulty:** 

## Description

include "cartridge.h" include  include  include  define HEADER_SIZE 32u define MAX_CHUNK (64u * 1024u)

## Concept

include "cartridge.h" include  include  include  define HEADER_SIZE 32u define MAX_CHUNK (64u * 1024u)

## Objective

Use the documented cartridge script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- cartridge
- miscellaneous

## Phases

### analysis: Review the documented script

include "cartridge.h" include  include  include  define HEADER_SIZE 32u define MAX_CHUNK (64u * 1024u)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: cartridge

Run the documented cartridge script with challenge-specific values.

```c
#include "cartridge.h"

#include 
#include 
#include 

#define HEADER_SIZE 32u
#define MAX_CHUNK (64u * 1024u)

static uint32_t load32(const uint8_t *p) {
  return (uint32_t)p[0] | ((uint32_t)p[1] > (32u - count));
}

static uint32_t mix(uint32_t value) {
  value ^= value >> 16;
  value *= UINT32_C(0x7feb352d);
  value ^= value >> 15;
  value *= UINT32_C(0x846ca68b);
  return value ^ (value >> 16);
}

static uint32_t checksum(const uint8_t *data, size_t length, uint32_t seed) {
  uint32_t state = seed ^ UINT32_C(0x53505849);
  for (size_t i = 0; i  MAX_CHUNK ||
      input_len != HEADER_SIZE + (size_t)plain_len) {
    snprintf(error, error_len, "the engagement numbers do not add up (%zu/%zu)",
             input_len, HEADER_SIZE + (size_t)plain_len);
    return -1;
  }
  if (lanes != 4 ||
      header_tag != mix(nonce ^ plain_len ^ UINT32_C(0xa11ce5ed))) {
    snprintf(error, error_len, "the broadcast mask slipped");
    return -1;
  }

  uint8_t *plain = (uint8_t *)malloc(plain_len);
  if (plain == NULL) {
    snprintf(error, error_len, "Planarcadia ran out of bandwidth");
    return -1;
  }

  uint32_t state[4] = {
      mix(nonce ^ UINT32_C(0x243f6a88)), mix(nonce ^ UINT32_C(0x85a308d3)),
      mix(nonce ^ UINT32_C(0x13198a2e)), mix(nonce ^ UINT32_C(0x03707344))};
  for (uint32_t i = 0; i > ((i & 3u) * 8u));
    plain[i] = input[HEADER_SIZE + i] ^ key ^ (uint8_t)(i * 29u);
  }

  uint32_t actual = checksum(plain, plain_len, nonce);
  uint32_t expected_encore = mix(claimed ^ nonce ^ UINT32_C(0xe1a7104e));
  if (actual != claimed || encore != expected_encore) {
    free(plain);
    snprintf(error, error_len, "the audience rejected this cut (%08x/%08x)",
             actual, claimed);
    return -1;
  }

  *output = plain;
  *output_len = plain_len;
  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TechDudie/uiuctf2026`
- Path: `sparxie-vanishing-encore/source/src/cartridge.c`
- Commit: `af34dbc732bb0be0c27423b05f05b39b716808c6`
- URL: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/sparxie-vanishing-encore/source/src/cartridge.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
