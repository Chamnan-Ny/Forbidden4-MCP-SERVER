# kaboom

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EBE9400C32260D48`
> Repository: unswsecsoc/2025-k17-ctf
> Original path: misc/kaboom/src/kaboom.c
> Source: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/misc/kaboom/src/kaboom.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2025 K 17 CTF
**Difficulty:** 

## Description

define _POSIX_C_SOURCE 200809L include  include  include  include "zip/zip.h" define MAX_ZIP_SIZE 1994 define MAX_UNZIPPED_SIZE 20000000

## Concept

define _POSIX_C_SOURCE 200809L include  include  include  include "zip/zip.h" define MAX_ZIP_SIZE 1994 define MAX_UNZIPPED_SIZE 20000000

## Objective

Use the documented kaboom script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- kaboom
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

define _POSIX_C_SOURCE 200809L include  include  include  include "zip/zip.h" define MAX_ZIP_SIZE 1994 define MAX_UNZIPPED_SIZE 20000000

**Expected:** The script's inputs and assumptions match the target.

### exploitation: kaboom

Run the documented kaboom script with challenge-specific values.

```c
#define _POSIX_C_SOURCE 200809L

#include 
#include 
#include 
#include "zip/zip.h"

#define MAX_ZIP_SIZE 1994
#define MAX_UNZIPPED_SIZE 20000000

struct zip_action {
    char unzipped[MAX_UNZIPPED_SIZE];
    char *(*fn)(const char *, size_t);
    size_t fn_arg;
};

int unzip_all(struct zip_t *zip, char *buf) {
    int n = zip_entries_total(zip);
    printf("Found %d entries\n", n);

    char *buf_end = buf;
    for (int i = 0; i unzipped) != 0) {
        puts("Error when unzipping file entries");
        return;
    }
    zip_stream_close(zip);

    char *res = action->fn(action->unzipped, action->fn_arg);
    puts(res);
}

char *checksum(const char *s, size_t dummy) {
    unsigned int res;
    for (const char *c = s; *c; c++) {
        res += *c;
    }

    char *new = malloc(32);
    snprintf(new, 32, "Checksum: 0x%x", res);
    return new;
}

int main(void) {
    struct zip_action *action = malloc(sizeof(struct zip_action));
    
    action->fn = strndup;
    action->fn_arg = 128;
    printf("Select action:\n  [1] Head\n  [2] Checksum\nEnter choice (1): ");
    char input[3];
    if (fgets(input, sizeof(input), stdin) && input[0] == '2') {
        action->fn = checksum;
    }

    printf("\nI'll save you some time, here's the address of system: %p\n", system);

    printf("Enter Zip Bytes:\n");
    unzip(action);

    printf("Done.\n");
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `unswsecsoc/2025-k17-ctf`
- Path: `misc/kaboom/src/kaboom.c`
- Commit: `87a8b7fa3a11676233f64ab30f1a040f182fcebc`
- URL: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/misc/kaboom/src/kaboom.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
