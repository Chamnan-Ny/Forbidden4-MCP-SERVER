# HEuristic Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FFA25E4F88FD6F53`
> Repository: hax1ng/r3ctf-2026-writeups
> Original path: crypto/HEuristic.md
> Source: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/crypto/HEuristic.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The server uses Microsoft SEAL / CKKS-style encryption. It secretly chooses a value called delta, and our goal is to recover it. The important bug is that the service lets us encrypt chosen plaintexts, then decrypt ciphertexts, and the decryption leaks the first 96 plaintext coefficients with only a small amount of random noise added. So if we choose plaintext coefficients carefully, every leaked coefficient becomes a noisy equation involving the same secret delta. After collecting 96 noisy equations, we shrink the possible range for delta until only one value is left. Then we submit that value and get the flag.

## Concept

The server uses Microsoft SEAL / CKKS-style encryption. It secretly chooses a value called delta, and our goal is to recover it. The important bug is that the service lets us encrypt chosen plaintexts, then decrypt ciphertexts, and the decryption leaks the first 96 plaintext coefficients with only a small amount of random noise added. So if we choose plaintext coefficients carefully, every leaked coefficient becomes a noisy equation involving the same secret delta. After collecting 96 noisy equations, we shrink the possible range for delta until only one value is left. Then we submit that value and get the flag.

## Objective

Reproduce the documented solution for HEuristic Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What the server does
- What the server does (command 2)
- The important encryption behavior
- The important encryption behavior (command 2)

## Tools

python

## Phases

### analysis: What the server does

The service starts by setting up CKKS encryption parameters: This gives a large modulus q, printed to us at startup: Then the server randomly chooses the secret value: Our goal is to submit the exact delta. The menu gives us three useful options:

```cpp
parms.set_poly_modulus_degree(4096);
parms.set_coeff_modulus(CoeffModulus::Create(4096, {48, 48, 48, 48, 48}));
```

**Expected:** q = 6277101715473810179849235372514429772715831797744269418497
...
1. encrypt
2. decrypt
3. submit

### analysis: What the server does (command 2)

The service starts by setting up CKKS encryption parameters: This gives a large modulus q, printed to us at startup: Then the server randomly chooses the secret value: Our goal is to submit the exact delta. The menu gives us three useful options:

```cpp
delta = random_below(q - 1, rng) + 1;
```

**Expected:** q = 6277101715473810179849235372514429772715831797744269418497
...
1. encrypt
2. decrypt
3. submit

### analysis: The important encryption behavior

When we ask the server to encrypt a vector of coefficients, each coefficient m gets multiplied by the secret delta modulo q: Conceptually, this means the plaintext inside the ciphertext contains: So if we control m, we get to create multiples of delta. There is one restriction. The server refuses coefficients too close to zero modulo q: So we cannot directly use tiny values like 1, 2, 3, etc. as plaintext coefficients.

```cpp
plain[i + j * coeff_count] = multiply_mod(coeff_rns[i][j], delta_rns[j], moduli[j]);
```

**Expected:** m * delta mod q

### analysis: The important encryption behavior (command 2)

When we ask the server to encrypt a vector of coefficients, each coefficient m gets multiplied by the secret delta modulo q: Conceptually, this means the plaintext inside the ciphertext contains: So if we control m, we get to create multiples of delta. There is one restriction. The server refuses coefficients too close to zero modulo q: So we cannot directly use tiny values like 1, 2, 3, etc. as plaintext coefficients.

```cpp
cpp_int abs_coeff = reduced > q / 2 ? q - reduced : reduced;
if (abs_coeff < q / 8) {
    throw std::invalid_argument("bad plaintext");
}
```

**Expected:** m * delta mod q

### exploitation: The decryption leak

When we submit a ciphertext to decrypt, the server decrypts it and prints the first 96 coefficients. For each of those 96 coefficients, it adds or subtracts random noise: So the leak is not exact. For each visible coefficient we receive something like: where: That sounds like a lot, but q is about 192 bits, so the noise is still small enough compared to q for us to recover the secret with enough equations. The server hides all coefficients after index 95: So we get exactly 96 useful leaks.

```cpp
cpp_int noise_bound = cpp_int(5) << 185;
...
cpp_int noise = random_below(noise_bound, noise_rng);
...
value = coeffs[i] + noise;
// or
value = coeffs[i] - noise;
```

**Expected:** leak_i = real_i +/- noise mod q
...
noise < 5 * 2^185

### exploitation: The decryption leak (command 2)

