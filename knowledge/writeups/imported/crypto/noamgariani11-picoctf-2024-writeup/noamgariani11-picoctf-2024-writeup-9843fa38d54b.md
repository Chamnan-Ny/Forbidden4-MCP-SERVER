# C3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C879660844177FA3`
> Repository: noamgariani11/picoCTF-2024-Writeup
> Original path: Cryptography/C3.md
> Source: https://github.com/noamgariani11/picoCTF-2024-Writeup/blob/a693f833275eb3afb8d272c3304d3f130d3f65da/Cryptography/C3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This is the Custom Cyclical Cipher! Download the ciphertext here. Download the encoder here. Enclose the flag in our wrapper for submission. If the flag was "example" you would submit "<REDACTED_FLAG>".

## Concept

This is the Custom Cyclical Cipher! Download the ciphertext here. Download the encoder here. Enclose the flag in our wrapper for submission. If the flag was "example" you would submit "<REDACTED_FLAG>".

## Objective

Reproduce the documented solution for C3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

wget, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```text
import sys
chars = ""
from fileinput import input
for line in input():
  chars += line

lookup1 = "\n \"#()*+/1:=[]abcdefghijklmnopqrstuvwxyz"
lookup2 = "ABCDEFGHIJKLMNOPQRSTabcdefghijklmnopqrst"

out = ""

prev = 0
for char in chars:
  cur = lookup1.index(char)
  out += lookup2[(cur - prev) % 40]
  prev = cur

sys.stdout.write(out)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```text
import sys

lookup1 = "\n \"#()*+/1:=[]abcdefghijklmnopqrstuvwxyz"
lookup2 = "ABCDEFGHIJKLMNOPQRSTabcdefghijklmnopqrst"

chars = ""
from fileinput import input
for line in input():
  chars += line

decrypted_message = ""
prev = 0
for char in chars:
    cur = lookup2.index(char)
    decrypted_char_index = (cur + prev) % 40
    decrypted_message += lookup1[decrypted_char_index]
    prev = decrypted_char_index 

print(decrypted_message)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```text
#asciiorder
#fortychars
#selfinput
#pythontwo

chars = ""
from fileinput import input
for line in input():
    chars += line
b = 1 / 1

for i in range(len(chars)):
    if i == b * b * b:
        print chars[i] #prints
        b += 1 / 1
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```text
chars = ""
from fileinput import input
for line in input():
    chars += line
b = 1

for i in range(len(chars)):
    if i == (b * b * b):
        print(chars[i], end="")
        b += 1

print()
```

## Source

- Repository: `noamgariani11/picoCTF-2024-Writeup`
- Path: `Cryptography/C3.md`
- Commit: `a693f833275eb3afb8d272c3304d3f130d3f65da`
- URL: https://github.com/noamgariani11/picoCTF-2024-Writeup/blob/a693f833275eb3afb8d272c3304d3f130d3f65da/Cryptography/C3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
