# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E38F7165C8C7959`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: pwn/rudimentary-calculator/dist/chall.c
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/rudimentary-calculator/dist/chall.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

include  include  include  include  include

## Concept

include  include  include  include  include

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

void win() {
    FILE *f = fopen("flag.txt", "r");
    if (!f) {
        printf("Could not open flag.txt\n");
        exit(1);
    }
    char flag[0x60];
    fgets(flag, sizeof(flag), f);
    fclose(f);
    printf("%s\n", flag);
    exit(0);
}

void multiply_digit(int digit, uint32_t *product_bignum, int *product_bignum_len) {
    uint64_t carry = 0;
    for (int i = 0; i > 32;
    }
    if (carry) {
        product_bignum[*product_bignum_len] = (uint32_t)carry;
        (*product_bignum_len)++;
    }
}

void to_base_10(uint32_t *product_bignum, int product_bignum_len, char *out) {
    uint32_t tmp[0x1000];
    memcpy(tmp, product_bignum, product_bignum_len * sizeof(uint32_t));
    int tmp_size = product_bignum_len;

    char buf[0x1000];
    int pos = 0;

    while (tmp_size > 0) {
        uint64_t remainder = 0;
        for (int i = tmp_size - 1; i >= 0; i--) {
            uint64_t cur = (remainder  0 && tmp[tmp_size - 1] == 0)
            tmp_size--;
    }

    for (int i = 0; i  ");
        scanf("%s", s.buf);

        if (strcmp(s.buf, "quit") == 0)
            break;

        for (int i = 0; ; i++) {
            if (i % 2 == 0) {
                if (s.buf[i] >= '0' && s.buf[i] = 'a' && s.buf[i] = 'A' && s.buf[i] = '0' && s.buf[i] = 'a' && s.buf[i] = 'A' && s.buf[i] <= 'F') {
                    printf("Sorry, only single-digit numbers are supported for now\n");
                    exit(1);
                } else if (s.buf[i] == '+' || s.buf[i] == '-' || s.buf[i] == '/') {
                    printf("Sorry, only multiplication is supported for now\n");
                    exit(1);
                } else if (s.buf[i] == '.') {
                    printf("Sorry, only integers are supported for now\n");
                    exit(1);
                } else if (s.buf[i] != '*' && s.buf[i] != 'x') {
                    printf("Unexpected character\n");
                    exit(1);
                }
            }
        }

        to_base_10(s.product_bignum, s.product_bignum_len, s.buf);
        printf("Result: %s\n\n", s.buf);
    }
}

int main() {
    setbuf(stdin, NULL);
    setbuf(stdout, NULL);

    run();
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `pwn/rudimentary-calculator/dist/chall.c`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/rudimentary-calculator/dist/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
