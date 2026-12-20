# inverse

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CBE2D54C1CB0FB2A`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Jemmy/关灯/solve4/inverse.c
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/关灯/solve4/inverse.c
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

Use the documented inverse script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- inverse
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  define N 20238 define M 1963 define S (N / 149)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: inverse

Run the documented inverse script with challenge-specific values.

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

void print_matrix()
{
    for (int i = 0; i = 0; i--)
    {
        if (i % S == 0)
            printf("Stage 2, Layer %d\n", i / S);
        for (j = i - 1; j >= 0; j--)
        {
            if (A[j][i] != 0)
            {
                for (k = 0; k < N; k++)
                {
                    A[j][k] ^= A[i][k];
                    A_1[j][k] ^= A_1[i][k];
                }
            }
        }
    }
    return 1;
}

int main()
{
    FILE *f = fopen("matrix2", "rb");
    fread(A, sizeof(A), 1, f);
    fclose(f);

    printf("inverse: %d\n", inverse());
    f = fopen("inverse", "wb");
    fwrite(A_1, sizeof(A_1), 1, f);
    fclose(f);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Jemmy/关灯/solve4/inverse.c`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/关灯/solve4/inverse.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
