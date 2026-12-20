# test wp pool

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7231E0DD8F8A42D6`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/pwn/hard/wpctftpd/src/test_wp_pool.c
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/pwn/hard/wpctftpd/src/test_wp_pool.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

include "include/wp_pool.h" include  include  include

## Concept

include "include/wp_pool.h" include  include  include

## Objective

Use the documented test wp pool script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- test wp pool
- binary_exploitation

## Phases

### analysis: Review the documented script

include "include/wp_pool.h" include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: test wp pool

Run the documented test wp pool script with challenge-specific values.

```c
#include "include/wp_pool.h"
#include 
#include 
#include 

int main() {
    init_pool();
    void *a = wpmalloc(100);
    void *b = wpmalloc(200);
    printf("a=%p b=%p\n", a, b);
    assert(a && b && a != b);
    strcpy((char *) a, "hello");
    wpfree(a);
    void *c = wpmalloc(80); // should reuse a's chunk (100 >= 80)
    printf("c=%p (should equal a) value='%s'\n", c, (char *) c);
    assert(c == a);
    wpfree(b);
    void *d = wpmalloc(150); // should reuse b's chunk (200 >= 150)
    printf("d=%p (should equal b)\n", d);
    assert(d == b);
    // allocate something bigger than existing free chunks sizes to force new chunk
    void *e = wpmalloc(50000);
    printf("e=%p (new allocation)\n", e);
    assert(e && e != a && e != b);
    destroy_pool();
    printf("Pool test passed.\n");
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/pwn/hard/wpctftpd/src/test_wp_pool.c`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/pwn/hard/wpctftpd/src/test_wp_pool.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
