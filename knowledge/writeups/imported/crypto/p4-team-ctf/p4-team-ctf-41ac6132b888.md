# Enigma (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E7B3A9AAC15C32B`
> Repository: p4-team/ctf
> Original path: 2017-02-04-bitsctf/enigma/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-02-04-bitsctf/enigma/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2017 02 04 Bitsctf
**Difficulty:** 

## Description

Public 2017 02 04 bitsctf write-up for Enigma (crypto).

## Concept

Public 2017 02 04 bitsctf write-up for Enigma (crypto).

## Objective

Reproduce the documented solution for Enigma (crypto) and recover the flag.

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

**Expected:** Its World War II and Germans have been using Enigma to encrypt their messages. Our analysts have figured that they might be using XOR-encryption. XOR-encrption is vulnerable to a known-plaintext attack. Sadly all we have got are the encrypted intercepted messages. Your task is to break the Enigma and get the flag.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Dtorouenc&Vguugaoct+Mihpio&dcuenksr|r&dco&06&Atgb&Hitbch&shb&73&Atgb&Qcurch(&Hcnkch&Uoc&cu&ui`itr

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
60<56*&Bgu&Qcrrct&our&ncsrc&mjgt(&Tcach&gk&Gdchb

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
import codecs
from crypto_commons.generic import chunk_with_remainder, xor_string

def main():
    cts = []
    for i in range(1, 7):
        with codecs.open("encrypted/" + str(i) + "e", "r") as input_file:
            data = input_file.read()
            cts.append(data)
    xored = [xor_string(chr(ord('&') ^ ord(' ')) * len(data), d) for d in cts]
    print(xored)

main()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** Dtorouenc&Vguugaoct+Mihpio&dcuenksr|r&dco&06&Atgb&Hitbch&shb&73&Atgb&Qcurch(&Hcnkch&Uoc&cu&ui`itr

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
60<56*&Bgu&Qcrrct&our&ncsrc&mjgt(&Tcach&gk&Gdchb

## Source

- Repository: `p4-team/ctf`
- Path: `2017-02-04-bitsctf/enigma/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-02-04-bitsctf/enigma/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
