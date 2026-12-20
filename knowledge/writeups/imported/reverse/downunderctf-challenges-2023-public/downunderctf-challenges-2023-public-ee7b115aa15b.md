# nt flag checker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BFC8EBE2F9E41A8A`
> Repository: downunderctf/Challenges_2023_Public
> Original path: rev/number-theoretic-flag-checker/src/nt_flag_checker.c
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/rev/number-theoretic-flag-checker/src/nt_flag_checker.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

include  include  define Q 7937 define ZETA 2805 define N 256

## Concept

include  include  define Q 7937 define ZETA 2805 define N 256

## Objective

Use the documented nt flag checker script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- nt flag checker
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  define Q 7937 define ZETA 2805 define N 256

**Expected:** The script's inputs and assumptions match the target.

### exploitation: nt flag checker

Run the documented nt flag checker script with challenge-specific values.

```c
#include 
#include 

#define Q 7937
#define ZETA 2805
#define N 256

int POINTS[N] = {4074, 1455, 891, 5096, 28, 6122, 2068, 704, 4580, 6480, 4182, 5243, 2685, 1102, 2504, 3812, 211, 1006, 7596, 1530, 799, 5539, 727, 3313, 1335, 1226, 6120, 2296, 2504, 447, 1902, 3393, 6614, 3827, 1532, 116, 5742, 7236, 80, 2688, 7754, 1563, 1918, 3739, 6177, 6805, 4307, 2005, 5423, 611, 2984, 7520, 1011, 6977, 4891, 3979, 5721, 539, 4055, 4990, 2175, 564, 4938, 4655, 6569, 7444, 6491, 2228, 4736, 1548, 5946, 6654, 4460, 4072, 6491, 7305, 2156, 2147, 3373, 4322, 6628, 4691, 6763, 6320, 37, 4509, 7870, 4644, 4028, 7076, 2827, 1921, 2992, 7316, 4806, 1375, 7264, 1471, 7446, 3743, 4069, 7613, 1284, 7933, 3439, 6909, 4150, 1543, 2862, 3452, 5114, 131, 246, 1700, 5230, 6932, 7176, 6984, 6837, 183, 2960, 2006, 6865, 1741, 3669, 7709, 7777, 5212, 6425, 3948, 5257, 7185, 4391, 4539, 2458, 1407, 2293, 1669, 3473, 5785, 6692, 7882, 4209, 4828, 3434, 4506, 5839, 6578, 6587, 7797, 2449, 6569, 3129, 1508, 4449, 6797, 1769, 4347, 7250, 751, 3892, 4899, 2216, 1746, 926, 1803, 3985, 705, 7416, 7029, 3965, 732, 4212, 175, 5538, 5673, 7441, 1352, 233, 1949, 7343, 2137, 3740, 1802, 3616, 6728, 5792, 433, 606, 6487, 4409, 4080, 1699, 967, 2789, 6314, 3146, 7452, 510, 4973, 1970, 5900, 5413, 1254, 146, 7665, 5124, 3622, 6258, 4063, 3456, 5228, 1387, 7359, 5885, 997, 3072, 884, 2780, 0, 222, 4840, 1193, 4913, 984, 2608, 2291, 1551, 6595, 7810, 5811, 7147, 682, 5000, 4413, 7743, 6106, 4231, 4336, 6047, 3478, 1935, 6396, 2303, 4407, 6919, 4488, 5276, 2171, 5376, 7662, 700, 3059, 1277, 4674};

int br(int x) {
    int y = 0;
    for(int i = 0; i > i) & 1;
    }
    return y;
}

int powmod(int base, int exp, int mod) {
    base %= mod;
    int res = 1;
    while(exp > 0) {
        if(exp & 1) {
            res = (res * base) % mod;
        }
        base = (base * base) % mod;
        exp >>= 1;
    }
    return res;
}

void transform(int r[N]) {
    int j;
    int k = 1;
    int l = 128;
    while(l >= 2) {
        int start = 0;
        while(start >= 1;
    }
}

int poly_eval(int r[N], int x) {
    int s = 0;
    for(int i = 0; i < N; i++) {
        s *= x;
        s += r[N - i - 1];
        s %= Q;
    }
    return s;
}

int main() {
    printf("What is the flag? ");

    char inp[N];
    scanf("%256s", inp);

    int poly[N] = {0};

    int len = strlen(inp);
    for(int i = 0; i < len; i++) {
        poly[i] = inp[i] * 61;
    }

    transform(poly);

    int good = 1;
    for(int i = 1; i < N; i++) {
        if((poly_eval(poly, i) - POINTS[i-1]) % Q != 0) {
            good = 0;
        }
    }

    if(good) {
        puts("Correct!");
    } else {
        puts("Incorrect!");
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `rev/number-theoretic-flag-checker/src/nt_flag_checker.c`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/rev/number-theoretic-flag-checker/src/nt_flag_checker.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
