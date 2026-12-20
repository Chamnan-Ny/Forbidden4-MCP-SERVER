# CTF Crypto - Elliptic Curve Attacks - Smart's Attack (Anomalous Curves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E9F36ADC21B78033`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#smarts-attack-anomalous-curves
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When to use: Curve order equals field characteristic p (anomalous curve). Solves ECDLP in O(1) via p-adic lifting.

## Concept

Apply the documented Smart's Attack (Anomalous Curves) technique when a challenge shows the same pattern.

## Objective

Apply the documented Smart's Attack (Anomalous Curves) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/3 snippets parsed; none executed.

## Indicators

- When to use: Curve order equals field characteristic p (anomalous curve). Solves ECDLP in O(1) via p-adic lifting.
- Smart's Attack (Anomalous Curves)

## Tools

python, pycryptodome, z3, sage

## Phases

### analysis: Recognize Smart's Attack (Anomalous Curves)

When to use: Curve order equals field characteristic p (anomalous curve). Solves ECDLP in O(1) via p-adic lifting.

### exploitation: Smart's Attack (Anomalous Curves)

Apply the documented smart's attack (anomalous curves) technique with challenge-specific parameters and inspect the result.

```python
from ecdsa.ellipticcurve import CurveFp, Point
from Crypto.Util.number import inverse

curve = CurveFp(p, a, b)
# Anomalous check: compute curve order (for small p brute, else given)
# If order == p, use Smart's p-adic lift below without Sage
```

### analysis: Smart's Attack (Anomalous Curves) (implementation 2)

Apply the documented smart's attack (anomalous curves) technique with challenge-specific parameters and inspect the result.

