---
id: challenge-greatest-common-divisor-25e340
name: greatest common divisor
description: The following examples calculate the greatest common divisor of two given integers. Using gcd method of math in Python, we can easily compute GCD. The following snippet shows how the GCD works with the last example above (gcd(28, 72)). We got the decimal 4 before the final result is zero. This is the greatest common remainder.
category: pwn
triggers: [greatest common divisor, general, unknown, greatest, common, divisor]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-b33f09ddf0c5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# greatest common divisor

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-b33f09ddf0c5.json` (`TECH-119E41F13B6EF21B`)
**Source validation:** `imported`

## When to use

- greatest common divisor
- general
- Unknown

## Steps

### 1. Basic

The following examples calculate the greatest common divisor of two given integers. Using gcd method of math in Python, we can easily compute GCD. The following snippet shows how the GCD works with the last example above (gcd(28, 72)). We got the decimal 4 before the final result is zero. This is the greatest common remainder.

```python
import math

math.gcd(2, 8) # result: 2

math.gcd(5, 15) # result: 5

math.gcd(28, 72) # result: 4
```

**Expected:** shows how the GCD works with the last example above (gcd(28, 72)).

### 2. Basic (command 2)

The following examples calculate the greatest common divisor of two given integers. Using gcd method of math in Python, we can easily compute GCD. The following snippet shows how the GCD works with the last example above (gcd(28, 72)). We got the decimal 4 before the final result is zero. This is the greatest common remainder.

```python
# Calculate a remainder of 72/28
72 % 28 = 16
# Calculate a remainder using the previous number 16
28 % 16 = 12
# Repeat...
16 % 12 = 4
12 % 4 = 0
```

**Expected:** shows how the GCD works with the last example above (gcd(28, 72)).

### 3. Extended Euclidean Algorithm

The Extended Euclidean Algorithm finds integer coefficients x and y as such that below, if we have values of a and b. The following Python script is an example to find the coefficients. It refers to this article.

```python
a * x + b * y = gcd(a, b)
```

### 4. Extended Euclidean Algorithm (command 2)

The Extended Euclidean Algorithm finds integer coefficients x and y as such that below, if we have values of a and b. The following Python script is an example to find the coefficients. It refers to this article.

```python
def egcd(a, b):
    if a == 0:
        return b, 0, 1

    gcd, x1, y1 = egcd(b % a, a)

    x = y1 - (b//a) * x1
    y = x1
    return gcd, x, y

# example values given
a = 25031
b = 39125

print(egcd(a, b))
```

### 5. Co-prime Numbers

If all numbers given are primes, the following principle holds.

```python
a = 2
b = 3
c = 5

gcd(a*b, a*c) # 2 (a)
gcd(b*a, b*c) # 3 (b)
gcd(c*a, c*b) # 5 (c)
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
