# Operations of the Fastbin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2D2B443AE3F6B8AC`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/heap/bins/operations-of-the-fastbin.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/heap/bins/operations-of-the-fastbin.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Operations of the Fastbin.

## Concept

Public write-up for Operations of the Fastbin.

## Objective

Reproduce the documented solution for Operations of the Fastbin and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
#include 
#include 

int main() {
    char *a = malloc(20);
    char *b = malloc(20);
    char *c = malloc(20);
    
    printf("a: %p\nb: %p\nc: %p\n", a, b, c);

    puts("Freeing...");

    free(a);
    free(b);
    free(c);

    puts("Allocating...");

    char *d = malloc(20);
    char *e = malloc(20);
    char *f = malloc(20);

    printf("d: %p\ne: %p\nf: %p\n", d, e, f);
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
a: 0x2292010
b: 0x2292030
c: 0x2292050
Freeing...
Allocating...
d: 0x2292050
e: 0x2292030
f: 0x2292010

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
HEAD --> a -> b

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
HEAD --> a -> b -> c

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
HEAD --> c -> a -> b

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/heap/bins/operations-of-the-fastbin.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/heap/bins/operations-of-the-fastbin.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
