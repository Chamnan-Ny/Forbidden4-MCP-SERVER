# coder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-50B6D2F9A6E981D4`
> Repository: PascalCTF/PascalCTF-2026
> Original path: rev04/src/src/coder.c
> Source: https://github.com/PascalCTF/PascalCTF-2026/blob/20b80a2173b1d9459eba553c6576e4eee39f5179/rev04/src/src/coder.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** PascalCTF 2026
**Difficulty:** 

## Description

include "coder.h" include "cities.h" include  include  include  include

## Concept

include "coder.h" include "cities.h" include  include  include  include

## Objective

Use the documented coder script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- coder
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include "coder.h" include "cities.h" include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: coder

Run the documented coder script with challenge-specific values.

```c
#include "coder.h"
#include "cities.h"

#include 
#include 
#include 
#include 

const char *vowels = "AEIOUaeiou";

static const int tab_odd[256] = {
    ['0'] = 1,  ['1'] = 0,  ['2'] = 5,  ['3'] = 7,  ['4'] = 9,
    ['5'] = 13, ['6'] = 15, ['7'] = 17, ['8'] = 19, ['9'] = 21,
    ['A'] = 1,  ['B'] = 0,  ['C'] = 5,  ['D'] = 7,  ['E'] = 9,
    ['F'] = 13, ['G'] = 15, ['H'] = 17, ['I'] = 19, ['J'] = 21,
    ['K'] = 2,  ['L'] = 4,  ['M'] = 18, ['N'] = 20, ['O'] = 11,
    ['P'] = 3,  ['Q'] = 6,  ['R'] = 8,  ['S'] = 12, ['T'] = 14,
    ['U'] = 16, ['V'] = 10, ['W'] = 22, ['X'] = 25, ['Y'] = 24,
    ['Z'] = 23
};

static const int tab_even[256] = {
    ['0'] = 0,  ['1'] = 1,  ['2'] = 2,  ['3'] = 3,  ['4'] = 4,
    ['5'] = 5,  ['6'] = 6,  ['7'] = 7,  ['8'] = 8,  ['9'] = 9,
    ['A'] = 0,  ['B'] = 1,  ['C'] = 2,  ['D'] = 3,  ['E'] = 4,
    ['F'] = 5,  ['G'] = 6,  ['H'] = 7,  ['I'] = 8,  ['J'] = 9,
    ['K'] = 10, ['L'] = 11, ['M'] = 12, ['N'] = 13, ['O'] = 14,
    ['P'] = 15, ['Q'] = 16, ['R'] = 17, ['S'] = 18, ['T'] = 19,
    ['U'] = 20, ['V'] = 21, ['W'] = 22, ['X'] = 23, ['Y'] = 24,
    ['Z'] = 25
};

char getCINCode(const char *cf15) {
    int sum = 0;
    for (int i = 0; i  3) {
        output[out_idx++] = nCons[0];
        output[out_idx++] = nCons[2];
        output[out_idx++] = nCons[3];
    } else {
        for (int i = 0; i < 3; i++)
        {
            if (i < lCons)
                output[out_idx++] = nCons[i];
        }
        for (int i = 0; out_idx < 6 && i < lVowels; i++)
        {
            output[out_idx++] = nVowels[i];
        }
        while (out_idx < 6)
        {
            output[out_idx++] = 'X';
        }
    }

    sprintf(output + 6, "%02d", userdata.year % 100);
    output[8] = getMonthChar(userdata.month);
    sprintf(output + 9, "%02d", userdata.day + (userdata.sex == 'F' ? 40 : 0));

    for (int i = 0; i < sizeof(cities) / sizeof(City); i++) {
        if (strcmp(cities[i].name, userdata.city) == 0) {
            strcpy(output + 11, cities[i].code);
            break;
        }
    }
    output[15] = getCINCode(output);
    output[16] = '\0';
}

void readFlag(char *output)
{
    FILE *file = fopen("flag", "r");
    if (file == NULL)
    {
        perror("Could not open flag file");
        exit(EXIT_FAILURE);
    }
    
    fgets(output, 50, file);
    output[strcspn(output, "\n")] = '\0';
    fclose(file);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `PascalCTF/PascalCTF-2026`
- Path: `rev04/src/src/coder.c`
- Commit: `20b80a2173b1d9459eba553c6576e4eee39f5179`
- URL: https://github.com/PascalCTF/PascalCTF-2026/blob/20b80a2173b1d9459eba553c6576e4eee39f5179/rev04/src/src/coder.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
