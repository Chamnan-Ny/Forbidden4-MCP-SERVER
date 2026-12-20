# Chinese Satellite (crypto 200)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-05EC8A72A7E8EFD5`
> Repository: p4-team/ctf
> Original path: 2017-08-25-hackit/crypto200/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/crypto200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2017 08 25 Hackit
**Difficulty:** 

## Description

PL This task was very strange. The author clearily didn't understand quantum key exchange at all, and in this particular case knowing how this should work was making the task harder to solve... In the task we get some intercepted quantum transfers sat->ground, ground->sat, sat->ground and a ciphertext in public channel: 269118188444e7af980a245aedce5fb2811b560ccfc5db8e41f102a23f8d595ffde84cb1b3f7af8efd7a919bd2a7e6d3 In general quantum key exchange is quite simple: 1. Alice sends set of random bits encoded in one of two bases (let's call them X and Y) 2. Bob receives the qbits and randomly selects which base to use to measure value (since he can't know which base Alice used for each of qbits).

## Concept

PL This task was very strange. The author clearily didn't understand quantum key exchange at all, and in this particular case knowing how this should work was making the task harder to solve... In the task we get some intercepted quantum transfers sat->ground, ground->sat, sat->ground and a ciphertext in public channel: 269118188444e7af980a245aedce5fb2811b560ccfc5db8e41f102a23f8d595ffde84cb1b3f7af8efd7a919bd2a7e6d3 In general quantum key exchange is quite simple: 1. Alice sends set of random bits encoded in one of two bases (let's call them X and Y) 2. Bob receives the qbits and randomly selects which base to use to measure value (since he can't know which base Alice used for each of qbits).

## Objective

Reproduce the documented solution for Chinese Satellite (crypto 200) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- PL version

## Tools

python

## Phases

### analysis: ENG

PL This task was very strange. The author clearily didn't understand quantum key exchange at all, and in this particular case knowing how this should work was making the task harder to solve... In the task we get some intercepted quantum transfers sat->ground, ground->sat, sat->ground and a ciphertext in public channel: 269118188444e7af980a245aedce5fb2811b560ccfc5db8e41f102a23f8d595ffde84cb1b3f7af8efd7a919bd2a7e6d3 In general quantum key exchange is quite simple: 1. Alice sends set of random bit

```python
def get_agreed_bytes(data_sent, bases_measured, bases_correct, v1, v2):
    agreed_bits = []
    for i in range(len(bases_correct)):
        if bases_correct[i] == 'v':
            if bases_measured[i] == '+':
                if data_sent[i] == '-':
                    agreed_bits.append(v1)
                else:
                    agreed_bits.append(abs(v1 - 1))
            else:
                if data_sent[i] == '/':
                    agreed_bits.append(v2)
                else:
                    agreed_bits.append((abs(v2 - 1)))
    return hex(int("".join([str(c) for c in agreed_bits]), 2))[2:-1]
```

### analysis: PL version

To było dość dziwne zadanie. Autor ewidentnie nie rozumie o co chodzi w kwantowej wymianie klucza i paradoksalnie w tym zadaniu znajomość tego zagadnienia tylko utrudniała rozwiązanie zadania... W zadaniu dostajemy kilka przechwyconych kwantowych transmisji sat->ground, ground->sat, sat->ground i szyfrogram w publicznym kanale: 269118188444e7af980a245aedce5fb2811b560ccfc5db8e41f102a23f8d595ffde84cb1b3f7af8efd7a919bd2a7e6d3 Generalnie kwantowa wymiana klucza jest dość prosta: 1. Alice wysyła do B

```python
def get_agreed_bytes(data_sent, bases_measured, bases_correct, v1, v2):
    agreed_bits = []
    for i in range(len(bases_correct)):
        if bases_correct[i] == 'v':
            if bases_measured[i] == '+':
                if data_sent[i] == '-':
                    agreed_bits.append(v1)
                else:
                    agreed_bits.append(abs(v1 - 1))
            else:
                if data_sent[i] == '/':
                    agreed_bits.append(v2)
                else:
                    agreed_bits.append((abs(v2 - 1)))
    return hex(int("".join([str(c) for c in agreed_bits]), 2))[2:-1]
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-08-25-hackit/crypto200/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/crypto200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
