# 2026山东省赛总决赛 Crypto3-投影协议权重攻击

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48E0F1AD1B6D5CA4`
> Repository: Dest1ny-Sec/Des-CTF-Knowledge
> Original path: CTF大赛WP集合/articles/2026山东省赛总决赛_Crypto3_投影协议权重攻击.full.md
> Source: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/CTF大赛WP集合/articles/2026山东省赛总决赛_Crypto3_投影协议权重攻击.full.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF大赛WP集合
**Difficulty:** 

## Description

n=38，预算是 40 —— 只比维度多 2 次。这意味着必须做到「维度 + 常数次」而不是「2×维度」。 朴素思路 w = e_i（单位向量）会被两个条件卡死： 1. sum(e_i) = 1 其实满足归一化，但其他项是 0，违反 0 < w < p 2. 所以只能凑 w = e_i + (1 - e_i) 的补偿项，每次查询只多拿一个坐标 真正的突破口：归一化约束是线性的，差分向量天然满足它。 设基线向量 sum(b) = (n-1) + a = 1 mod p ✓，且所有分量 1 ≤ x < p ✓（a = 65501）。 再构造差分向量 b_i = b + e_i - e_last，即第 i 项 +1、最后一项 -1： 于是 这正是我们想要的线性方程，而且构造出的 n 个向量是线性无关的。

## Concept

n=38，预算是 40 —— 只比维度多 2 次。这意味着必须做到「维度 + 常数次」而不是「2×维度」。 朴素思路 w = e_i（单位向量）会被两个条件卡死： 1. sum(e_i) = 1 其实满足归一化，但其他项是 0，违反 0 < w < p 2. 所以只能凑 w = e_i + (1 - e_i) 的补偿项，每次查询只多拿一个坐标 真正的突破口：归一化约束是线性的，差分向量天然满足它。 设基线向量 sum(b) = (n-1) + a = 1 mod p ✓，且所有分量 1 ≤ x < p ✓（a = 65501）。 再构造差分向量 b_i = b + e_i - e_last，即第 i 项 +1、最后一项 -1： 于是 这正是我们想要的线性方程，而且构造出的 n 个向量是线性无关的。

## Objective

Reproduce the documented solution for 2026山东省赛总决赛 Crypto3-投影协议权重攻击 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目
- 题目 (command 2)
- 关键观察
- 关键观察 (command 2)

## Tools

python

## Phases

### analysis: 题目

projection.py：

Documented artifact:
projection / tcp

每行一个 JSON。连接后返回 n、p、budget。

请求：{"weights": [整数, ...]}
响应：{"value": 整数}

向量长度 n；各项在 1..p-1；权重之和模 p 等于 1。
每连接最多 budget 次请求。

### analysis: 题目 (command 2)

projection.py：

```python
P = 65537
N = 38
BUDGET = 40

def project(secret, weights, mask):
    if len(weights) != N: raise ValueError('dimension')
    if any(type(w) is not int or not 0 < w < P for w in weights): raise ValueError('range')
    if sum(weights) % P != 1: raise ValueError('normalization')
    return (sum(w*x for w,x in zip(weights,secret)) + mask) % P
