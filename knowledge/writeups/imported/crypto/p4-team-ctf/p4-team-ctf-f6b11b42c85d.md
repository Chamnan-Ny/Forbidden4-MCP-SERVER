# hiecss (Crypto 150)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3107218AFC03FDA`
> Repository: p4-team/ctf
> Original path: 2016-10-01-tum/hiecss_crypto_150/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-10-01-tum/hiecss_crypto_150/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** 2016 10 01 Tum
**Difficulty:** 

## Description

Public 2016 10 01 tum write-up for hiecss (Crypto 150).

## Concept

Public 2016 10 01 tum write-up for hiecss (Crypto 150).

## Objective

Reproduce the documented solution for hiecss (Crypto 150) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, gmpy2, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
e = 65537
order = 'Give me the flag. This is an order!'

def decode(bs):
    if len(bs) = q:
        print('\x1b[31mbad signature\x1b[0m')
        return None
    S = s, sqrt(pow(s, 3, q) + a * s + b, q)
    if S[1] is None:
        print('\x1b[31mbad signature:\x1b[0m {:#x}'.format(S[0]))
        return None
    h = int(SHA256.new(m.encode()).hexdigest(), 16)
    if mul(q, a, b, e, S)[0] == h:
        return m
    else:
        print('\x1b[31mbad signature:\x1b[0m ({:#x}, {:#x})'.format(*S))

if __name__ == '__main__':

    q, a, b = map(int, open('curve.txt').read().strip().split())

    for _ in range(1337):
        m = decode(input())
        if m is not None and m.strip() == order:
            print(open('flag.txt').read().strip())
            break
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def form_payload_from_number(q):
    payload = hex(q)[2:]
    if "L" in payload:
        payload = payload[:-1]
    payload = ('0' * (64 - len(payload))) + payload
    return payload

def get_q(s, msg):
    max_q = 2 ** 256 - 1
    min_q = 0
    q = 0
    while True:
        q = (max_q - min_q) / 2 + min_q
        print(hex(q), max_q, min_q)
        payload = form_payload_from_number(q)
        s.sendall(payload + msg + "\n")
        result = s.recv(9999)
        if len(result) == 23:  # our q too big
            max_q = q
        else:  # our q was too small
            min_q = q
        print(result)
        if max_q == q or min_q == q:
            print("Found q", q)
            break
    return q
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
b = pow(0x18aae6ca595e2b030870f49d1aa143f4b46864eceab492f6f5a0f0efc9c90e51, 2, q)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
a = (((pow(0x20d599b9106e16f43d0c0a54e78517f5834bf15ef0206a5ce37080e4cad4f359, 2, q) - b - 8) % q) / 2)
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
E = EllipticCurve(GF(q),[a,b])
E.cardinality()

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
def compute_point(a, b, q, field_order, msg):
    e = 65537
    hx = int(hashlib.sha256(msg.encode()).hexdigest(), 16)
    hy = sqrt(pow(hx, 3, q) + a * hx + b, q)
    e_inv = gmpy2.invert(e, field_order)
    S = mul(q, a, b, e_inv, (hx, hy))
    check = mul(q, a, b, e, S)
    assert check[0] == hx
    return S[0]
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-10-01-tum/hiecss_crypto_150/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-10-01-tum/hiecss_crypto_150/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
