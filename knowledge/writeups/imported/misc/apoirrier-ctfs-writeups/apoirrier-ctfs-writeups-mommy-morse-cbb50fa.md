# Mommy Morse

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C377072320067126`
> Repository: apoirrier/CTFs-writeups
> Original path: FCSC2022/Hardware/MommyMorse.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Hardware/MommyMorse.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** FCSC 2022
**Difficulty:** 

## Description

This challenge is the same as DaddyMorse, but instead of just signal up and down we need to encode it in a signal of 1 or 5 kHz. This means that consecutive values in our numpy array are multiplied by e^(2*pi*j*f). Flag:

## Concept

Reproduce the documented solution for Mommy Morse and recover the flag.

## Objective

Reproduce the documented solution for Mommy Morse and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

netcat, python, pwntools

## Phases

### exploitation: Solution

This challenge is the same as DaddyMorse, but instead of just signal up and down we need to encode it in a signal of 1 or 5 kHz. This means that consecutive values in our numpy array are multiplied by e^(2*pi*j*f). Flag:

```python
from audioop import add
from pwn import *
import numpy as np
import base64

freq = 24000
angle_5 = np.exp(1j*2*np.pi*5000/freq)
angle_1 = np.exp(1j*2*np.pi*1000/freq)

def point(tab):
    for _ in range(freq // 1000):
        tab.append(tab[-1]*angle_5)
    for _ in range(freq // 2000):
        tab.append(tab[-1]*angle_1)

def dash(tab):
    for _ in range(5* freq // 1000):
        tab.append(tab[-1]*angle_5)
    for _ in range(freq // 2000):
        tab.append(tab[-1]*angle_1)

def next_letter(tab):
    for _ in range(int(4.5 * freq // 1000)):
        tab.append(tab[-1]*angle_1)

def next_word(tab):
    for _ in range(int(19.5 * freq // 1000)):
        tab.append(tab[-1]*angle_1)

def sentence_to_morse(sentence):
    tab = [1]
    for c in sentence:
        if c == '.':
            point(tab)
        elif c == '-':
            dash(tab)
        elif c == ' ':
            next_letter(tab)
        else:
            next_word(tab)
    return np.array(tab, dtype = np.complex64)

from server import *

HOST = args.HOST or "challenges.france-cybersecurity-challenge.fr"
PORT = args.PORT or  2252

c = remote(HOST, PORT)

hello_signal = np.fromfile("signal.iq", dtype = np.complex64)

new_signal = sentence_to_morse("-.-. .- -./../--. . -/- .... ./..-. .-.. .- --.")
print(fm_decode(new_signal))

encoded_signal = base64.b64encode(new_signal.tobytes())

c.recvuntil(b"> ")
c.sendline(encoded_signal)
print(c.recvline())
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `FCSC2022/Hardware/MommyMorse.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Hardware/MommyMorse.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
