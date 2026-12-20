# Crypto (crypto, 136p, 12 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6AF16A2CEE0D08A`
> Repository: p4-team/ctf
> Original path: 2019-11-07-defcamp-finals/crypto/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-07-defcamp-finals/crypto/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2019 11 07 Defcamp Finals
**Difficulty:** 

## Description

Public 2019 11 07 defcamp finals write-up for Crypto (crypto, 136p, 12 solved).

## Concept

Public 2019 11 07 defcamp finals write-up for Crypto (crypto, 136p, 12 solved).

## Objective

Reproduce the documented solution for Crypto (crypto, 136p, 12 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
a, b, c = (int(key[i:i + 8], 16) for i in range(0, len(key), 8))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def encryptx(data, key):
    encrypted = []
    a, b, c = key
    for d in data:
        keystream = (b & 0xff) ^ (c & 0xff)
        d = (d - (a & 0xff)) ^ keystream
        d = d & 0xff
        encrypted.append(d)
        a = rotr(a)
        b = rotl(b)
        c = rotl(c)
        # print(a, b, c)
    return encrypted
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def decrypt(ct):
    key = tuple([BitVec('k%d' % i, 64) for i in range(3)])
    flag = [BitVec('x%d' % i, 64) for i in range(len(ct) / 2)]
    s = Solver()
    for x in flag:
        s.add(x > 0, x  32))
    result = encryptx(flag, key)
    for i, x in enumerate(ct.decode("hex")):
        s.add(result[i] == ord(x))
    for i, c in enumerate("Congrats! Flag is: "):
        s.add(flag[i] == ord(c))
    s.check()
    model = s.model()
    solution = [model[x].as_long() for x in flag]
    print("".join(map(chr, solution)))
    return "".join(map(chr, [model[x].as_long() for x in flag]))
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
ct = 'a22d0fb9f707b153ab68472082d1f3e977a23f3dc0de469388ec3a56131943eba1873071f7fc01b5fc31b5335056286f5d7634735f35776a74'
    h = ct[:40]
    flag = "Congrats! Flag is: <REDACTED_FLAG>"
                digest = hashlib.sha1(data).hexdigest()
                if digest == h:
                    print(data)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-11-07-defcamp-finals/crypto/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-07-defcamp-finals/crypto/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
