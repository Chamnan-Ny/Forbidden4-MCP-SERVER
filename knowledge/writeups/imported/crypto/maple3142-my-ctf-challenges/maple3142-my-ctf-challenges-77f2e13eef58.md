# Fast Cipher

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C92904933C1FC3E6`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2022/Fast Cipher/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/Fast%20Cipher/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** AIS 3 Pre Exam 2022
**Difficulty:** 

## Description

題目有個自創的 stream cipher，key 足足有 1024 bits 的大小。加密方法是透過取 key 的 lowest 8 bits 和 plaintext 的字元 xor，然後使用 key = f(key) 更新之。

## Concept

題目有個自創的 stream cipher，key 足足有 1024 bits 的大小。加密方法是透過取 key 的 lowest 8 bits 和 plaintext 的字元 xor，然後使用 key = f(key) 更新之。

## Objective

Reproduce the documented solution for Fast Cipher and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python

## Phases

### exploitation: Solution

解題關鍵在於函數 f(x) 的設計: 可以知道 $f(x)$ 是個多項式 mod M，其中 M 是 2 的次方。這邊需要用到一個數論中很基本的定理: $$ x \equiv y \pmod{ab} \implies x \equiv y \pmod{a} $$ 這很容易直接用定義證明: $ab|(x-y) \implies a|(x-y)$ 而加密的時候 xor 都只取了最後 8 bits，也就相當於說我們只在意 $\text{key} \bmod{2^8}$ 的值。而 $2^8$ 又是 $M$ 的一個因數，所以: $$ k_{n+1} \equiv f(k_{n}) \pmod{M} \implies k_{n+1} \equiv f(k_{n}) \pmod{2^8} $$ 也就是說只要知道 lowest 8 bits 就能推得下個 key 的 lowest 8 bits。同時利用 flag prefix 是 AIS3{ 的這個事實就能推出原本的 key & 0xff，然後解密整個 flag。 另外因為 $k_0$ 其實也只有 256 個選擇，直接爆破也行。

```python
M = 2**1024

def f(x):
    # this is a *fast* function
    return (
        4 * x**4 + 8 * x**8 + 7 * x**7 + 6 * x**6 + 3 * x**3 + 0x48763
    ) % M
```

### exploitation: Solution (command 2)

解題關鍵在於函數 f(x) 的設計: 可以知道 $f(x)$ 是個多項式 mod M，其中 M 是 2 的次方。這邊需要用到一個數論中很基本的定理: $$ x \equiv y \pmod{ab} \implies x \equiv y \pmod{a} $$ 這很容易直接用定義證明: $ab|(x-y) \implies a|(x-y)$ 而加密的時候 xor 都只取了最後 8 bits，也就相當於說我們只在意 $\text{key} \bmod{2^8}$ 的值。而 $2^8$ 又是 $M$ 的一個因數，所以: $$ k_{n+1} \equiv f(k_{n}) \pmod{M} \implies k_{n+1} \equiv f(k_{n}) \pmod{2^8} $$ 也就是說只要知道 lowest 8 bits 就能推得下個 key 的 lowest 8 bits。同時利用 flag prefix 是 AIS3{ 的這個事實就能推出原本的 key & 0xff，然後解密整個 flag。 另外因為 $k_0$ 其實也只有 256 個選擇，直接爆破也行。

```python
from cipher import encrypt

ct = bytes.fromhex(open("output.txt").read())
k = ct[0] ^ b"A"[0]
print(encrypt(ct, k))
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2022/Fast Cipher/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/Fast%20Cipher/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
