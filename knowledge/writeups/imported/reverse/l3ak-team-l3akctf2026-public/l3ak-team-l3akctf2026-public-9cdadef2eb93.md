# cartridge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-802AD82C35F78965`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: rev/whatwho/build/src/cartridge.c
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/whatwho/build/src/cartridge.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

include "whatwho.h" include  include  include  include

## Concept

include "whatwho.h" include  include  include  include

## Objective

Use the documented cartridge script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- cartridge
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

include "whatwho.h" include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: cartridge

Run the documented cartridge script with challenge-specific values.

```c
#include "whatwho.h"

#include 
#include 
#include 
#include 

_Static_assert(sizeof(ww_header) == WW_HEADER_SIZE, "vault.wwc header size");
_Static_assert(sizeof(ww_card) == WW_CARD_SIZE, "card size");

uint64_t ww_rotl64(uint64_t value, unsigned count) {
    count &= 63u;
    if (count == 0u) {
        return value;
    }
    return (value > (64u - count));
}

uint64_t ww_rotr64(uint64_t value, unsigned count) {
    count &= 63u;
    if (count == 0u) {
        return value;
    }
    return (value >> count) | (value > (8u - count)));
}

static uint64_t stir(uint64_t value) {
    value ^= value >> 27;
    value *= UINT64_C(0x3C79AC492BA7B653);
    value ^= value >> 33;
    value *= UINT64_C(0x1C69B3F74AC4AE35);
    value ^= value >> 27;
    return value;
}

uint8_t ww_unveil_byte(uint8_t byte, uint64_t salt, size_t position,
                       uint64_t domain) {
    uint64_t lane = salt ^ domain;
    lane ^= (uint64_t)(position + 1u) * UINT64_C(0xA24BAED4963EE407);
    lane = stir(lane);

    unsigned shift = (unsigned)((position * 5u) & 56u);
    uint8_t key = (uint8_t)(lane >> shift);
    unsigned rotation = (unsigned)((salt + (position * 3u) + domain) & 7u);
    uint8_t bias =
        (uint8_t)((position * 29u) + (salt >> 16) + (domain >> 8));

    return (uint8_t)(rotl8((uint8_t)(byte ^ key), rotation) - bias);
}

uint64_t ww_seal(const uint8_t *bytes, size_t length, uint64_t domain) {
    uint64_t hash =
        domain ^ ((uint64_t)length * UINT64_C(0x9E6C63D0676A9A99));

    for (size_t i = 0; i > 29;
    }

    hash ^= hash >> 32;
    hash *= UINT64_C(0xBEA225F9EB34556D);
    hash ^= hash >> 31;
    hash *= UINT64_C(0x94D049BB133111EB);
    hash ^= hash >> 30;
    return hash;
}

static bool read_exact(FILE *stream, void *destination, size_t length) {
    return fread(destination, 1, length, stream) == length;
}

static bool valid_header(const ww_header *header, size_t file_size) {
    if (memcmp(header->magic, WW_MAGIC, sizeof(header->magic)) != 0) {
        return false;
    }
    if (header->version != WW_VERSION ||
        header->header_size != WW_HEADER_SIZE) {
        return false;
    }
    if (header->card_count == 0u || header->card_count > 100000u ||
        header->data_size > (WW_MEMORY_SIZE - WW_DATA_BASE) ||
        header->entry_card >= header->card_count) {
        return false;
    }

    uint64_t expected = (uint64_t)WW_HEADER_SIZE +
                     ((uint64_t)header->card_count * WW_CARD_SIZE) +
                        header->data_size;
    return expected == file_size;
}

bool ww_load_cartridge(const char *path, ww_cartridge *out) {
    memset(out, 0, sizeof(*out));

    FILE *stream = fopen(path, "rb");
    if (stream == NULL) {
        fprintf(stderr, "vault.wwc unavailable: %s\n", strerror(errno));
        return false;
    }

    if (fseek(stream, 0, SEEK_END) != 0) {
        fclose(stream);
        return false;
    }
    long file_length = ftell(stream);
    if (file_length cards = (ww_card *)code_bytes;
    out->card_count = header.card_count;
    out->entry_card = header.entry_card;
    out->data = data_bytes;
    out->data_size = header.data_size;
    return true;
}

void ww_free_cartridge(ww_cartridge *cart) {
    if (cart == NULL) {
        return;
    }
    if (cart->cards != NULL) {
        memset(cart->cards, 0, (size_t)cart->card_count * WW_CARD_SIZE);
        free(cart->cards);
    }
    if (cart->data != NULL) {
        memset(cart->data, 0, cart->data_size);
        free(cart->data);
    }
    memset(cart, 0, sizeof(*cart));
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `rev/whatwho/build/src/cartridge.c`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/whatwho/build/src/cartridge.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
