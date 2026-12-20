# sudocv

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F04C306E5944230`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: reversing/sudocv/solve/sudocv.c
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/reversing/sudocv/solve/sudocv.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

include  include  include  define MAGIC(m, n) (abs((m)+(n)-4)<=5)

## Concept

include  include  include  define MAGIC(m, n) (abs((m)+(n)-4)<=5)

## Objective

Use the documented sudocv script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- sudocv
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  include  define MAGIC(m, n) (abs((m)+(n)-4)<=5)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: sudocv

Run the documented sudocv script with challenge-specific values.

```c
// gcc sudocv.c -O3 -s -o sudocv
#include 
#include 
#include 

#define MAGIC(m, n) (abs((m)+(n)-4) 0; i--)
        text[grid[4 * i + 4] ^ grid[4 * i + 5] ^ grid[4 * i + 6] ^ grid[4 * i + 7]] = '_';
    printf("SEE{%s}\n", text);
}

int main(void) {

    printf("Please submit your (sudo)cv:\n");
    fgets(grid, 82, stdin);

    //strcpy_s(grid, "etichalskkcatslehislhiekatclhtkicseaikslaehctcaehtskilhekactilstslekicahaicslhtke");
    //strcpy_s(grid, "ehsltacikkalicethstcikhsaelhitsecklalkctaieshseahlkitcclkesthaiiseakhlctathcilske");

    if (check1() < 9)
        printf("Invalid sudocv format.\n");
    else {
        int c2 = check2();
        printf("\nCandidate score: %i/10.\n", c2);

        if (c2 < 5)
            printf("You FAIL!\n");
        else {
            printf("You PASS! Here is your flag:\n");
            printflag();
        }
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `reversing/sudocv/solve/sudocv.c`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/reversing/sudocv/solve/sudocv.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