```

### analysis: 关键观察

n=38，预算是 40 —— 只比维度多 2 次。这意味着必须做到「维度 + 常数次」而不是「2×维度」。 朴素思路 w = e_i（单位向量）会被两个条件卡死： 1. sum(e_i) = 1 其实满足归一化，但其他项是 0，违反 0 < w < p 2. 所以只能凑 w = e_i + (1 - e_i) 的补偿项，每次查询只多拿一个坐标 真正的突破口：归一化约束是线性的，差分向量天然满足它。 设基线向量 sum(b) = (n-1) + a = 1 mod p ✓，且所有分量 1 ≤ x < p ✓（a = 65501）。 再构造差分向量 b_i = b + e_i - e_last，即第 i 项 +1、最后一项 -1： 于是 这正是我们想要的线性方程，而且构造出的 n 个向量是线性无关的。

Documented artifact:
b = (1, 1, ..., 1, a),  a = 1 - (n-1) mod p

### analysis: 关键观察 (command 2)

n=38，预算是 40 —— 只比维度多 2 次。这意味着必须做到「维度 + 常数次」而不是「2×维度」。 朴素思路 w = e_i（单位向量）会被两个条件卡死： 1. sum(e_i) = 1 其实满足归一化，但其他项是 0，违反 0 < w < p 2. 所以只能凑 w = e_i + (1 - e_i) 的补偿项，每次查询只多拿一个坐标 真正的突破口：归一化约束是线性的，差分向量天然满足它。 设基线向量 sum(b) = (n-1) + a = 1 mod p ✓，且所有分量 1 ≤ x < p ✓（a = 65501）。 再构造差分向量 b_i = b + e_i - e_last，即第 i 项 +1、最后一项 -1： 于是 这正是我们想要的线性方程，而且构造出的 n 个向量是线性无关的。

Documented artifact:
sum(b_i) = sum(b) + 1 - 1 = 1 mod p  ✓ 仍然合法

### analysis: 关键观察 (command 3)

n=38，预算是 40 —— 只比维度多 2 次。这意味着必须做到「维度 + 常数次」而不是「2×维度」。 朴素思路 w = e_i（单位向量）会被两个条件卡死： 1. sum(e_i) = 1 其实满足归一化，但其他项是 0，违反 0 < w < p 2. 所以只能凑 w = e_i + (1 - e_i) 的补偿项，每次查询只多拿一个坐标 真正的突破口：归一化约束是线性的，差分向量天然满足它。 设基线向量 sum(b) = (n-1) + a = 1 mod p ✓，且所有分量 1 ≤ x < p ✓（a = 65501）。 再构造差分向量 b_i = b + e_i - e_last，即第 i 项 +1、最后一项 -1： 于是 这正是我们想要的线性方程，而且构造出的 n 个向量是线性无关的。

Documented artifact:
S_i - S_0 = x_i - x_last

### analysis: 攻击

取 n 个向量： （共 n 个，构成满秩矩阵，因为 v_i - v_0 = e_i - e_last 张成 x_i - x_last 的空间，加上 v_0 本身提供绝对尺度） 对每个向量查询得到 S_i，组成 在 mod 65537 下做高斯消元。

Documented artifact:
v_0 = b                      (基线)
v_i = b + e_i - e_last   (i = 1..n-2)

### analysis: 攻击 (command 2)

取 n 个向量： （共 n 个，构成满秩矩阵，因为 v_i - v_0 = e_i - e_last 张成 x_i - x_last 的空间，加上 v_0 本身提供绝对尺度） 对每个向量查询得到 S_i，组成 在 mod 65537 下做高斯消元。

Documented artifact:
x = M^{-1} S   (mod p)

### analysis: 完整脚本（已本地验证跑通）

Perform the documented 完整脚本（已本地验证跑通） step.

```python
P, N, BUDGET = 65537, 38, 40

def attack(ask):
    """ask(w) -> 返回 oracle 的 value；w 必须满足 0<w<p 且 sum(w)%p==1"""
    a = (1 - (N - 1)) % P
    base = [1] * (N - 1) + [a]
    assert sum(base) % P == 1 and all(0 < x < P for x in base)

    vecs = [base]
    for i in range(N - 1):                     # i = 0..N-2
        w = list(base)
        w[i] += 1
        w[-1] -= 1
        assert sum(w) % P == 1 and all(0 < x < P for x in w)
        vecs.append(w)
    assert len(vecs) == N

    S = [ask(v) for v in vecs]                 # N 次查询，38 < 40

    # mod P 高斯消元
    A = [vecs[i][:] + [S[i]] for i in range(N)]
    for col in range(N):
        piv = next(r for r in range(col, N) if A[r][col] % P)
        A[col], A[piv] = A[piv], A[col]
        inv = pow(A[col][col], -1, P)
        A[col] = [(v * inv) % P for v in A[col]]
        for r in range(N):
            if r != col and A[r][col]:
                f = A[r][col]
                A[r] = [(A[r][c] - f * A[col][c]) % P for c in range(N + 1)]
    return [A[i][N] for i in range(N)]
```

### analysis: 本地验证结果

恢复出来 x[0:3] = [17612, 8272, 33433]，与 secret[0:3] 完全一致。

```python
secret = <REDACTED_SECRET>, P) for _ in range(N)]
got    = attack(lambda w: project(secret, w, mask))

assert got == secret        # ✅ 恢复成功
print("查询次数:", 38, "/ 预算 40")
```

## Source

- Repository: `Dest1ny-Sec/Des-CTF-Knowledge`
- Path: `CTF大赛WP集合/articles/2026山东省赛总决赛_Crypto3_投影协议权重攻击.full.md`
- Commit: `f10349b4800ec704f7b2514618bc20ea97da5119`
- URL: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/CTF大赛WP集合/articles/2026山东省赛总决赛_Crypto3_投影协议权重攻击.full.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