```python
# pow(x, -1, m) is stdlib Python 3.8+ (use Crypto.Util.number.inverse only for older runtimes).

def lift_point(x, y, p, a, b, mod=None):
    """Hensel lift (x,y) on y^2 = x^3 + a*x + b from mod p to mod p^2. O(1)."""
    if mod is None:
        mod = p * p
    rhs = (pow(x, 3, mod) + a * x + b) % mod
    c = (y * y - rhs) // p                 # exactly divisible by p
    t = (-c * pow(2 * y % p, -1, p)) % p   # solve c + 2*y*t == 0 (mod p)
    return (x % mod, (y + t * p) % mod)

# --- Jacobian coordinates over Z/p^2: (X,Y,Z)  (X/Z^2, Y/Z^3) ----------
# Affine arithmetic over Z/p^2 does NOT work here: while computing p*G_hat two
# addends become congruent mod p but not mod p^2, so (x2-x1) is a zero divisor
# and pow(..., -1, mod) raises ValueError -- the `inverse()` fallback raises the
# very same error. Jacobian formulas only add and multiply, nothing to invert.
def j_add(P, Q_, mod, a):
    if P[2] == 0:
        return Q_
    if Q_[2] == 0:
        return P
    X1, Y1, Z1 = P; X2, Y2, Z2 = Q_
    Z1Z1 = Z1 * Z1 % mod; Z2Z2 = Z2 * Z2 % mod
    U1 = X1 * Z2Z2 % mod                    # x1 * Z1^2 * Z2^2
    U2 = X2 * Z1Z1 % mod                    # x2 * Z1^2 * Z2^2
    S1 = Y1 * Z2 % mod * Z2Z2 % mod         # y1 * Z1^3 * Z2^3
    S2 = Y2 * Z1 % mod * Z1Z1 % mod         # y2 * Z1^3 * Z2^3
    u = (S2 - S1) % mod                     # (y2-y1)*Z1^3*Z2^3
    v = (U2 - U1) % mod                     # (x2-x1)*Z1^2*Z2^2
    if v == 0:                              # lambda = u/(v*Z1*Z2) blows up
        return j_double(P, mod, a) if u == 0 else (0, 1, 0)
    uu = u * u % mod; vv = v * v % mod
    X3 = (uu - vv * ((U1 + U2) % mod)) % mod
    Y3 = (u * ((vv * U1 - X3) % mod) - v * vv % mod * (Z2 * Z2Z2 % mod) * Y1) % mod
    Z3 = v * Z1 % mod * Z2 % mod
    return (X3, Y3, Z3)

def j_double(P, mod, a):
    if P[2] == 0 or P[1] == 0:
        return (0, 1, 0)
    X1, Y1, Z1 = P
    XX = X1 * X1 % mod; YY = Y1 * Y1 % mod; YYYY = YY * YY % mod; ZZ = Z1 * Z1 % mod
    S = 2 * ((X1 + YY) * (X1 + YY) % mod - XX - YYYY) % mod
    M = (3 * XX + a * ZZ % mod * ZZ) % mod
    T = (M * M - 2 * S) % mod
    X3 = T
    Y3 = (M * ((S - T) % mod) - 8 * YYYY) % mod
    Z3 = ((Y1 + Z1) * (Y1 + Z1) - YY - ZZ) % mod
    return (X3, Y3, Z3)

def j_mul(P, k, mod, a):
    R = (0, 1, 0); Q_ = P
    while k:
        if k & 1:
            R = j_add(R, Q_, mod, a)
        Q_ = j_double(Q_, mod, a)
        k >>= 1
    return R

def psi_jac(P, mod):
    """x/y for a Jacobian point: (X/Z^2)/(Y/Z^3) == X*Z/Y. None if Y is a zero divisor."""
    X, Y, Z = P
    try:
        return X * Z % mod * pow(Y, -1, mod) % mod
    except ValueError:
        return None

def mul_affine(P, k, p, a):
    """Reference scalar multiplication over GF(p) - used only to verify a candidate."""
    def add(P_, Q_):
        if P_ is None:
            return Q_
        if Q_ is None:
            return P_
        x1, y1 = P_; x2, y2 = Q_
        if x1 == x2 and (y1 + y2) % p == 0:
            return None
        if P_ == Q_:
            lam = (3 * x1 * x1 + a) * pow(2 * y1 % p, -1, p) % p
        else:
            lam = (y2 - y1) * pow((x2 - x1) % p, -1, p) % p
        x3 = (lam * lam - x1 - x2) % p
        return (x3, (lam * (x1 - x3) - y1) % p)
    R = None; Q__ = P
    while k:
        if k & 1:
            R = add(R, Q__)
        Q__ = add(Q__, Q__)
        k >>= 1
    return R

def smart_attack(p, a, b, G, Q):
    """Recover d with Q = d*G on an anomalous curve (#E == p). None if this curve's
    canonical lift has order p in E(Z/p^2) (then p*G_hat == O and psi is undefined);
    for those curves use Sage, whose discrete_log handles anomalous curves itself."""
    mod = p * p
    gx, gy = G; qx, qy = Q
    # two y-roots per x (negation); try both signs
    for sg in (1, -1):
        for sq in (1, -1):
            try:
                Gl = lift_point(gx, sg * gy % p, p, a, b)
                Ql = lift_point(qx, sq * qy % p, p, a, b)
                sG = psi_jac(j_mul((Gl[0], Gl[1], 1), p, mod, a), mod)
                sQ = psi_jac(j_mul((Ql[0], Ql[1], 1), p, mod, a), mod)
            except ValueError:
                continue
            if sG is None or sQ is None:
                continue
            # Satoh-Skjernaa-Taguchi: psi(p*P_hat) must be divisible by p
            if sG % p or sQ % p:
                continue
            vg = (sG // p) % p; vq = (sQ // p) % p
            if vg == 0:
                continue
            secret = (vq * pow(vg, -1, p)) % p
            if mul_affine(G, secret, p, a) == Q:
                return secret
            if mul_affine(G, (-secret) % p, p, a) == Q:
                return (-secret) % p
    return None
```

### analysis: Smart's Attack (Anomalous Curves) (implementation 3)

Apply the documented smart's attack (anomalous curves) technique with challenge-specific parameters and inspect the result.

```python
E = EllipticCurve(GF(p), [a, b])
G = E(Gx, Gy)
Q = E(Qx, Qy)
# Sage's discrete_log handles anomalous curves automatically
secret =
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#smarts-attack-anomalous-curves

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
