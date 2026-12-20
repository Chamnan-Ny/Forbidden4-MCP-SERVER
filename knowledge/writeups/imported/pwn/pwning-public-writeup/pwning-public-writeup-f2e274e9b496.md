# matrix X matrix (pwn 175)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06C670B0A933F50D`
> Repository: pwning/public-writeup
> Original path: hitcon2015/pwn175-matrix/writeup.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/pwn175-matrix/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Hitcon 2015
**Difficulty:** 

## Description

In main, the program gets the size of the matrix from user. This value, however, can be negative. In above code, we can see that v34 is computed with possibly negative v38, which yields a memory corruption in scanf's frame. Specifically, when 8 * (j + ((unsigned int64)v34 >> 3) * i) is -8, we overwrite the return address of scanf.

## Concept

In main, the program gets the size of the matrix from user. This value, however, can be negative. In above code, we can see that v34 is computed with possibly negative v38, which yields a memory corruption in scanf's frame. Specifically, when 8 * (j + ((unsigned int64)v34 >> 3) * i) is -8, we overwrite the return address of scanf.

## Objective

Reproduce the documented solution for matrix X matrix (pwn 175) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The bugs

## Tools

netcat

## Phases

### analysis: The bugs

In main, the program gets the size of the matrix from user. This value, however, can be negative. In above code, we can see that v34 is computed with possibly negative v38, which yields a memory corruption in scanf's frame. Specifically, when 8 * (j + ((unsigned int64)v34 >> 3) * i) is -8, we overwrite the return address of scanf.

```c
...
  printf("Hello %s \nThat is a program of matrix multiplication\n", name_buf);
  fflush(stdout);
  puts("Enter the size of matrix");
  fflush(stdout);
  __isoc99_scanf((__int64)"%d", (__int64)&v38);
  v43 = v38 - 1LL;
  v35 = 0LL;
  v34 = 8LL * v38;
  v44 = v38 - 1LL;
  v32 = v38;
  v33 = 0LL;
  v30 = v38;
  v31 = 0LL;
  v3 = alloca(16 * ((8 * v38 * (signed __int64)v38 + 22) / 16uLL));
  v45 = 8 * (((unsigned __int64)&v9 + 7) >> 3);
  v42 = abs(v38);
  for ( i = 0; i > 3) * i) + v45);
    }
  }
  ...
```

**Expected:** return address of scanf.

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2015/pwn175-matrix/writeup.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/pwn175-matrix/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
