# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C37DD892208A10E`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: rev/whatwho/build/src/main.c
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/whatwho/build/src/main.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

include "whatwho.h" include  include  include  include  include  include  include  include

## Concept

include "whatwho.h" include  include  include  include  include  include  include  include

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- reverse_engineering

## Phases

### analysis: Review the documented script

include "whatwho.h" include  include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include "whatwho.h"

#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

static bool parse_nonce(const char *text, uint64_t *out) {
    if (text == NULL || strlen(text) != 16u) {
        return false;
    }
    uint64_t value = 0;
    for (size_t i = 0; i = '0' && text[i] = 'a' && text[i] = 'A' && text[i] > 27;
    value *= UINT64_C(0x3C79AC492BA7B653);
    value ^= value >> 33;
    value *= UINT64_C(0x1C69B3F74AC4AE35);
    value ^= value >> 27;
    return value;
}

static uint64_t session_nonce(void) {
    const char *fixed = getenv("WHATWHO_NONCE");
    uint64_t value;
    if (fixed != NULL) {
        if (!parse_nonce(fixed, &value)) {
            fprintf(stderr, "WHATWHO_NONCE must contain 16 hexadecimal digits\n");
            exit(2);
        }
        return value;
    }

    int random_fd = open("/dev/urandom", O_RDONLY);
    ssize_t received = -1;
    if (random_fd >= 0) {
        received = read(random_fd, &value, sizeof(value));
        close(random_fd);
    }
    if (received != (ssize_t)sizeof(value)) {
        value = fallback_nonce();
    }
    return value;
}

int main(int argc, char **argv) {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);

    if (argc != 2) {
        fprintf(stderr, "usage: %s vault.wwc\n", argv[0]);
        return 2;
    }

    ww_cartridge cartridge;
    if (!ww_load_cartridge(argv[1], &cartridge)) {
        return 2;
    }

    uint64_t nonce = session_nonce();
    const char *flag = getenv("WHATWHO_FLAG");
    if (flag == NULL || flag[0] == '\0') {
        flag = "LOCAL_INSTANCE_HAS_NO_EVENT_FLAG";
    }

    puts("┌────────────────────────────────────────────────────────┐");
    puts("│                      WHAT / WHO                        │");
    puts("└────────────────────────────────────────────────────────┘");
    printf("Instance seed: %016" PRIx64 "\n", nonce);
    puts("Answers are exact and case-sensitive.\n");

    bool success = ww_run(&cartridge, nonce, flag);
    ww_free_cartridge(&cartridge);
    return success ? 0 : 1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `rev/whatwho/build/src/main.c`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/whatwho/build/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
