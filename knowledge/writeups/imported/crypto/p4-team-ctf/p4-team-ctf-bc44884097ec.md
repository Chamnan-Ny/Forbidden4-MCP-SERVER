# Vigenere (crypto 100)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-350D2F85E44EF938`
> Repository: p4-team/ctf
> Original path: 2016-12-10-seccon-2016-quals/vigenere/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-10-seccon-2016-quals/vigenere/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** 2016 12 10 Seccon 2016 Quals
**Difficulty:** 

## Description

Public 2016 12 10 seccon 2016 quals write-up for Vigenere (crypto 100).

## Concept

Public 2016 12 10 seccon 2016 quals write-up for Vigenere (crypto 100).

## Objective

Reproduce the documented solution for Vigenere (crypto 100) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
LMIG}RPEDOEEWKJIQIWKJWMNDTSR}TFVUFWYOCBAJBQ

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
ABCDEFGHIJKLMNOPQRSTUVWXYZ{}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def get_key_prefix(alphabet, ct, known_pt):
    result = ""
    for i in range(len(known_pt)):
        plain = known_pt[i]
        cipher = ct[i]
        key = alphabet[alphabet.index(cipher) - alphabet.index(plain)]
        result += key
    return result
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def decode(alphabet, ct, key):
    result = ""
    for i in range(len(ct)):
        c = ct[i]
        k = key[i % len(key)]
        if k != "?":
            p = alphabet[alphabet.index(c) - alphabet.index(k)]
        else:
            p = "?"
        result += p
    return result

def worker(data):
    c, alphabet, ct, key = data
    key += c
    for suffix in itertools.product(alphabet, repeat=4):
        new_key = key + "".join(suffix)
        pt = decode(alphabet, ct, new_key)
        if hashlib.md5(pt).hexdigest() == "f528a6ab914c1ecf856a1d93103948fe":
            print(pt)
            return pt

def main():
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ{}"
    ct = "LMIG}RPEDOEEWKJIQIWKJWMNDTSR}TFVUFWYOCBAJBQ"
    key_prefix = get_key_prefix(alphabet, ct, "SECCON{")
    print('key prefix ', key_prefix)
    print(brute(worker, [(c, alphabet, ct, key_prefix) for c in alphabet]))

if __name__ == '__main__':
    freeze_support()
    main()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
LMIG}RPEDOEEWKJIQIWKJWMNDTSR}TFVUFWYOCBAJBQ

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
ABCDEFGHIJKLMNOPQRSTUVWXYZ{}

## Source

- Repository: `p4-team/ctf`
- Path: `2016-12-10-seccon-2016-quals/vigenere/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-10-seccon-2016-quals/vigenere/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
