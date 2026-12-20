# hokan solver slow

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB5B37DD476B669B`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: crypto/hokan/hokan_solver_slow.py
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/crypto/hokan/hokan_solver_slow.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

!/usr/bin/env python3 Hokan / Flagyard 7 weighted-scalar samples + 1 prime-Kronecker sample. Automatically reconnects until the five weighted degrees are distinct and the one-equation CVP recovers all five monomials. x0..x5 = t^2, x6..x10 = t  => s = 2*sum(e0..e5)+sum(e6..e10), 0<=s<=22

## Concept

!/usr/bin/env python3 Hokan / Flagyard 7 weighted-scalar samples + 1 prime-Kronecker sample. Automatically reconnects until the five weighted degrees are distinct and the one-equation CVP recovers all five monomials. x0..x5 = t^2, x6..x10 = t  => s = 2*sum(e0..e5)+sum(e6..e10), 0<=s<=22

## Objective

Use the documented hokan solver slow script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- hokan solver slow
- crypto
- Python

## Tools

python, radare2, sage

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 Hokan / Flagyard 7 weighted-scalar samples + 1 prime-Kronecker sample. Automatically reconnects until the five weighted degrees are distinct and the one-equation CVP recovers all five monomials. x0..x5 = t^2, x6..x10 = t  => s = 2*sum(e0..e5)+sum(e6..e10), 0<=s<=22

**Expected:** The script's inputs and assumptions match the target.

### exploitation: hokan solver slow

Run the documented hokan solver slow script with challenge-specific values.

```python
#!/usr/bin/env python3
import argparse
import itertools
import math
import re
import socket
import time
from fractions import Fraction

# Hokan / Flagyard
# 7 weighted-scalar samples + 1 prime-Kronecker sample.
# Automatically reconnects until the five weighted degrees are distinct
# and the one-equation CVP recovers all five monomials.

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
# x0..x5 = t^2, x6..x10 = t  => s = 2*sum(e0..e5)+sum(e6..e10), 0= n:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def solve_square_mod(A, b, p):
    n = len(A)
    M = [[x % p for x in row] + [b[i] % p] for i, row in enumerate(A)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] % p), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, p)
        M[col] = [(x * inv) % p for x in M[col]]
        for r in range(n):
            if r == col:
                continue
            q = M[r][col] % p
            if q:
                M[r] = [(M[r][j] - q * M[col][j]) % p for j in range(n + 1)]
    return [M[i][-1] for i in range(n)]

def recover_degrees_modulus_coeffs(ys, degree_table, hcap=250000):
    """Return (weighted_degrees, p, coefficients) or None."""
    mx = max(ys)
    hits = []
    for S, wa, wb in degree_table:
        r1 = sum(a * y for a, y in zip(wa, ys))
        r2 = sum(a * y for a, y in zip(wb, ys))
        g = math.gcd(abs(r1), abs(r2))
        if g == 0 or g  1:
                    return None
    return hits[0] if len(hits) == 1 else None

# ---------- exact small-dimensional LLL / Babai ----------

