# Baby Pinhole (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-371EA8C2F1FA7B0D`
> Repository: p4-team/ctf
> Original path: 2017-09-02-tokyo/crypto_pinhole/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-02-tokyo/crypto_pinhole/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2017 09 02 Tokyo
**Difficulty:** 

## Description

Public 2017 09 02 tokyo write-up for Baby Pinhole (crypto).

## Concept

Public 2017 09 02 tokyo write-up for Baby Pinhole (crypto).

## Objective

Reproduce the documented solution for Baby Pinhole (crypto) and recover the flag.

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
cbits = size(n2)
mbits = size(n)
b = mbits//2

def run(fin, fout):
    alarm(1200)
    try:
        while True:
            line = fin.readline()[:4+cbits//4]
            ciphertext = int(line, 16) # Note: input is HEX
            m = decrypt(ciphertext, sk1, sk2, n, n2)
            fout.write(str((m >> b) & 1) + "\n")
            fout.flush()
    except:
        pass
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def recover_low_bits(oracle, n, n2, g, ct):
    print('cracking low bits')
    mbits = size(n)
    bits_to_recover = mbits // 2
    result_bits = []
    initial_state = oracle.get_lsb(ct)
    for i in range(bits_to_recover):
        filling = ['0' if known_bit == '1' else '1' for known_bit in result_bits]
        add = int("".join(filling + ['1']), 2) << (bits_to_recover - i - 1)
        payload = (ct * encrypt(add, g, n, n2)) % n2
        lsb = oracle.get_lsb(payload)
        if lsb != initial_state:
            result_bits.append('1')
        else:
            result_bits.append('0')
    result = "".join(result_bits)
    return result
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def recover_high_bits(low, oracle, n, n2, g, ct):
    print('cracking high bits')
    mbits = size(n)
    b = mbits // 2
    result_bits = []
    subtractor = n - low
    sub = encrypt(subtractor, g, n, n2)
    ct_sub = (ct * sub) % n2
    for i in range(b):
        divisor = inverse(2 ** i, n)
        payload = pow(ct_sub, divisor, n2)
        lsb = oracle.get_lsb(payload)
        result_bits.append(str(lsb))
    return "".join(result_bits[::-1])
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-09-02-tokyo/crypto_pinhole/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-02-tokyo/crypto_pinhole/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
