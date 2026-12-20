# Baby RSA (crypto, 74p, 137 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B05DFEE026BE11D`
> Repository: p4-team/ctf
> Original path: 2019-03-23-0ctf-quals/crypto_babyrsa/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-03-23-0ctf-quals/crypto_babyrsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2019 03 23 0 CTF Quals
**Difficulty:** 

## Description

Public 2019 03 23 0 ctf quals write-up for Baby RSA (crypto, 74p, 137 solved).

## Concept

Public 2019 03 23 0 ctf quals write-up for Baby RSA (crypto, 74p, 137 solved).

## Objective

Reproduce the documented solution for Baby RSA (crypto, 74p, 137 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
R. = GF(2^2049)

def encrypt(m):
    global n
    assert len(m) <= 256
    m_int = Integer(m.encode('hex'), 16)
    m_poly = P(R.fetch_int(m_int))
    c_poly = pow(m_poly, e, n)
    c_int = R(c_poly).integer_representation()
    c = format(c_int, '0256x').decode('hex')
    return c
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def decrypt(m, d):
    m_int = Integer(m.encode('hex'), 16)
    m_poly = P(R.fetch_int(m_int))
    c_poly = pow(m_poly, d, n)
    c_int = R(c_poly).integer_representation()
    c = format(c_int, '0256x').decode('hex')
    return c

if __name__ == '__main__':
    p,q = n.factor()
    p,q = p[0],q[0]
    s = (2^p.degree()-1)*(2^q.degree()-1)
    d = inverse_mod(e,s)
    with open('flag.enc', 'rb') as f:
        ctext = f.read()
        print(decrypt(ctext,d))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-03-23-0ctf-quals/crypto_babyrsa/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-03-23-0ctf-quals/crypto_babyrsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
