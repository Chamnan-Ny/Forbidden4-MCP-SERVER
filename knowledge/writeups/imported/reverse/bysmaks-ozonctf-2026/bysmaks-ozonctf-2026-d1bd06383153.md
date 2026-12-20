# crackme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-33C050734F034B61`
> Repository: bysmaks/OzonCTF-2026
> Original path: reverse/cisc-v/src/crackme.c
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/cisc-v/src/crackme.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

include "sc_print.h" define FLAG_WORDS 12

## Concept

include "sc_print.h" define FLAG_WORDS 12

## Objective

Use the documented crackme script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- crackme
- reverse_engineering

## Phases

### analysis: Review the documented script

include "sc_print.h" define FLAG_WORDS 12

**Expected:** The script's inputs and assumptions match the target.

### exploitation: crackme

Run the documented crackme script with challenge-specific values.

```c
#include "sc_print.h"

#define FLAG_WORDS 12

static const unsigned int expected[FLAG_WORDS] = {
    0x81d6f988,
    0xa1145a1a,
    0x2b7a8bfc,
    0xaab0c7e7,
    0x9cb32662,
    0xb89c912f,
    0x112a810c,
    0xfc517bad,
    0x684f069a,
    0x55d69360,
    0xc3702192,
    0x20a2b022,
};

static unsigned char flag_buf[FLAG_WORDS * 4] __attribute__((aligned(4))) = {
    'o','z','o','n','c','t','f','{',' ',' ',' ',' ',' ',' ',' ',' ',
    ' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',
    ' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ','}',' ',' ',' '
};

static inline unsigned int custom_load(unsigned int funct3)
{
    register unsigned int r __asm__("x10") = 0;
    switch (funct3 & 3) {
        case 0: __asm__ volatile (".word 0x0000050B" : "+r"(r) : : ); break;
        case 1: __asm__ volatile (".word 0x0000150B" : "+r"(r) : : ); break;
        case 2: __asm__ volatile (".word 0x0000250B" : "+r"(r) : : ); break;
        case 3: __asm__ volatile (".word 0x0000350B" : "+r"(r) : : ); break;
    }
    return r;
}

static inline unsigned int custom_xor(unsigned int a, unsigned int b)
{
    unsigned int result;
    __asm__ volatile (
        "mv x11, %1\n\t"
        "mv x12, %2\n\t"
        ".word 0x00C5852B\n\t"
        "mv %0, x10"
        : "=r"(result) : "r"(a), "r"(b) : "x10", "x11", "x12"
    );
    return result;
}

static inline unsigned int custom_sll2(unsigned int x)
{
    unsigned int result;
    __asm__ volatile (
        "mv x11, %1\n\t"
        ".word 0x0005952B\n\t"
        "mv %0, x10"
        : "=r"(result) : "r"(x) : "x10", "x11"
    );
    return result;
}

static inline unsigned int custom_srl2(unsigned int x)
{
    unsigned int result;
    __asm__ volatile (
        "mv x11, %1\n\t"
        ".word 0x0005A52B\n\t"
        "mv %0, x10"
        : "=r"(result) : "r"(x) : "x10", "x11"
    );
    return result;
}

static unsigned int mix(unsigned int x)
{
    return custom_xor(custom_sll2(x), custom_srl2(x));
}

static void feistel_round(unsigned int *L, unsigned int *R)
{
    unsigned int fR = mix(*R & 0xFFFF);
    unsigned int newL = *R & 0xFFFF;
    unsigned int newR = (*L ^ fR) & 0xFFFF;
    *L = newL;
    *R = newR;
}

static void transform(unsigned int *words)
{
    for (int i = 0; i > 16;
        unsigned int R = words[i] & 0xFFFF;
        feistel_round(&L, &R);
        feistel_round(&L, &R);
        words[i] = (L << 16) | R;
    }

    for (int i = 1; i < FLAG_WORDS; i++) {
        words[i] = custom_xor(words[i], words[i - 1]);
    }

    for (int i = 0; i < FLAG_WORDS; i++) {
        words[i] = custom_xor(words[i], custom_load((FLAG_WORDS - 1 - i) % 4));
    }
}

int main(void)
{
    unsigned int words[FLAG_WORDS];
    int i;

    for (i = 0; i < FLAG_WORDS; i++) {
        unsigned char *p = &flag_buf[i * 4];
        words[i] = (unsigned int)p[0] | ((unsigned int)p[1] << 8) |
                   ((unsigned int)p[2] << 16) | ((unsigned int)p[3] << 24);
    }

    transform(words);

    for (i = 0; i < FLAG_WORDS; i++) {
        if (words[i] != expected[i]) {
            sc_printf("hell nah");
            return 1;
        }
    }

    sc_printf("yeah here we go");
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `reverse/cisc-v/src/crackme.c`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/cisc-v/src/crackme.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
