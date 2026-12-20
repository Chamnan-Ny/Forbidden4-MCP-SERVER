# nobus-101

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-98EBEA1C12BC141F`
> Repository: p4-team/ctf
> Original path: 2022-01-29-insomnihack/nobus-101/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2022-01-29-insomnihack/nobus-101/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** 2022 01 29 Insomnihack
**Difficulty:** 

## Description

Public 2022 01 29 insomnihack write-up for nobus-101.

## Concept

Public 2022 01 29 insomnihack write-up for nobus-101.

## Objective

Reproduce the documented solution for nobus-101 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
MAGIC = 0x132867e88e82431dc40ba24e11bf3ec7ffb18764a3b4df1f5957fd5f37d8be40

def gen_backdoor():
    P = P256.G
    e = MAGIC
    d = mod_inv(e, P256.q)
    Q = e * P
    return P, Q, d
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def recover_s(bits0, bits1, Q, d):
    for high_bits in range(2**16):
        guess = (high_bits << (8 * 30)) | bits0
        on_curve, y = find_point_on_p256(guess)

        if on_curve:
            # use the backdoor to guess the next 30 bytes
            point = Point(guess, y, curve=P256)
            s = (d * point).x
            r = (s * Q).x & (2**(8 * 30) - 1)

            if r == bits1:
                return s

def main():
    P, Q, d = gen_backdoor()
    data = requests.get("http://nobus101.insomnihack.ch:13337/prng").text
    bits0, bits1, *rest = data.split()
    bits0 = int(bits0, 16)
    bits1 = int(bits1, 16)

    s = recover_s(bits0, bits1, Q, d)
    curve = DualEC(s, P, Q)
    prediction = hex(curve.genbits())[2:].rjust(60, '0')
    text = requests.post("http://nobus101.insomnihack.ch:13337/flag", data=prediction.encode())

    print(text.text)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `p4-team/ctf`
- Path: `2022-01-29-insomnihack/nobus-101/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2022-01-29-insomnihack/nobus-101/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
