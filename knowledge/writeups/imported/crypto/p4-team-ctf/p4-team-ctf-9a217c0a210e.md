# crypto 50

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79BD28C94031E946`
> Repository: p4-team/ctf
> Original path: 2016-02-20-internetwache/crypto_50/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/crypto_50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** 2016 02 20 Internetwache
**Difficulty:** 

## Description

Did the East German Secret Police see a Pirat on the sky? Help me find out! Hint: We had 9 planets from 1930–2006... Hint2: Each planet has a number. (There's a table on a well-known website). After that you might be interested in ciphers used by the secret police. attachment ENG PL This task was a bit of a guessing game, but still quite fun. The harder part was to start with the task. It turned out that we had to change unicode planet symbols in the input file to planet numbers. Which gave us: 82928 99283 92928 98983 89899 28983 89898 98983 89929 28392 83928 38989 92898 39292 83898 98992 83898 98983 89898 98392 89928 98392 89899 28389 89929 29283 89899 28392 92898 38992 83928 99292 83898 98

## Concept

Did the East German Secret Police see a Pirat on the sky? Help me find out! Hint: We had 9 planets from 1930–2006... Hint2: Each planet has a number. (There's a table on a well-known website). After that you might be interested in ciphers used by the secret police. attachment ENG PL This task was a bit of a guessing game, but still quite fun. The harder part was to start with the task. It turned out that we had to change unicode planet symbols in the input file to planet numbers. Which gave us: 82928 99283 92928 98983 89899 28983 89898 98983 89929 28392 83928 38989 92898 39292 83898 98992 83898 98983 89898 98392 89928 98392 89899 28389 89929 29283 89899 28392 92898 38992 83928 99292 83898 98

## Objective

Reproduce the documented solution for crypto 50 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Crypto-Pirat (Crypto, 50p)
- Crypto-Pirat (Crypto, 50p) (command 2)
- Crypto-Pirat (Crypto, 50p) (command 3)

## Tools

python, file

## Phases

### analysis: Crypto-Pirat (Crypto, 50p)

Did the East German Secret Police see a Pirat on the sky? Help me find out! Hint: We had 9 planets from 1930–2006... Hint2: Each planet has a number. (There's a table on a well-known website). After that you might be interested in ciphers used by the secret police. attachment ENG PL This task was a bit of a guessing game, but still quite fun. The harder part was to start with the task. It turned out that we had to change unicode planet symbols in the input file to planet numbers. Which gave us:

```python
with open("ciphertext.txt", "rb") as file:
    data = file.read()

chars = {
    0x2295: "3",
    0x2640: "2",
    0x2646: "8",
    0x2647: "9",
}

result = "".join([chars.get(ord(c), c) for c in data.decode("utf8")])
```

### analysis: Crypto-Pirat (Crypto, 50p) (command 2)

Did the East German Secret Police see a Pirat on the sky? Help me find out! Hint: We had 9 planets from 1930–2006... Hint2: Each planet has a number. (There's a table on a well-known website). After that you might be interested in ciphers used by the secret police. attachment ENG PL This task was a bit of a guessing game, but still quite fun. The harder part was to start with the task. It turned out that we had to change unicode planet symbols in the input file to planet numbers. Which gave us:

```python
result = result.replace(" ", "")
result = "".join(result[i:i + 2] for i in range(0, len(result), 2))
result = result.replace("82", "")
result = result.replace("83", " ")
result = result.replace("89", ".")
result = result.replace("92", "-")
```

### analysis: Crypto-Pirat (Crypto, 50p) (command 3)

Did the East German Secret Police see a Pirat on the sky? Help me find out! Hint: We had 9 planets from 1930–2006... Hint2: Each planet has a number. (There's a table on a well-known website). After that you might be interested in ciphers used by the secret police. attachment ENG PL This task was a bit of a guessing game, but still quite fun. The harder part was to start with the task. It turned out that we had to change unicode planet symbols in the input file to planet numbers. Which gave us:

```python
with open("ciphertext.txt", "rb") as file:
    data = file.read()

chars = {
    0x2295: "3",
    0x2640: "2",
    0x2646: "8",
    0x2647: "9",
}

result = "".join([chars.get(ord(c), c) for c in data.decode("utf8")])
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-20-internetwache/crypto_50/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/crypto_50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
