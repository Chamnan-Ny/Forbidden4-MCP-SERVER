# verify

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-64B12F81545AB702`
> Repository: Nautilus-Institute/finals-2024
> Original path: codewords/data/mhackeroni/patches/patch@mhackeroni@1723331332-d25e45eb-7f4d-4f61-b19e-9f25ed5720e0/verify.c
> Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/mhackeroni/patches/patch@mhackeroni@1723331332-d25e45eb-7f4d-4f61-b19e-9f25ed5720e0/verify.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Finals 2024
**Difficulty:** 

## Description

define GENERATOR 0 include  if GENERATOR include  include  endif

## Concept

define GENERATOR 0 include  if GENERATOR include  include  endif

## Objective

Use the documented verify script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- verify
- miscellaneous

## Phases

### analysis: Review the documented script

define GENERATOR 0 include  if GENERATOR include  include  endif

**Expected:** The script's inputs and assumptions match the target.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#define GENERATOR 0

#include 

#if GENERATOR
#include 
#include 
#endif

// uint64_t verify(uint32_t round_num, uint64_t token)
// {
//     uint64_t a = 0xd76aa478d76aa478;
//     uint64_t b = 0xe8c7b756e8c7b756 - token;
//     a = (a & b) | (~b) & (b + a);
//     if (a != 0x5d22f036, 0xe8e5da05, 0x80c1d16d, 0x8bb97198ull)
//     {
//         return 0;
//     }
//     return 1;
// }

uint32_t rotateLeft(uint32_t x, uint32_t n)
{
    return (x > (32 - n));
}

uint64_t verify(uint32_t round_num, uint64_t token)
{
    static uint32_t S[] = {7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22,
                           5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20,
                           4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23,
                           6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21};
    static uint32_t K[] = {0xd76aa478, 0xe8c7b756, 0x242070db, 0xc1bdceee,
                           0xf57c0faf, 0x4787c62a, 0xa8304613, 0xfd469501,
                           0x698098d8, 0x8b44f7af, 0xffff5bb1, 0x895cd7be,
                           0x6b901122, 0xfd987193, 0xa679438e, 0x49b40821,
                           0xf61e2562, 0xc040b340, 0x265e5a51, 0xe9b6c7aa,
                           0xd62f105d, 0x02441453, 0xd8a1e681, 0xe7d3fbc8,
                           0x21e1cde6, 0xc33707d6, 0xf4d50d87, 0x455a14ed,
                           0xa9e3e905, 0xfcefa3f8, 0x676f02d9, 0x8d2a4c8a,
                           0xfffa3942, 0x8771f681, 0x6d9d6122, 0xfde5380c,
                           0xa4beea44, 0x4bdecfa9, 0xf6bb4b60, 0xbebfbc70,
                           0x289b7ef6, 0xeaa127fa, 0xd4ef3085, 0x04881d05,
                           0xd9d4d039, 0xe6db99e5, 0x1fa27cf8, 0xc4ac5665,
                           0xf4292244, 0x432aff97, 0xab9423a7, 0xfc93a039,
                           0x655b59c3, 0x8f0ccc92, 0xffeff47d, 0x85845dd1,
                           0x6fa87e4f, 0xfe2ce6e0, 0xa3014314, 0x4e0811a1,
                           0xf7537e82, 0xbd3af235, 0x2ad7d2bb, 0xeb86d391};
    uint32_t buffer[4];
    uint32_t target[] = {0x5d22f036, 0xe8e5da05, 0x80c1d16d, 0x8bb97198};
    buffer[0] = 0x67452301;
    buffer[1] = 0xefcdab89;
    buffer[2] = (token >> 32);
    buffer[3] = (token & 0xffffffff);

    for (int i = 0; i < 6; i++)
    {
        uint32_t AA = buffer[0];
        uint32_t BB = buffer[1];
        uint32_t CC = buffer[2];
        uint32_t DD = buffer[3];

        uint32_t E;

        unsigned int j;

        for (unsigned int i = 0; i < 7; ++i)
        {
            switch (i / 2)
            {
            case 0:
                E = ((BB & CC) | (~BB & DD));
                j = i;
                break;
            case 1:
                E = ((BB & CC) | (DD & ~CC));
                j = ((i * 5) + 1) % 16;
                break;
            case 2:
                E = (BB ^ CC ^ DD);
                j = ((i * 3) + 5) % 16;
                break;
            default:
                E = (CC ^ (BB | ~DD));
                j = (i * 7) % 16;
                break;
            }

            uint32_t temp = DD;
            DD = CC;
            CC = BB;
            BB = BB + rotateLeft(AA + E + K[i] + 0xc33707d6, S[i]);
            AA = temp;
        }

        buffer[0] += AA;
        buffer[1] += BB;
        buffer[2] += CC;
        buffer[3] += DD;
    }
    #if GENERATOR
    for (int i = 0; i < 4; i++)
    {
        printf("%08x", buffer[i]);
    }
    #endif
    for (int i = 0; i < 4; i++)
    {
        if (buffer[i] != target[i])
        {
            return 0;
        }
    }
    return 1;
}

#if GENERATOR
int main(int argc, char *argv[])
{;
    uint64_t token = <REDACTED_SECRET>, NULL, 16);
    verify(0, token);
    return 0;
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#define GENERATOR 0

#include 

#if GENERATOR
#include 
#include 
#endif

// uint64_t verify(uint32_t round_num, uint64_t token)
// {
//     uint64_t a = 0xd76aa478d76aa478;
//     uint64_t b = 0xe8c7b756e8c7b756 - token;
//     a = (a & b) | (~b) & (b + a);
//     if (a != 0x17a379dd, 0xa987ddab, 0xe9fa0220, 0x34580fabull)
//     {
//         return 0;
//     }
//     return 1;
// }

uint32_t rotateLeft(uint32_t x, uint32_t n)
{
    return (x > (32 - n));
}

uint64_t verify(uint32_t round_num, uint64_t token)
{
    static uint32_t S[] = {7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22,
                           5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20,
                           4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23,
                           6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21};
    static uint32_t K[] = {0xd76aa478, 0xe8c7b756, 0x242070db, 0xc1bdceee,
                           0xf57c0faf, 0x4787c62a, 0xa8304613, 0xfd469501,
                           0x698098d8, 0x8b44f7af, 0xffff5bb1, 0x895cd7be,
                           0x6b901122, 0xfd987193, 0xa679438e, 0x49b40821,
                           0xf61e2562, 0xc040b340, 0x265e5a51, 0xe9b6c7aa,
                           0xd62f105d, 0x02441453, 0xd8a1e681, 0xe7d3fbc8,
                           0x21e1cde6, 0xc33707d6, 0xf4d50d87, 0x455a14ed,
                           0xa9e3e905, 0xfcefa3f8, 0x676f02d9, 0x8d2a4c8a,
                           0xfffa3942, 0x8771f681, 0x6d9d6122, 0xfde5380c,
                           0xa4beea44, 0x4bdecfa9, 0xf6bb4b60, 0xbebfbc70,
                           0x289b7ef6, 0xeaa127fa, 0xd4ef3085, 0x04881d05,
                           0xd9d4d039, 0xe6db99e5, 0x1fa27cf8, 0xc4ac5665,
                           0xf4292244, 0x432aff97, 0xab9423a7, 0xfc93a039,
                           0x655b59c3, 0x8f0ccc92, 0xffeff47d, 0x85845dd1,
                           0x6fa87e4f, 0xfe2ce6e0, 0xa3014314, 0x4e0811a1,
                           0xf7537e82, 0xbd3af235, 0x2ad7d2bb, 0xeb86d391};
    uint32_t buffer[4];
    uint32_t target[] = {0x17a379dd, 0xa987ddab, 0xe9fa0220, 0x34580fab};
    buffer[0] = 0x67452301;
    buffer[1] = 0xefcdab89;
    buffer[2] = (token >> 32);
    buffer[3] = (token & 0xffffffff);

    for (int i = 0; i < 6; i++)
    {
        uint32_t AA = buffer[0];
        uint32_t BB = buffer[1];
        uint32_t CC = buffer[2];
        uint32_t DD = buffer[3];

        uint32_t E;

        unsigned int j;

        for (unsigned int i = 0; i < 7; ++i)
        {
            switch (i / 2)
            {
            case 0:
                E = ((BB & CC) | (~BB & DD));
                j = i;
                break;
            case 1:
                E = ((BB & CC) | (DD & ~CC));
                j = ((i * 5) + 1) % 16;
                break;
            case 2:
                E = (BB ^ CC ^ DD);
                j = ((i * 3) + 5) % 16;
                break;
            default:
                E = (CC ^ (BB | ~DD));
                j = (i * 7) % 16;
                break;
            }

            uint32_t temp = DD;
            DD = CC;
            CC = BB;
            BB = BB + rotateLeft(AA + E + K[i] + 0xc33707d6, S[i]);
            AA = temp;
        }

        buffer[0] += AA;
        buffer[1] += BB;
        buffer[2] += CC;
        buffer[3] += DD;
    }
    #if GENERATOR
    for (int i = 0; i < 4; i++)
    {
        printf("%08x", buffer[i]);
    }
    #endif
    for (int i = 0; i < 4; i++)
    {
        if (buffer[i] != target[i])
        {
            return 0;
        }
    }
    return 1;
}

#if GENERATOR
int main(int argc, char *argv[])
{;
    uint64_t token = <REDACTED_SECRET>, NULL, 16);
    verify(0, token);
    return 0;
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#define GENERATOR 0

#include 

#if GENERATOR
#include 
#include 
#endif

// uint64_t verify(uint32_t round_num, uint64_t token)
// {
//     uint64_t a = 0xd76aa478d76aa478;
//     uint64_t b = 0xe8c7b756e8c7b756 - token;
//     a = (a & b) | (~b) & (b + a);
//     if (a != 0x727f5e56, 0x7e452a9e, 0xaf33950c, 0xcd48460cull)
//     {
//         return 0;
//     }
//     return 1;
// }

uint32_t rotateLeft(uint32_t x, uint32_t n)
{
    return (x > (32 - n));
}

uint64_t verify(uint32_t round_num, uint64_t token)
{
    static uint32_t S[] = {7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22,
                           5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20,
                           4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23,
                           6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21};
    static uint32_t K[] = {0xd76aa478, 0xe8c7b756, 0x242070db, 0xc1bdceee,
                           0xf57c0faf, 0x4787c62a, 0xa8304613, 0xfd469501,
                           0x698098d8, 0x8b44f7af, 0xffff5bb1, 0x895cd7be,
                           0x6b901122, 0xfd987193, 0xa679438e, 0x49b40821,
                           0xf61e2562, 0xc040b340, 0x265e5a51, 0xe9b6c7aa,
                           0xd62f105d, 0x02441453, 0xd8a1e681, 0xe7d3fbc8,
                           0x21e1cde6, 0xc33707d6, 0xf4d50d87, 0x455a14ed,
                           0xa9e3e905, 0xfcefa3f8, 0x676f02d9, 0x8d2a4c8a,
                           0xfffa3942, 0x8771f681, 0x6d9d6122, 0xfde5380c,
                           0xa4beea44, 0x4bdecfa9, 0xf6bb4b60, 0xbebfbc70,
                           0x289b7ef6, 0xeaa127fa, 0xd4ef3085, 0x04881d05,
                           0xd9d4d039, 0xe6db99e5, 0x1fa27cf8, 0xc4ac5665,
                           0xf4292244, 0x432aff97, 0xab9423a7, 0xfc93a039,
                           0x655b59c3, 0x8f0ccc92, 0xffeff47d, 0x85845dd1,
                           0x6fa87e4f, 0xfe2ce6e0, 0xa3014314, 0x4e0811a1,
                           0xf7537e82, 0xbd3af235, 0x2ad7d2bb, 0xeb86d391};
    uint32_t buffer[4];
    uint32_t target[] = {0x727f5e56, 0x7e452a9e, 0xaf33950c, 0xcd48460c};
    buffer[0] = 0x67452301;
    buffer[1] = 0xefcdab89;
    buffer[2] = (token >> 32);
    buffer[3] = (token & 0xffffffff);

    for (int i = 0; i < 6; i++)
    {
        uint32_t AA = buffer[0];
        uint32_t BB = buffer[1];
        uint32_t CC = buffer[2];
        uint32_t DD = buffer[3];

        uint32_t E;

        unsigned int j;

        for (unsigned int i = 0; i < 7; ++i)
        {
            switch (i / 2)
            {
            case 0:
                E = ((BB & CC) | (~BB & DD));
                j = i;
                break;
            case 1:
                E = ((BB & CC) | (DD & ~CC));
                j = ((i * 5) + 1) % 16;
                break;
            case 2:
                E = (BB ^ CC ^ DD);
                j = ((i * 3) + 5) % 16;
                break;
            default:
                E = (CC ^ (BB | ~DD));
                j = (i * 7) % 16;
                break;
            }

            uint32_t temp = DD;
            DD = CC;
            CC = BB;
            BB = BB + rotateLeft(AA + E + K[i] + 0xc33707d6, S[i]);
            AA = temp;
        }

        buffer[0] += AA;
        buffer[1] += BB;
        buffer[2] += CC;
        buffer[3] += DD;
    }
    #if GENERATOR
    for (int i = 0; i < 4; i++)
    {
        printf("%08x", buffer[i]);
    }
    #endif
    for (int i = 0; i < 4; i++)
    {
        if (buffer[i] != target[i])
        {
            return 0;
        }
    }
    return 1;
}

#if GENERATOR
int main(int argc, char *argv[])
{;
    uint64_t token = <REDACTED_SECRET>, NULL, 16);
    verify(0, token);
    return 0;
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#define GENERATOR 0

#include 

#if GENERATOR
#include 
#include 
#endif

// uint64_t verify(uint32_t round_num, uint64_t token)
// {
//     uint64_t a = 0xd76aa478d76aa478;
//     uint64_t b = 0xe8c7b756e8c7b756 - token;
//     a = (a & b) | (~b) & (b + a);
//     if (a != 0xbd02e7f8, 0xa33e3c2b, 0xdd0e0d83, 0xd61ce5e3ull)
//     {
//         return 0;
//     }
//     return 1;
// }

uint32_t rotateLeft(uint32_t x, uint32_t n)
{
    return (x > (32 - n));
}

uint64_t verify(uint32_t round_num, uint64_t token)
{
    static uint32_t S[] = {7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22,
                           5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20,
                           4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23,
                           6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21};
    static uint32_t K[] = {0xd76aa478, 0xe8c7b756, 0x242070db, 0xc1bdceee,
                           0xf57c0faf, 0x4787c62a, 0xa8304613, 0xfd469501,
                           0x698098d8, 0x8b44f7af, 0xffff5bb1, 0x895cd7be,
                           0x6b901122, 0xfd987193, 0xa679438e, 0x49b40821,
                           0xf61e2562, 0xc040b340, 0x265e5a51, 0xe9b6c7aa,
                           0xd62f105d, 0x02441453, 0xd8a1e681, 0xe7d3fbc8,
                           0x21e1cde6, 0xc33707d6, 0xf4d50d87, 0x455a14ed,
                           0xa9e3e905, 0xfcefa3f8, 0x676f02d9, 0x8d2a4c8a,
                           0xfffa3942, 0x8771f681, 0x6d9d6122, 0xfde5380c,
                           0xa4beea44, 0x4bdecfa9, 0xf6bb4b60, 0xbebfbc70,
                           0x289b7ef6, 0xeaa127fa, 0xd4ef3085, 0x04881d05,
                           0xd9d4d039, 0xe6db99e5, 0x1fa27cf8, 0xc4ac5665,
                           0xf4292244, 0x432aff97, 0xab9423a7, 0xfc93a039,
                           0x655b59c3, 0x8f0ccc92, 0xffeff47d, 0x85845dd1,
                           0x6fa87e4f, 0xfe2ce6e0, 0xa3014314, 0x4e0811a1,
                           0xf7537e82, 0xbd3af235, 0x2ad7d2bb, 0xeb86d391};
    uint32_t buffer[4];
    uint32_t target[] = {0xbd02e7f8, 0xa33e3c2b, 0xdd0e0d83, 0xd61ce5e3};
    buffer[0] = 0x67452301;
    buffer[1] = 0xefcdab89;
    buffer[2] = (token >> 32);
    buffer[3] = (token & 0xffffffff);

    for (int i = 0; i < 6; i++)
    {
        uint32_t AA = buffer[0];
        uint32_t BB = buffer[1];
        uint32_t CC = buffer[2];
        uint32_t DD = buffer[3];

        uint32_t E;

        unsigned int j;

        for (unsigned int i = 0; i < 7; ++i)
        {
            switch (i / 2)
            {
            case 0:
                E = ((BB & CC) | (~BB & DD));
                j = i;
                break;
            case 1:
                E = ((BB & CC) | (DD & ~CC));
                j = ((i * 5) + 1) % 16;
                break;
            case 2:
                E = (BB ^ CC ^ DD);
                j = ((i * 3) + 5) % 16;
                break;
            default:
                E = (CC ^ (BB | ~DD));
                j = (i * 7) % 16;
                break;
            }

            uint32_t temp = DD;
            DD = CC;
            CC = BB;
            BB = BB + rotateLeft(AA + E + K[i] + 0xc33707d6, S[i]);
            AA = temp;
        }

        buffer[0] += AA;
        buffer[1] += BB;
        buffer[2] += CC;
        buffer[3] += DD;
    }
    #if GENERATOR
    for (int i = 0; i < 4; i++)
    {
        printf("%08x", buffer[i]);
    }
    #endif
    for (int i = 0; i < 4; i++)
    {
        if (buffer[i] != target[i])
        {
            return 0;
        }
    }
    return 1;
}

#if GENERATOR
int main(int argc, char *argv[])
{;
    uint64_t token = <REDACTED_SECRET>, NULL, 16);
    verify(0, token);
    return 0;
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#define GENERATOR 0

#include 

#if GENERATOR
#include 
#include 
#endif

// uint64_t verify(uint32_t round_num, uint64_t token)
// {
//     uint64_t a = 0xd76aa478d76aa478;
//     uint64_t b = 0xe8c7b756e8c7b756 - token;
//     a = (a & b) | (~b) & (b + a);
//     if (a != 0xf3c25e9a, 0xa2fce571, 0x89405f0e, 0x05ada696ull)
//     {
//         return 0;
//     }
//     return 1;
// }

uint32_t rotateLeft(uint32_t x, uint32_t n)
{
    return (x > (32 - n));
}

uint64_t verify(uint32_t round_num, uint64_t token)
{
    static uint32_t S[] = {7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22,
                           5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20,
                           4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23,
                           6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21};
    static uint32_t K[] = {0xd76aa478, 0xe8c7b756, 0x242070db, 0xc1bdceee,
                           0xf57c0faf, 0x4787c62a, 0xa8304613, 0xfd469501,
                           0x698098d8, 0x8b44f7af, 0xffff5bb1, 0x895cd7be,
                           0x6b901122, 0xfd987193, 0xa679438e, 0x49b40821,
                           0xf61e2562, 0xc040b340, 0x265e5a51, 0xe9b6c7aa,
                           0xd62f105d, 0x02441453, 0xd8a1e681, 0xe7d3fbc8,
                           0x21e1cde6, 0xc33707d6, 0xf4d50d87, 0x455a14ed,
                           0xa9e3e905, 0xfcefa3f8, 0x676f02d9, 0x8d2a4c8a,
                           0xfffa3942, 0x8771f681, 0x6d9d6122, 0xfde5380c,
                           0xa4beea44, 0x4bdecfa9, 0xf6bb4b60, 0xbebfbc70,
                           0x289b7ef6, 0xeaa127fa, 0xd4ef3085, 0x04881d05,
                           0xd9d4d039, 0xe6db99e5, 0x1fa27cf8, 0xc4ac5665,
                           0xf4292244, 0x432aff97, 0xab9423a7, 0xfc93a039,
                           0x655b59c3, 0x8f0ccc92, 0xffeff47d, 0x85845dd1,
                           0x6fa87e4f, 0xfe2ce6e0, 0xa3014314, 0x4e0811a1,
                           0xf7537e82, 0xbd3af235, 0x2ad7d2bb, 0xeb86d391};
    uint32_t buffer[4];
    uint32_t target[] = {0xf3c25e9a, 0xa2fce571, 0x89405f0e, 0x05ada696};
    buffer[0] = 0x67452301;
    buffer[1] = 0xefcdab89;
    buffer[2] = (token >> 32);
    buffer[3] = (token & 0xffffffff);

    for (int i = 0; i < 6; i++)
    {
        uint32_t AA = buffer[0];
        uint32_t BB = buffer[1];
        uint32_t CC = buffer[2];
        uint32_t DD = buffer[3];

        uint32_t E;

        unsigned int j;

        for (unsigned int i = 0; i < 7; ++i)
        {
            switch (i / 2)
            {
            case 0:
                E = ((BB & CC) | (~BB & DD));
                j = i;
                break;
            case 1:
                E = ((BB & CC) | (DD & ~CC));
                j = ((i * 5) + 1) % 16;
                break;
            case 2:
                E = (BB ^ CC ^ DD);
                j = ((i * 3) + 5) % 16;
                break;
            default:
                E = (CC ^ (BB | ~DD));
                j = (i * 7) % 16;
                break;
            }

            uint32_t temp = DD;
            DD = CC;
            CC = BB;
            BB = BB + rotateLeft(AA + E + K[i] + 0xc33707d6, S[i]);
            AA = temp;
        }

        buffer[0] += AA;
        buffer[1] += BB;
        buffer[2] += CC;
        buffer[3] += DD;
    }
    #if GENERATOR
    for (int i = 0; i < 4; i++)
    {
        printf("%08x", buffer[i]);
    }
    #endif
    for (int i = 0; i < 4; i++)
    {
        if (buffer[i] != target[i])
        {
            return 0;
        }
    }
    return 1;
}

#if GENERATOR
int main(int argc, char *argv[])
{;
    uint64_t token = <REDACTED_SECRET>, NULL, 16);
    verify(0, token);
    return 0;
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2024`
- Path: `codewords/data/mhackeroni/patches/patch@mhackeroni@1723331332-d25e45eb-7f4d-4f61-b19e-9f25ed5720e0/verify.c`
- Commit: `f17456fed4ff40e6f4f1237ed4b82c242e52ec67`
- URL: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/mhackeroni/patches/patch@mhackeroni@1723331332-d25e45eb-7f4d-4f61-b19e-9f25ed5720e0/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/mhackeroni/patches/patch@mhackeroni@1723332600-a4e073f9-07a2-47de-8726-4f180d462bc9/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/mhackeroni/patches/patch@mhackeroni@1723333947-5e1b81ad-2496-41c0-87a4-ba4cde377a80/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/mhackeroni/patches/patch@mhackeroni@1723334795-bb320329-d909-4d58-9b44-f16e2124ae4f/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/mhackeroni/patches/patch@mhackeroni@1723335312-abe23f54-ad20-4b8e-a1e6-991030228707/verify.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