When we submit a ciphertext to decrypt, the server decrypts it and prints the first 96 coefficients. For each of those 96 coefficients, it adds or subtracts random noise: So the leak is not exact. For each visible coefficient we receive something like: where: That sounds like a lot, but q is about 192 bits, so the noise is still small enough compared to q for us to recover the secret with enough equations. The server hides all coefficients after index 95: So we get exactly 96 useful leaks.

```cpp
if (i < 96) {
    cout << noisy_value;
} else {
    cout << '*';
}
```

**Expected:** leak_i = real_i +/- noise mod q
...
noise < 5 * 2^185

### analysis: Turning the leak into equations

If we encrypt a coefficient m_i, the real decrypted value is: The server gives us: We want equations that look like: with nice increasing multipliers c_i. The plaintext restriction prevents us from directly choosing small c_i, but we can use a trick. Choose an odd number c_i, and set: Because q is odd and c_i is odd, this is an integer. Then: Modulo q, that means: So after decrypting and doubling the leak: The noise also doubles, but that is fine.

**Expected:** m_i * delta mod q
...
z_i = m_i * delta + small_noise mod q
...
c_i * delta + small_noise mod q
...
m_i = (q + c_i) / 2
...
2 * m_i = q + c_i
...
2 * m_i = c_i mod q
...
2 * z_i = c_i * delta + small_noise mod q

### analysis: Choosing the multipliers

I used rapidly growing multipliers: These are all odd. Then the plaintext coefficients are: These pass the server's plaintext check because they are near q / 2, not near zero. This is the key trick: we smuggle in small-ish modular multipliers while still giving the server plaintexts that look safely far from zero.

```python
c_0 = 1
c_i = 4^i + 1
```

### analysis: Choosing the multipliers (command 2)

I used rapidly growing multipliers: These are all odd. Then the plaintext coefficients are: These pass the server's plaintext check because they are near q / 2, not near zero. This is the key trick: we smuggle in small-ish modular multipliers while still giving the server plaintexts that look safely far from zero.

```python
m_i = (q + c_i) // 2
```

### exploitation: Recovering `delta` with interval shrinking

For each leak, after doubling, we have: and: with: where I used: The extra 2^180 is just a safety margin for encryption/decryption noise. For each equation, possible values of delta must satisfy: for some integer k. This inequality gives intervals of possible delta values. We start with the full range: Then for each leaked coefficient, we intersect the current possible intervals with the new constraint. Each equation cuts the candidate range down more and more. With the 4^i + 1 multipliers, the

```python
E = 2 * (5 << 185) + (1 << 180)
```

**Expected:** w_i = 2 * z_i mod q
...
w_i = c_i * delta + error_i mod q
...
|error_i| <= E
...
|c_i * delta - w_i - k*q| <= E
...
0 <= delta < q
...
[90] c_bits=181 intervals=    1 total_bits= 10
[91] c_bits=183 intervals=    1 total_bits=  8
[92] c_bits=185 intervals=    1 total_bits=  6
[93] c_bits=187 intervals=    1 total_bits=  1

### exploitation: Solver

The full solver I used is in solve.py. The important parts are below. Generate the special plaintexts: Intersect possible delta intervals: Recover the secret:

```python
def make_multipliers(q):
    cs = []
    for i in range(96):
        c = 1 if i == 0 else (1 << (2 * i)) + 1
        cs.append(c)

    coeffs = [(q + c) // 2 for c in cs]
    return cs, coeffs
```

### exploitation: Solver (command 2)

The full solver I used is in solve.py. The important parts are below. Generate the special plaintexts: Intersect possible delta intervals: Recover the secret:

```python
def ceil_div(a, b):
    return -((-a) // b)

def intersect(intervals, c, w, q):
    out = []
    for L, H in intervals:
        k_min = ceil_div(c * L - w - E, q)
        k_max = (c * H - w + E) // q

        for k in range(k_min, k_max + 1):
            lo = ceil_div(w + k * q - E, c)
            hi = (w + k * q + E) // c

            lo = max(lo, L)
            hi = min(hi, H)

            if lo <= hi:
                out.append((lo, hi))

    out.sort()

    merged = []
    for lo, hi in out:
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))

    return merged
```

## Source

- Repository: `hax1ng/r3ctf-2026-writeups`
- Path: `crypto/HEuristic.md`
- Commit: `9fba9f3c4edbdf007c3b05ae0144795728fbf69e`
- URL: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/crypto/HEuristic.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
