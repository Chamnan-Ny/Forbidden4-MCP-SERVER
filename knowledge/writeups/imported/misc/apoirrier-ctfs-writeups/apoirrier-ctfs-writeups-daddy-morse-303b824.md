# Daddy Morse

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DD8DD4827A448DE4`
> Repository: apoirrier/CTFs-writeups
> Original path: FCSC2022/Hardware/DaddyMorse.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Hardware/DaddyMorse.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** FCSC 2022
**Difficulty:** 

## Description

By analysing the hellow world example, I can see that what is sent are either 0 or 1+j. So I assume that there are two states up and down, and proceed according to the given instructions. Flag:

## Concept

Reproduce the documented solution for Daddy Morse and recover the flag.

## Objective

Reproduce the documented solution for Daddy Morse and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

netcat, python, pwntools

## Phases

### exploitation: Solution

By analysing the hellow world example, I can see that what is sent are either 0 or 1+j. So I assume that there are two states up and down, and proceed according to the given instructions. Flag:

```python
from pwn import *
import numpy as np
import matplotlib.pyplot as plt
import base64

freq = 24000

def point(tab):
    for _ in range(freq // 1000):
        tab.append(1)
    for _ in range(freq // 1000):
        tab.append(0)

def dash(tab):
    for _ in range(5* freq // 1000):
        tab.append(1)
    for _ in range(freq // 1000):
        tab.append(0)

def next_letter(tab):
    for _ in range(4 * freq // 1000):
        tab.append(0)

def next_word(tab):
    for _ in range(19 * freq // 1000):
        tab.append(0)

def sentence_to_morse(sentence):
    tab = []
    for c in sentence:
        if c == '.':
            point(tab)
        elif c == '-':
            dash(tab)
        elif c == ' ':
            next_letter(tab)
        else:
            next_word(tab)
    return tab

HOST = args.HOST or "challenges.france-cybersecurity-challenge.fr"
PORT = args.PORT or  2251

c = remote(HOST, PORT)

hello_signal = np.fromfile("signal.iq", dtype = np.complex64)
print(hello_signal[0])
hello_converted = sentence_to_morse("-.-. .- -./../--. . -/- .... ./..-. .-.. .- --.")
hello_signal = (1+1j) * np.array(hello_converted, dtype = np.complex64)

encoded_signal = base64.b64encode(hello_signal.tobytes())

c.recvuntil(b"> ")
c.sendline(encoded_signal)
print(c.recvline())
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `FCSC2022/Hardware/DaddyMorse.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Hardware/DaddyMorse.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
