# Hyperactive

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3DDF21C42600651B`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/crypto/Hyperactive/Iku-toppene/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/crypto/Hyperactive/Iku-toppene/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

In this CTF challenge, we are given the following encryption script as well as the output:

## Concept

The encryption script works on the Jacobian of a genus-3 hyperelliptic curve. It begins by defining some constants, and calculates prime $p$: $$ \large p = \<REDACTED_FLAG>-1}{a-1} $$ This is the same as the 7-th cyclotomic polynomial of $a$. So, $p = \Phi_{7}(a)$. The script then builds the hyperelliptic curve $H: y^{2} + y = \alpha x^{7}$ over $\mathbb{F_p}$, and its Jacobian $J(\mathbb{F_p})$. The flag is encoded in the x-coordinate of point $P \in H(\mathbb{F_p})$ , and the flag is encrypted by scaling the divisor-class $J(P)$ by $e=0x1337deadbeef1337$ in the Jacobian group. We are given the pair $(u,v)$ as the ciphertext. Recovering the order of the Jacobian Group Since the ciphertext is gen

## Objective

Reproduce the documented solution for Hyperactive and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge overview
- Source code analysis
- Source code analysis (command 2)
- Source code analysis (command 3)

## Tools

python, pycryptodome, sage

## Phases

### analysis: Challenge overview

In this CTF challenge, we are given the following encryption script as well as the output:

```python
a = 18446744073709551862
α = 115792089237316201600239092629181903022853076627057745643635536179347243697936
g = 3
n = 7
p = (a**n-1)//(a-1)
e = 0x1337deadbeef1337

assert is_prime(p)
assert pow(α, (p-1)//n, p) == a
R. = PolynomialRing(FiniteField(p))

H = HyperellipticCurve(α*x^n,1,'u,v')
assert H.genus() == g
J = H.jacobian()
J = J(J.base_ring())

# The flag has to be a valid point on the curve
P = H.lift_x(Integer(int.from_bytes(b"<REDACTED_FLAG>", 'big')))
encrypted = e * J(P)
print(encrypted[0].list())
print(encrypted[1].list())
```

**Expected:** Now that you're an expert in elliptic curves, meet their hyperactive cousin!
...
[37591645601766195349914241190244587541126648045894370496224605285205051789795607044058331351759777461098164398507872, 31825584496706095821807938099201614630698246114642375148953595216939791581619471005478949323508227490535910661480600, 38070154357732543786398829210104835275871944922030673096683631338658551155399049387419283060209447466278551582717763, 1]
[21531145860198597476878989237755710606843064008828229889869373339271596611957323351613721272489730980549489312170394, 8261157019291686096998910330610725289103621846918848921362473394138486389948240100075107913867104846969233604431830, 12307880594487906245908563779709403748007966885981814022547160387211433226745858660170917861206356995209959276604903]

### exploitation: Source code analysis

The encryption script works on the Jacobian of a genus-3 hyperelliptic curve. It begins by defining some constants, and calculates prime $p$: $$ \large p = \<REDACTED_FLAG>-1}{a-1} $$ This is the same as the 7-th cyclotomic polynomial of $a$. So, $p = \Phi_{7}(a)$. The script then builds the hyperelliptic curve $H: y^{2} + y = \alpha x^{7}$ over $\mathbb{F_p}$, and its Jacobian $J(\mathbb{F_p})$. The flag is encoded in the x-coordinate of point $P \in H(\mathbb{F_p})$ , and the flag is encrypted by s

```python
sage: (x^7 - 1)//(x - 1)
x^6 + x^5 + x^4 + x^3 + x^2 + x + 1
sage: cyclotomic_polynomial(7)
x^6 + x^5 + x^4 + x^3 + x^2 + x + 1
```

### exploitation: Source code analysis (command 2)

The encryption script works on the Jacobian of a genus-3 hyperelliptic curve. It begins by defining some constants, and calculates prime $p$: $$ \large p = \<REDACTED_FLAG>-1}{a-1} $$ This is the same as the 7-th cyclotomic polynomial of $a$. So, $p = \Phi_{7}(a)$. The script then builds the hyperelliptic curve $H: y^{2} + y = \alpha x^{7}$ over $\mathbb{F_p}$, and its Jacobian $J(\mathbb{F_p})$. The flag is encoded in the x-coordinate of point $P \in H(\mathbb{F_p})$ , and the flag is encrypted by s

```python
K. = CyclotomicField(7)
pi = K(a) - zeta
assert norm(pi) == p

def galois_embedding(k, x):
    return K.hom([zeta^k])(x)
```

### exploitation: Source code analysis (command 3)

The encryption script works on the Jacobian of a genus-3 hyperelliptic curve. It begins by defining some constants, and calculates prime $p$: $$ \large p = \<REDACTED_FLAG>-1}{a-1} $$ This is the same as the 7-th cyclotomic polynomial of $a$. So, $p = \Phi_{7}(a)$. The script then builds the hyperelliptic curve $H: y^{2} + y = \alpha x^{7}$ over $\mathbb{F_p}$, and its Jacobian $J(\mathbb{F_p})$. The flag is encoded in the x-coordinate of point $P \in H(\mathbb{F_p})$ , and the flag is encrypted by s

```python
for i in range(1,7):
    e = floor((2*i)/7) - floor((i)/7) - floor((i)/7)
    print(f"e{i} = {e}")
    
#e1 = 0
#e2 = 0
#e3 = 0
#e4 = 1
#e5 = 1
#e6 = 1
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/crypto/Hyperactive/Iku-toppene/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/crypto/Hyperactive/Iku-toppene/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
