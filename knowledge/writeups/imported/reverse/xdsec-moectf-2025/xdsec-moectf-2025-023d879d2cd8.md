# Two cups of tea

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC0A7DA11D32E54F`
> Repository: XDSEC/MoeCTF_2025
> Original path: writeups/lo4pca/Reverse/Two cups of tea.md
> Source: https://github.com/XDSEC/MoeCTF_2025/blob/da9e708029f4666da270064c5776ddd29c61dd6f/writeups/lo4pca/Reverse/Two%20cups%20of%20tea.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** MoeCTF 2025
**Difficulty:** 

## Description

Public moectf 2025 write-up for Two cups of tea.

## Concept

Public moectf 2025 write-up for Two cups of tea.

## Objective

Reproduce the documented solution for Two cups of tea and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
int v14;
v14 = *(_DWORD *)(a3 + 4LL * (((unsigned int)(v4 - 1640531527) >> 2) & 3));
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
#include 
#include 
#include 

#define DELTA 0x9E3779B9u
static inline uint32_t bswap32(uint32_t x) {
    return ((x & 0xFF000000) >> 24) |
           ((x & 0x00FF0000) >> 8 ) |
           ((x & 0x0000FF00) > 3)) + ((left >> 5) ^ (4*right))) ^ (((sum ^ right) + (k ^ left)))
    uint32_t a = ((uint32_t)16 * left) ^ (right >> 3);
    uint32_t b = (left >> 5) ^ ((uint32_t)4 * right);
    uint32_t c = (sum ^ right) + (k ^ left);
    return (a + b) ^ c;
}

void tea_encrypt(uint32_t *data, uint32_t *key)
{
    uint32_t block0 = data[0];
    uint32_t block1 = data[1];
    uint32_t block2 = data[2];
    uint32_t block3 = data[3];
    uint32_t block4 = data[4];
    uint32_t block5 = data[5];
    uint32_t block6 = data[6];
    uint32_t block7 = data[7];
    uint32_t block8 = data[8];
    uint32_t block9 = data[9];

    uint32_t sum = 0;
    const int rounds = 11;

    for (int r = 0; r > 2) & 3u;
        uint32_t k0 = key[idx];
        uint32_t k1 = key[idx ^ 1u];
        uint32_t k2 = key[idx ^ 2u];
        uint32_t k3 = key[idx ^ 3u];

        uint32_t temp_block0 = block0 + MIX(block9, block1, temp_sum, k0);
        block1 += MIX(temp_block0, block2, temp_sum, k1);
        block2 += MIX(block1, block3, temp_sum, k2);
        block3 += MIX(block2, block4, temp_sum, k3);
        block4 += MIX(block3, block5, temp_sum, k0);
        block5 += MIX(block4, block6, temp_sum, k1);
        block6 += MIX(block5, block7, temp_sum, k2);
        block7 += MIX(block6, block8, temp_sum, k3);
        block8 += MIX(block7, block9, temp_sum, k0);
        block9 += MIX(block8, temp_block0, temp_sum, k1);

        sum = temp_sum;
        block0 = temp_block0;
    }

    data[0] = block0; data[1] = block1; data[2] = block2; data[3] = block3; data[4] = block4;
    data[5] = block5; data[6] = block6; data[7] = block7; data[8] = block8; data[9] = block9;
}

void tea_decrypt(uint32_t *data, uint32_t *key)
{
    uint32_t block0 = data[0];
    uint32_t block1 = data[1];
    uint32_t block2 = data[2];
    uint32_t block3 = data[3];
    uint32_t block4 = data[4];
    uint32_t block5 = data[5];
    uint32_t block6 = data[6];
    uint32_t block7 = data[7];
    uint32_t block8 = data[8];
    uint32_t block9 = data[9];

    const int rounds = 11;
    uint32_t sum = DELTA * (uint32_t)rounds;

    for (int r = 0; r > 2) & 3u;
        uint32_t k0 = key[idx];
        uint32_t k1 = key[idx ^ 1u];
        uint32_t k2 = key[idx ^ 2u];
        uint32_t k3 = key[idx ^ 3u];

        uint32_t temp_block0 = block0;

        block9 -= MIX(block8, temp_block0, sum, k1);
        block8 -= MIX(block7, block9, sum, k0);
        block7 -= MIX(block6, block8, sum, k3);
        block6 -= MIX(block5, block7, sum, k2);
        block5 -= MIX(block4, block6, sum, k1);
        block4 -= MIX(block3, block5, sum, k0);
        block3 -= MIX(block2, block4, sum, k3);
        block2 -= MIX(block1, block3, sum, k2);
        block1 -= MIX(temp_block0, block2, sum, k1);
        block0 = temp_block0 - MIX(block9, block1, sum, k0);

        sum -= DELTA;
    }

    data[0] = block0; data[1] = block1; data[2] = block2; data[3] = block3; data[4] = block4;
    data[5] = block5; data[6] = block6; data[7] = block7; data[8] = block8; data[9] = block9;
}

int main(void)
{
    //直接从调试器的hex dump里复制的，需要转端序
    uint32_t data[10]={0x344C625D,0xADFE2986,0x9B37119D,0x1132D5FC,0xCE630F46,0x686E81C5,0xAD0053FE,0xEE15000A,0xBBDB0698,0x48264AEF};
    for(int i=0;i<10;i++){
        data[i]=bswap32(data[i]);
    }
    uint32_t key[4] = { 0x63656f6d, 0x21216674, 0x12345678, 0x9abcdef0 };
    tea_decrypt(data,key);
    char flag[41];
    memcpy(flag, data, 40);
    flag[40] = '\0';
    printf("%s\n", flag);
    return 0;
}
```

## Source

- Repository: `XDSEC/MoeCTF_2025`
- Path: `writeups/lo4pca/Reverse/Two cups of tea.md`
- Commit: `da9e708029f4666da270064c5776ddd29c61dd6f`
- URL: https://github.com/XDSEC/MoeCTF_2025/blob/da9e708029f4666da270064c5776ddd29c61dd6f/writeups/lo4pca/Reverse/Two%20cups%20of%20tea.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
