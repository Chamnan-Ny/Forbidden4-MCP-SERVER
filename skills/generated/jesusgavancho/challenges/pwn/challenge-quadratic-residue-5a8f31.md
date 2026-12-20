---
id: challenge-quadratic-residue-5a8f31
name: quadratic residue
description: An integer x is called a quadratic residue modulo p.
category: pwn
triggers: [quadratic residue, general, unknown, quadratic, residue]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-fa712418b84f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# quadratic residue

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-fa712418b84f.json` (`TECH-85B821D3E7BEE382`)
**Source validation:** `imported`

## When to use

- quadratic residue
- general
- Unknown

## Steps

### 1. Basic

An integer x is called a quadratic residue modulo p.

```python
a**2 = x mod p
```

### 2. Brute Force

To calculate a quadratic residue, the following Python script is an example for that.

```python
p = 71

for a in range(p):
    qr = (pow(a, 2, p))
    print(f"a={a} : qr={qr}")
```

### 3. Legendre Symbol

According to Legendre Symbol, the following rules hold: We can check if an integer is a quadratic residue or not referring to the above.

```python
# `a` is a quadratic residue and `a != 0 mod p`
a**(p-1)/2 mod p == 1

# `a` is a quadratic non-residue mod p
a**(p-1)/2 mod p == -1

# `a ≡ 0 mod p`
a**(p-1)/2 mod p == 0
```

### 4. Legendre Symbol (command 2)

According to Legendre Symbol, the following rules hold: We can check if an integer is a quadratic residue or not referring to the above.

```python
print(pow(a, (p-1)//2, p) == 1)
# If True, `a` is a quadratic resudiue.
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
