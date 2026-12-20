# xorry

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F50A2C3FDDBB6CAD`
> Repository: aymanbenayad/CTFLocal-ENSIAS-2026
> Original path: crypto/xorry/solve/README.md
> Source: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/crypto/xorry/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTFLocal ENSIAS 2026
**Difficulty:** 

## Description

Description: "An intruder xored my flag! Fortunately I still have the hash." The files attack.py and hash were provided.

## Concept

Description: "An intruder xored my flag! Fortunately I still have the hash." The files attack.py and hash were provided.

## Objective

Reproduce the documented solution for xorry and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python, file, openssl

## Phases

### analysis: Writeup

The flag is encrypted using a repeated 10-byte XOR key. Since a hash of the plaintext is provided, the first instinct might be to brute-force the key. However, with a 10-byte key, there are $256^{10} \approx 10^{24}$ combinations, making a blind brute-force attack impossible. We can significantly reduce the search space using a Known Plaintext Attack (KPA). Since we know the flag format starts with <REDACTED_FLAG>, we can recover parts of the key: 1. Prefix: Comparing INSEC{ with the firs

```c
#include 
#include 
#include 
#include 
#include 
#include 

//gcc -O3 -fopenmp solve_fast.c -o solve_fast -lssl -lcrypto

void h2b(const char *hex, uint8_t *bytes, size_t len) {
    for (size_t i = 0; i < len; i++) {
        unsigned int val;
        sscanf(hex + 2 * i, "%02x", &val);
        bytes[i] = (uint8_t)val;
    }
}

int main() {
    const char *hex = "fc461906af14bc352842db573e70b43b93384807816b011cad218826282cd9391e17800aae10482cfa4e1505ad5eb83161";
    size_t l = 49;
    uint8_t ct[49];
    h2b(hex, ct, l);

    char th_hex[129];
    FILE *f = fopen("hash", "r");
    if (!f) return 1;
    fscanf(f, "%128s", th_hex);
    fclose(f);

    uint8_t th[64];
    h2b(th_hex, th, 64);

    uint8_t k[10] = {0};
    const char *p = "INSEC{";
    
    for (int i = 0; i < 6; i++) k[i] = ct[i] ^ p[i];
    k[8] = ct[48] ^ '}'; 

    int found = 0;
    #pragma omp parallel for collapse(2) shared(found)
    for (int k6 = 0; k6 < 256; k6++) {
        for (int k7 = 0; k7 < 256; k7++) {
            if (found) continue;
            for (int k9 = 0; k9 < 256; k9++) {
                uint8_t lk[10];
                memcpy(lk, k, 10);
                lk[6] = (uint8_t)k6;
                lk[7] = (uint8_t)k7;
                lk[9] = (uint8_t)k9;

                uint8_t pt[49];
                for (size_t i = 0; i < 49; i++) pt[i] = ct[i] ^ lk[i % 10];

                uint8_t h[64];
                SHA512(pt, 49, h);

                if (memcmp(h, th, 64) == 0) {
                    #pragma omp critical
                    {
                        if (!found) {
                            printf("FLAG: %.*s\n", (int)l, pt);
                            found = 1;
                        }
                    }
                }
            }
        }
    }
    return 0;
}
```

**Expected:** reveals the first 6 bytes of the key ($k[0]$ to $k[5]$).

## Source

- Repository: `aymanbenayad/CTFLocal-ENSIAS-2026`
- Path: `crypto/xorry/solve/README.md`
- Commit: `6ae0d27a4648397d2b4784a3ac4eb8da999f9e35`
- URL: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/crypto/xorry/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
