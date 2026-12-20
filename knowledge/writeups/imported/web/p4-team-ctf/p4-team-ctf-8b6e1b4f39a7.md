# Lucky (web, 304p, 5 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-58D18949B5333831`
> Repository: p4-team/ctf
> Original path: 2019-11-07-defcamp-finals/lucky/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-07-defcamp-finals/lucky/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2019 11 07 Defcamp Finals
**Difficulty:** 

## Description

Public 2019 11 07 defcamp finals write-up for Lucky (web, 304p, 5 solved).

## Concept

Public 2019 11 07 defcamp finals write-up for Lucky (web, 304p, 5 solved).

## Objective

Reproduce the documented solution for Lucky (web, 304p, 5 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

netcat, python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
from crypto_commons.netcat.netcat_commons import nc

known = set()
bits = []
while True:
    s = nc("{target_ip}", 8889)
    s.sendall("GET /404.php HTTP/1.0\r\nHost: aaa\r\n\r\n")
    x = s.recv(9999)
    if "500" in x:
        bits = []
        continue
    else:
        print(bits)
    print(x)
    if x not in known:
        known.add(x)
        if "1.0" in x:
            bits.append(0)
        else:
            bits.append(1)
    s.close()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
offset = 0
real_bits = []
counter = 0
prev = bits[0]
for bit in bits:
    if bit != prev:
        if counter % 3 == 1:
            counter -= 1
        elif counter % 3 == 2:
            counter += 1
        for _ in range(counter / 3):
            real_bits.append(prev)
        counter = 1
    else:
        counter += 1
    prev = bit
print(real_bits)

chunks = chunk_with_remainder(real_bits[offset:], 8)
res = ""
for chunk in chunks:
    c = chr(int("".join(map(str, chunk)), 2))
    if c in string.lowercase or c in string.digits or c in "<REDACTED_FLAG>":
        res += c
    else:
        res += 'X'
print(res)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
<REDACTED_FLAG>
                                       a90d80afbf98643f8bf
             447e4df83l              d8a90d80afbf9864
              47e4df83e7543f   
                        543fa86a26c14d8a9
                               a26c14d8a90d
                            a86a26c14d8a90

## Source

- Repository: `p4-team/ctf`
- Path: `2019-11-07-defcamp-finals/lucky/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-07-defcamp-finals/lucky/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
