# True zero (RE, 477p, 2 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8B888D59E1F54E0A`
> Repository: p4-team/ctf
> Original path: 2019-11-16-asis-finals/true_zero/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-16-asis-finals/true_zero/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2019 11 16 Asis Finals
**Difficulty:** 

## Description

Public 2019 11 16 asis finals write-up for True zero (RE, 477p, 2 solved).

## Concept

Public 2019 11 16 asis finals write-up for True zero (RE, 477p, 2 solved).

## Objective

Reproduce the documented solution for True zero (RE, 477p, 2 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def encrypt(flag, key, rounds_number):
    for i in range(rounds_number):
        flag = xor(flag, key)
        flagbin = "".join("{:08b}".format(ord(c)) for c in flag)
        flag = "\x01" + xor(flagbin[1:], flagbin[:-1])
        flag = xor(flag, "0" * len(flag))
        flag = "".join(chr(int(flag[i:i + 8], 2)) for i in range(0, len(flag), 8))
    return flag
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def sanity2():
    flag = os.urandom(512)
    key = os.urandom(16)
    while len(key) < len(flag):
        key += key
    flag_stream = encrypt(flag, '\0' * 512)
    zero_stream = encrypt('\0' * 512, '\0' * 512)
    keystream = encrypt('\0' * 512, key)
    enc_flag = encrypt(flag, key)
    assert xor(xor(flag_stream, zero_stream), keystream) == enc_flag
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def encrypt_fast(flag, flag_len, rounds_number):
    flagi = bytes_to_long(flag)
    for i in range(rounds_number):
        flagi = flagi ^ (flagi >> 1)
    one = (1  1:
                print(results)
                break
            known = known + chr(results[0])
            known = known[1:]
            flag_s = flag_s[1:]
            full_result += chr(results[0])
            if condition(full_result):
                print('match for', round_number)
                break

if __name__ == '__main__':
    freeze_support()
    solve(range(1,1338), lambda x: "tRNS" in x, 64)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-11-16-asis-finals/true_zero/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-16-asis-finals/true_zero/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
