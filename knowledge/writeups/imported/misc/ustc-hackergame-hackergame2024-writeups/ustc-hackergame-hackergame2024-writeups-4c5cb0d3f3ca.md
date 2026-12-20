# check inverse

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E9F253FB70D1C6B`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Jemmy/关灯/solve4/check_inverse.c
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/关灯/solve4/check_inverse.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  include  include  define N 20238 define M 1963 define S (N / 149)

## Concept

include  include  include  include  define N 20238 define M 1963 define S (N / 149)

## Objective

Use the documented check inverse script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- check inverse
- miscellaneous
- hinter

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  define N 20238 define M 1963 define S (N / 149)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: check inverse

Run the documented check inverse script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define N 20238
#define M 1963
#define S (N / 149)

char A[N][N];
char A_1[N][N];

int multiply(char const *row, char *result)
{
    memset(result, 0, N);
    for (int i = 0; i < N; ++i)
    {
        for (int j = 0; j < N; ++j)
        {
            result[i] ^= row[j] & A_1[j][i];
        }
    }
    return 0;
}

int main()
{
    FILE *f = fopen("matrix2", "rb");
    fread(A, sizeof(A), 1, f);
    fclose(f);

    f = fopen("inverse", "rb");
    fread(A_1, sizeof(A_1), 1, f);
    fclose(f);

    char result[N];

    for (int i = 0; i < N; ++i)
    {
        printf("Row %d\n", i);
        char const *row = A[i];
        multiply(row, result);
        for (int j = 0; j < N; ++j)
        {
            if (result[j] != (i == j))
            {
                printf("Failed at %d %d\n", i, j);
                return 1;
            }
        }
    }
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

include  include  include  include  define N 20238

**Expected:** The script's inputs and assumptions match the target.

### exploitation: hinter

Run the documented hinter script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define N 20238

char A_1[N][N];

int multiply(char const *row, char *result)
{
    memset(result, 0, N);
    for (int i = 0; i < N; ++i)
    {
        for (int j = 0; j < N; ++j)
        {
            result[i] ^= row[j] & A_1[j][i];
        }
    }
    return 0;
}

int main()
{
    FILE *f = fopen("inverse", "rb");
    fread(A_1, sizeof(A_1), 1, f);
    fclose(f);

    char input[N + 1];
    char result[N + 1];

    printf("Ready\n");

    while (1)
    {
        scanf("%s", input);
        for (int i = 0; i < N; ++i)
            input[i] -= '0';
        multiply(input, result);
        for (int i = 0; i < N; ++i)
            putchar(result[i] + '0');
        putchar('\n');
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Jemmy/关灯/solve4/check_inverse.c`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/关灯/solve4/check_inverse.c
- Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/关灯/solve4/hinter.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
