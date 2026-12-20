# loader

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E61D9D0E7FECB472`
> Repository: acisoru/NSK-CTF-2026
> Original path: reverse/Strange_artifact/src/loader.c
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/reverse/Strange_artifact/src/loader.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

define _POSIX_C_SOURCE 200809L include  include  include  include  include  include  include  include  include "payload.h"

## Concept

define _POSIX_C_SOURCE 200809L include  include  include  include  include  include  include  include  include "payload.h"

## Objective

Use the documented loader script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- loader
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

define _POSIX_C_SOURCE 200809L include  include  include  include  include  include  include  include  include "payload.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: loader

Run the documented loader script with challenge-specific values.

```c
#define _POSIX_C_SOURCE 200809L

#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#include "payload.h"

enum { kUnlockLen = 18 };

static uint8_t decode_byte(uint8_t value, size_t index) {
    return (uint8_t)(value ^ (uint8_t)(0x5aU + (index * 37U)));
}

static int gate_alpha(const unsigned char *text) {
    return (uint8_t)(text[0] + 3U) == 0x78U
        && (uint8_t)(text[4] ^ 0x22U) == 0x41U
        && (uint8_t)(text[9] ^ 0x33U) == 0x56U
        && (uint8_t)(text[13] + 2U) == 0x7aU
        && (uint8_t)(text[17] + 4U) == 0x7bU;
}

static int gate_beta(const unsigned char *text) {
    return (uint8_t)(text[1] ^ 0x11U) == 0x7fU
        && (uint8_t)(text[5] + 1U) == 0x6cU
        && (uint8_t)(text[8] + 7U) == 0x6fU
        && (uint8_t)(text[10] + 9U) == 0x68U
        && (uint8_t)(text[15] - 3U) == 0x6bU;
}

static int gate_gamma(const unsigned char *text) {
    return (uint8_t)(text[2] - 4U) == 0x6cU
        && (uint8_t)(text[6] ^ 0x5aU) == 0x05U
        && (uint8_t)(text[11] ^ 0x44U) == 0x3cU
        && (uint8_t)(text[14] ^ 0x10U) == 0x4fU
        && (uint8_t)(text[16] ^ 0x21U) == 0x4eU;
}

static int gate_delta(const unsigned char *text) {
    return (uint8_t)(text[3] + 0x20U) == 0x81U
        && (uint8_t)(text[7] - 2U) == 0x72U
        && (uint8_t)(text[12] - 1U) == 0x77U;
}

static int validate_unlock(const char *input) {
    const unsigned char *text = (const unsigned char *)input;

    return strlen(input) == kUnlockLen
        && gate_alpha(text)
        && gate_beta(text)
        && gate_gamma(text)
        && gate_delta(text);
}

static int build_output_path(char *out_path, size_t capacity) {
    ssize_t used = readlink("/proc/self/exe", out_path, capacity - 1U);
    char *slash;

    if (used = capacity) {
        return 0;
    }

    out_path[used] = '\0';
    slash = strrchr(out_path, '/');
    if (slash == NULL) {
        return 0;
    }

    ++slash;
    if ((size_t)(slash - out_path) + sizeof("xxx") > capacity) {
        return 0;
    }

    memcpy(slash, "xxx", sizeof("xxx"));
    return 1;
}

static int unpack_payload(const char *path) {
    FILE *fp = fopen(path, "wb");
    if (fp == NULL) {
        fprintf(stderr, "open %s failed: %s\n", path, strerror(errno));
        return 0;
    }

    for (size_t i = 0; i  ");

    if (fgets(unlock, sizeof(unlock), stdin) == NULL) {
        return 1;
    }

    unlock[strcspn(unlock, "\r\n")] = '\0';
    if (!validate_unlock(unlock)) {
        return 1;
    }

    if (!build_output_path(output_path, sizeof(output_path))) {
        return 1;
    }

    if (!unpack_payload(output_path)) {
        return 1;
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `reverse/Strange_artifact/src/loader.c`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/reverse/Strange_artifact/src/loader.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
