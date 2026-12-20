# double

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BBB75272BB191F16`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: Programming/double/exploit/README.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/double/exploit/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

n이 굉장히 크기 때문에 부동소수점 문제로 $(a+\sqrt{b})^n$을 정확히 계산할 수 없습니다. 따라서 단순히 double을 사용한다고 해결할 수 있는 문제가 아닙니다. 이를 정확히 계산하기 위해선 루트를 계산하지 않아도 되는 방법이 필요합니다. $A_n = (a+\sqrt{b})^n + (a-\sqrt{b})^n$라고 정의합시다. 이항정리에 따라 $A_n$은 정수이며, 그 값은 $(a+\sqrt{b})^n$의 정수 부분의 두 배입니다. 조건에서 $(a-1)^2 < b < a^2$라고 하였으므로 $(a-\sqrt{b}) < 1$이고, $(a-\sqrt{b})^n < 1$입니다. 따라서 $\lfloor (a+\sqrt{b})^n \rfloor = 2 * ((a+\sqrt{b})^n의\ 정수 \ 부분) - 1$입니다. $(a+\sqrt{b})^n = X_n+Y_n\sqrt{b}$으로 정의하겠습니다. $X_{n+1}+Y_{n+1}\sqrt{b} = (a+\sqrt{b})(X_n+Y_n\sqrt{b})=(aX_n+bY_n)+(X_n+aY_n)\sqrt{3}$이므로 $X_{n+1} = aX_n+b,Y_{n+1}=X_n+aY_n$입니다. 따라서 $$ \<REDACTED_FLAG> X_{n+1} \\ Y_{n+1} \<REDACTED_FLAG> {=} \<REDACTED_FLAG> a & b \\ 1 & a \<REDACTED_FLAG> \begin{p

## Concept

n이 굉장히 크기 때문에 부동소수점 문제로 $(a+\sqrt{b})^n$을 정확히 계산할 수 없습니다. 따라서 단순히 double을 사용한다고 해결할 수 있는 문제가 아닙니다. 이를 정확히 계산하기 위해선 루트를 계산하지 않아도 되는 방법이 필요합니다. $A_n = (a+\sqrt{b})^n + (a-\sqrt{b})^n$라고 정의합시다. 이항정리에 따라 $A_n$은 정수이며, 그 값은 $(a+\sqrt{b})^n$의 정수 부분의 두 배입니다. 조건에서 $(a-1)^2 < b < a^2$라고 하였으므로 $(a-\sqrt{b}) < 1$이고, $(a-\sqrt{b})^n < 1$입니다. 따라서 $\lfloor (a+\sqrt{b})^n \rfloor = 2 * ((a+\sqrt{b})^n의\ 정수 \ 부분) - 1$입니다. $(a+\sqrt{b})^n = X_n+Y_n\sqrt{b}$으로 정의하겠습니다. $X_{n+1}+Y_{n+1}\sqrt{b} = (a+\sqrt{b})(X_n+Y_n\sqrt{b})=(aX_n+bY_n)+(X_n+aY_n)\sqrt{3}$이므로 $X_{n+1} = aX_n+b,Y_{n+1}=X_n+aY_n$입니다. 따라서 $$ \<REDACTED_FLAG> X_{n+1} \\ Y_{n+1} \<REDACTED_FLAG> {=} \<REDACTED_FLAG> a & b \\ 1 & a \<REDACTED_FLAG> \begin{p

## Objective

Reproduce the documented solution for double and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, pwntools

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```cpp
// compile : /usr/bin/gcc prob.c -o prob
#include 
#include 
#include 
#include 
#pragma warning(disable : 4996)
#define ll long long
#define MOD 1000

using namespace std;

struct matrix
{
	ll m[2][2];
};

ll arr[101], inputa, inputb, n;
vector v;

int main() {
    scanf("%lld %lld %lld", &inputa, &inputb, &n);

	matrix init;
	init.m[0][0] = inputa;
	init.m[0][1] = inputb;
	init.m[1][0] = 1;
	init.m[1][1] = inputa;
	v.push_back(init);
	for (ll i = 1; i <= 70; i++) {
		matrix m1 = v[i - 1], m2;
		m2.m[0][0] = ((m1.m[0][0] * m1.m[0][0]) % MOD + (m1.m[0][1] * m1.m[1][0]) % MOD) % MOD;
		m2.m[0][1] = ((m1.m[0][0] * m1.m[0][1]) % MOD + (m1.m[0][1] * m1.m[1][1]) % MOD) % MOD;
		m2.m[1][0] = ((m1.m[1][0] * m1.m[0][0]) % MOD + (m1.m[1][1] * m1.m[1][0]) % MOD) % MOD;
		m2.m[1][1] = ((m1.m[1][0] * m1.m[0][1]) % MOD + (m1.m[1][1] * m1.m[1][1]) % MOD) % MOD;
		v.push_back(m2);
	}

    memset(arr, 0, sizeof(arr));
    for (ll i = 0; i <= 70; i++) {
        arr[i] = n % 2;
        n /= 2;
    }
    ll res[2] = { 1, 0 };

    for (ll i = 0; i <= 70; i++) {
        if (!arr[i]) continue;

        ll a = ((res[0] * v[i].m[0][0]) % MOD + (res[1] * v[i].m[0][1]) % MOD) % MOD;
        ll b = ((res[0] * v[i].m[1][0]) % MOD + (res[1] * v[i].m[1][1]) % MOD) % MOD;
        res[0] = a, res[1] = b;
        while (res[0] < 0) res[0] += MOD;
        while (res[1] < 0) res[1] += MOD;
    }
    printf("%03lld\n", (res[0] * 2 - 1 + MOD) % MOD);
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
from pwn import *

p = remote("localhost", 8011)
for i in range(10):
    p.recvuntil(b'prob num')
    p.recvline()
    msg = p.recvline()
    p2 = process('./ex')
    p2.send(msg)
    ans = p2.recvline()
    p2.close()
    p.send(ans)
p.interactive()
```

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `Programming/double/exploit/README.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/double/exploit/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
