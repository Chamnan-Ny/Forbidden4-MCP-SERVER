# Crawling Code Creature (re/for)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9E16500585621091`
> Repository: p4-team/ctf
> Original path: 2018-06-16-midnightsun-finals/crawling_for/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-16-midnightsun-finals/crawling_for/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2018 06 16 Midnightsun Finals
**Difficulty:** 

## Description

Public 2018 06 16 midnightsun finals write-up for Crawling Code Creature (re/for).

## Concept

Public 2018 06 16 midnightsun finals write-up for Crawling Code Creature (re/for).

## Objective

Reproduce the documented solution for Crawling Code Creature (re/for) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, gdb, strings, file, radare2, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
r1 = requests.get('http://localhost:5000/message')

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
r2 = requests.get('http://localhost:5000/key')
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
from Crypto.Cipher import AES

def main():
    key = 'f0623892bc68e01d3206407fa3a84a2bf0d68d57dc3b97a31b1952a8227348a9'.decode("hex")
    msg = 'f8fa35b181005f76b9eb1f867dd85ea35d4049db6e24cc92b15bbc2abed1d7b0afc8238afd7a2f7384e4becff92ce9fc'.decode("hex")
    encrypt = AES.new(key, AES.MODE_ECB, '\0' * 16)
    decrypted = encrypt.decrypt(msg)
    print(decrypted)

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-06-16-midnightsun-finals/crawling_for/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-16-midnightsun-finals/crawling_for/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