def nearest_fraction(x):
    n, d = x.numerator, x.denominator
    if n >= 0:
        return (2 * n + d) // (2 * d)
    return -((2 * (-n) + d) // (2 * d))

def gram_schmidt(B):
    n, m = len(B), len(B[0])
    Bs = [[Fraction(0) for _ in range(m)] for __ in range(n)]
    mu = [[Fraction(0) for _ in range(n)] for __ in range(n)]
    norm = [Fraction(0) for _ in range(n)]
    for i in range(n):
        v = [Fraction(x) for x in B[i]]
        for j in range(i):
            if norm[j] == 0:
                continue
            mu[i][j] = sum(Fraction(B[i][k]) * Bs[j][k] for k in range(m)) / norm[j]
            for k in range(m):
                v[k] -= mu[i][j] * Bs[j][k]
        Bs[i] = v
        norm[i] = sum(x * x for x in v)
    return Bs, mu, norm

def lll_reduce(B, delta=Fraction(3, 4)):
    B = [list(map(int, row)) for row in B]
    n = len(B)
    k = 1
    Bs, mu, norm = gram_schmidt(B)
    while k = (delta - mu[k][k - 1] ** 2) * norm[k - 1]:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            Bs, mu, norm = gram_schmidt(B)
            k = max(k - 1, 1)
    return B

def babai(B, target):
    R = lll_reduce(B)
    Bs, mu, norm = gram_schmidt(R)
    y = [Fraction(x) for x in target]
    coeff = [0] * len(R)
    for i in range(len(R) - 1, -1, -1):
        ci = sum(y[k] * Bs[i][k] for k in range(len(target))) / norm[i]
        q = nearest_fraction(ci)
        coeff[i] = q
        y = [y[k] - q * R[i][k] for k in range(len(target))]
    vec = [sum(coeff[i] * R[i][k] for i in range(len(R))) for k in range(len(target))]
    return vec, R, coeff

def weighted_degree(exps):
    return sum(a * e for a, e in zip(WDEG, exps))

def decode_root(m, expected_s):
    if m  11:
        return None
    if weighted_degree(exps) != expected_s:
        return None
    return tuple(exps)

def recover_monomials(S, C, p, yprime, radius=4):
    # L = {(k*p + sum c_i*m_i, m_1,...,m_5)}.
    # Target (yprime,0,...,0); the true difference is only ~55-bit roots,
    # while p is ~256 bits.
    B = [[p] + [0] * 5]
    for j, c in enumerate(C):
        row = [c] + [0] * 5
        row[1 + j] = 1
        B.append(row)

    vec, R, bc = babai(B, [yprime] + [0] * 5)

    def check(v):
        if v[0] != yprime:
            return None
        roots = v[1:]
        exps = []
        for j, s in enumerate(S):
            e = decode_root(roots[j], s)
            if e is None:
                return None
            exps.append(e)
        if len(set(exps)) != 5:
            return None
        if sum(C[j] * roots[j] for j in range(5)) % p != yprime:
            return None
        return roots, exps

    ans = check(vec)
    if ans:
        return ans

    # Babai can miss by a few reduced-basis coefficients. Search a small
    # neighborhood but solve one offset from the exact first-coordinate condition.
    n = 6
    solve_idx = max(range(n), key=lambda i: abs(R[i][0]))
    others = [i for i in range(n) if i != solve_idx]
    vals = range(-radius, radius + 1)
    base0 = vec[0]
    a = R[solve_idx][0]

    for offs in itertools.product(vals, repeat=5):
        d0 = sum(o * R[i][0] for i, o in zip(others, offs))
        rem = yprime - (base0 + d0)
        if a == 0:
            if rem:
                continue
            os = 0
        else:
            if rem % a:
                continue
            os = rem // a
            if os  radius:
                continue
        delta = dict(zip(others, offs))
        delta[solve_idx] = os
        v = [
            vec[k] + sum(delta[i] * R[i][k] for i in range(n))
            for k in range(6)
        ]
        ans = check(v)
        if ans:
            return ans
    return None

def monomial_to_str(exps):
    pieces = []
    for i, e in enumerate(exps):
        if e == 0:
            continue
        if e == 1:
            pieces.append(f"x{i}")
        else:
            pieces.append(f"x{i}^{e}")
    return "*".join(pieces)

def grevlex_key(exps):
    # Sage's default multivariate order is degrevlex with x0 > x1 > ... > x10.
    return (sum(exps),) + tuple(-e for e in reversed(exps))

def polynomial_string(C, exps):
    terms = [(int(c), tuple(e)) for c, e in zip(C, exps) if c != 0]
    terms.sort(key=lambda ce: grevlex_key(ce[1]), reverse=True)
    out = []
    for c, e in terms:
        m = monomial_to_str(e)
        if not m:
            out.append(str(c))
        elif c == 1:
            out.append(m)
        else:
            out.append(f"{c}*{m}")
    return " + ".join(out) if out else "0"

# ---------- network ----------

def recv_until(sock, marker=b"> ", timeout=90.0):
    sock.settimeout(timeout)
    data = bytearray()
    while marker not in data:
        chunk = sock.recv(4096)
        if not chunk:
            break
        data += chunk
        if len(data) > 1_000_000:
            break
    return bytes(data)

def send_query(sock, vec):
    sock.sendall((",".join(map(str, vec)) + "\n").encode())
    blob = recv_until(sock, timeout=NET_TIMEOUT)
    nums = re.findall(rb"(?m)^\s*(\d+)\s*$", blob.replace(b"> ", b""))
    if not nums:
        # fallback: take last decimal token
        nums = re.findall(rb"\d+", blob)
    if not nums:
        raise RuntimeError(f"could not parse oracle output: {blob!r}")
    return int(nums[-1])

def connect(host, port):
    # Flagyard instances can take a while before printing the first prompt.
    # Keep the TCP connect timeout separate from the application-response timeout.
    s = socket.create_connection((host, port), timeout=20.0)
    recv_until(s, timeout=NET_TIMEOUT)  # initial > 
    return s

def solve_remote(host, port, max_attempts, degree_table, radius):
    for attempt in range(1, max_attempts + 1):
        s = None
        try:
            print(f"[*] attempt {attempt}: connecting")
            s = connect(host, port)

            ys = []
            for t in range(1, 8):
                vec = [t * t] * 6 + [t] * 5
                print(f"    [>] query {t}/8 (waiting up to {NET_TIMEOUT:g}s)", flush=True)
                y = send_query(s, vec)
                print(f"        y{t} = {y}", flush=True)
                ys.append(y)
            print("    7 scalar samples collected")

            rec = recover_degrees_modulus_coeffs(ys, degree_table)
            if rec is None:
                print("    [-] weighted-degree collision/unfavorable session; reconnecting")
                s.close()
                continue

            S, p, C = rec
            print(f"    [+] p = {p}")
            print(f"    [+] weighted degrees = {S}")

            # Eighth and final oracle query: prime-factor encoding of all 11 exponents.
            print(f"    [>] query 8/8 (prime encoding; waiting up to {NET_TIMEOUT:g}s)", flush=True)
            yprime = send_query(s, PRIMES)
            print(f"    [+] prime sample = {yprime}")

            mono = recover_monomials(S, C, p, yprime, radius=radius)
            if mono is None:
                print("    [-] CVP did not recover clean monomials; reconnecting")
                s.close()
                continue

            roots, exps = mono
            print("    [+] recovered exponent vectors:")
            for c, ss, e, m in zip(C, S, exps, roots):
                print(f"        s={ss:2d}  c={c}  exps={e}  root={m}")

            poly = polynomial_string(C, exps)
            print(f"[+] reconstructed f:\n{poly}")

            # We are now sitting at the ninth/final prompt.
            s.sendall((poly + "\n").encode())
            s.settimeout(NET_TIMEOUT)
            chunks = []
            while True:
                try:
                    b = s.recv(4096)
                except socket.timeout:
                    break
                if not b:
                    break
                chunks.append(b)
            resp = b"".join(chunks)
            print(resp.decode(errors="replace"))
            m = FLAG_RE.search(resp)
            if m:
                print(f"\n[FLAG] {m.group().decode()}")
                return 0

            print("[-] reconstructed string was not accepted; retrying a fresh session")
            s.close()
        except (OSError, RuntimeError, ValueError, ZeroDivisionError) as e:
            print(f"    [!] {type(e).__name__}: {e}; retrying")
            try:
                if s:
                    s.close()
            except Exception:
                pass
            time.sleep(0.15)

    print("[-] max attempts reached without a flag")
    return 1

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("host", nargs="?", default="tcp.flagyard.com")
    ap.add_argument("port", nargs="?", type=int, default=16502)
    ap.add_argument("--attempts", type=int, default=100)
    ap.add_argument("--radius", type=int, default=4, help="Babai-neighborhood radius")
    ap.add_argument("--timeout", type=float, default=90.0, help="seconds to wait for each server prompt/response")
    args = ap.parse_args()
    global NET_TIMEOUT
    NET_TIMEOUT = args.timeout

    print("[*] precomputing 33,649 five-support recurrence candidates (0..22) ...")
    t0 = time.time()
    degree_table = build_degree_table()
    print(f"[*] precompute done in {time.time()-t0:.2f}s")
    raise SystemExit(solve_remote(args.host, args.port, args.attempts, degree_table, args.radius))

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `crypto/hokan/hokan_solver_slow.py`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/crypto/hokan/hokan_solver_slow.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
