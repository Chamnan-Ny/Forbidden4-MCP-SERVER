# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B80E823038DC9549`
> Repository: DiceGang/dicectf-2023-challenges
> Original path: rev/time-travel/src/main.c
> Source: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/rev/time-travel/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Dicectf 2023 Challenges
**Difficulty:** 

## Description

include  include  include  include "chall.h"

## Concept

include  include  include  include "chall.h"

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include "chall.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 
#include "chall.h"

struct __attribute__((packed)) input_char {
    int64_t vals[CHALL_SIZE * CHALL_SIZE];
    int64_t offset;
};

struct __attribute__((packed))  input {
    int N;
    struct input_char chars[64];
};

struct input *read_input(char *filename) {
    FILE *file;

    struct input *input = malloc(sizeof(*input));
    if (!(file = fopen(filename, "r")) || fread(input, sizeof(*input), 1, file) != 1) {
        printf("Failed.\n");
        return NULL;
    }

    fclose(file);
    return input;
}

int main(int argc, char **argv) {
    struct input *input = read_input(argv[1]);

    for (int chr = 0; chr N);
        for (int i = 0; i N; ++i) {
            memcpy(matrix[i], input->chars[chr].vals + CHALL_SIZE * i, CHALL_SIZE * sizeof(int64_t));
        }

        int64_t det = determinant(matrix, input->N);
        printf("%c", (char) (input->chars[chr].offset - det) + chr);
        fflush(stdout);
    }
    printf("\n");
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `DiceGang/dicectf-2023-challenges`
- Path: `rev/time-travel/src/main.c`
- Commit: `938afcc0a09a2bebedd5d1c18d13b363ff1d54c7`
- URL: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/rev/time-travel/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
