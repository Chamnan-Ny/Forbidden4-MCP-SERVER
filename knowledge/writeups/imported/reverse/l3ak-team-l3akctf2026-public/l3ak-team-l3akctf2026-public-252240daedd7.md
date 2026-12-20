# xalloc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1EC2E9F95EF699E7`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: rev/omega/src/host/xalloc.c
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/omega/src/host/xalloc.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

xalloc.c -- Fail-fast memory allocation wrappers.

## Concept

xalloc.c -- Fail-fast memory allocation wrappers.

## Objective

Use the documented xalloc script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- xalloc
- reverse_engineering

## Phases

### analysis: Review the documented script

xalloc.c -- Fail-fast memory allocation wrappers.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: xalloc

Run the documented xalloc script with challenge-specific values.

```c
/* xalloc.c -- Fail-fast memory allocation wrappers. */

#include "xalloc.h"

#include "compiler.h"
#include 
#include 
#include 
#include 

static ATTR_NORETURN ATTR_COLD ATTR_FORMAT(printf, 1,
                                           2) void xalloc_die(const char *fmt,
                                                              ...) {
    char buf[128];
    va_list args;

    va_start(args, fmt);
    int n = vsnprintf(buf, sizeof buf, fmt, args);
    va_end(args);

    if (n > 0) {
        size_t len = (size_t)n < sizeof buf ? (size_t)n : sizeof buf - 1;
        ssize_t rv = write(STDERR_FILENO, buf, len);
        (void)rv;
    } else {
        static const char fb[] = "xalloc: fatal error\n";
        ssize_t rv = write(STDERR_FILENO, fb, sizeof fb - 1);
        (void)rv;
    }

    abort();
}

void *xmalloc(size_t size) {
    void *p;

    if (size == 0)
        size = 1;

    p = malloc(size);
    if (unlikely(p == NULL))
        xalloc_die("xalloc: out of memory in xmalloc (requested %zu bytes)\n",
                   size);

    return p;
}

void *xcalloc(size_t nmemb, size_t size) {
    void *p;
    size_t total;

    if (nmemb == 0 || size == 0) {
        nmemb = 1;
        size = 1;
    }

    if (unlikely(__builtin_mul_overflow(nmemb, size, &total)))
        xalloc_die("xalloc: fatal: xcalloc(%zu, %zu) overflows size_t\n", nmemb,
                   size);

    p = calloc(nmemb, size);
    if (unlikely(p == NULL))
        xalloc_die("xalloc: out of memory in xcalloc (requested %zu bytes)\n",
                   total);

    return p;
}

void *xrealloc(void *ptr, size_t size) {
    void *p;

    if (size == 0)
        size = 1;

    p = realloc(ptr, size);
    if (unlikely(p == NULL))
        xalloc_die("xalloc: out of memory in xrealloc (requested %zu bytes)\n",
                   size);

    return p;
}

void xfree(void *ptr) {
    free(ptr);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `rev/omega/src/host/xalloc.c`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/omega/src/host/xalloc.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
