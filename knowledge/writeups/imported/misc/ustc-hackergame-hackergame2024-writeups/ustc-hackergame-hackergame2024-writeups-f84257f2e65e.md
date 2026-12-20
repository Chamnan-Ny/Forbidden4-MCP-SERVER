# generate

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D6D4825DDDD42AE`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Jemmy/关灯/solve4/generate.c
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/关灯/solve4/generate.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  include  include  define N 149

## Concept

include  include  include  include  define N 149

## Objective

Use the documented generate script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- generate
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  define N 149

**Expected:** The script's inputs and assumptions match the target.

### exploitation: generate

Run the documented generate script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define N 149

char mat[3][N][N];
char A[N * N][N * N];
char A_1[N * N][N * N];

void print_matrix()
{
    for (int i = 0; i  0)
                    mat[i2][j][k] ^= mat[i1][j - 1][k];
                if (j  0)
                    mat[i2][j][k] ^= mat[i1][j][k - 1];
                if (k = 0; j--)
        {
            if (A[j][i] != 0)
            {
                for (k = 0; k < N * N; k++)
                {
                    A[j][k] ^= A[i][k];
                    A_1[j][k] ^= A_1[i][k];
                }
            }
        }
    }
    fclose(f);
    return 0;
}

int main()
{
    for (int i = 0; i < N * N; i++)
    {
        if (i % N == 0)
            printf("Stage 0, Layer %d\n", i / N);
        int res = generate(i);

        memcpy(A[i], mat[res], sizeof(mat[res]));
    }
    FILE *p = fopen("matrix", "wb");
    fwrite(A, sizeof(A), 1, p);
    fclose(p);
    printf("inverse: %d\n", inverse());

    p = fopen("A", "wb");
    fwrite(A, sizeof(A), 1, p);
    fclose(p);

    p = fopen("A_1", "wb");
    fwrite(A_1, sizeof(A_1), 1, p);
    fclose(p);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Jemmy/关灯/solve4/generate.c`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/关灯/solve4/generate.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
