# rev circo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE38037A86D501A7`
> Repository: google/google-ctf
> Original path: 2025/quals/rev-circo/solution.ipynb
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/rev-circo/solution.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2025
**Difficulty:** 

## Description

Public 2025 write-up for rev circo.

## Concept

Reproduce the documented solution for rev circo and recover the flag.

## Objective

Reproduce the documented solution for rev circo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
# !pip3 install PySocks
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import urllib.request
import socks
import socket

SOCKS5_PROXY_HOST = 'localhost'
SOCKS5_PROXY_PORT = 1080

socks.set_default_proxy(socks.SOCKS5, SOCKS5_PROXY_HOST, SOCKS5_PROXY_PORT)
socket.socket = socks.socksocket
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import math

def address_to_coordinates(addr):
    if addr == 0:
        return (0, 0)

    layer = int((math.isqrt(addr) + 1) // 2)

    addr -= (2 * layer - 1) ** 2 - 1

    if addr > 3
  bit_idx = idx & 7
  if byte_idx >= len(program):
    return default
  return (program[byte_idx] >> bit_idx) & 1

def set_bit(program, idx, val):
  byte_idx = idx >> 3
  bit_idx = idx & 7
  mask = (~(1 << bit_idx)) & 255
  if byte_idx <= len(program):
    program[byte_idx] &= mask | (val << bit_idx)
    program[byte_idx] |= val << bit_idx
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
import urllib.request
import struct

def get_program_bytes(circo_url, circuit, program, input_size, output_size, headers=None):
    if not headers:
        headers = {}

    try:
        with open(circuit, "rb" ) as file:
            prog = file.read()
            prog += struct.pack("<H", input_size)
            prog += program

        headers["Range"] = "bytes=0-" + str(output_size)
        req = urllib.request.Request(circo_url, data=prog, headers=headers, method='POST')
        with urllib.request.urlopen(req) as response:
            assert response.getcode() == 206
            out = response.read()
            if out != b"ERROR\n" and out != b"":
                return out
            else:
                raise Exception("Response was ERROR")
    except Exception as e:
        # print("An error has occurred.")
        # print(e)
        raise e
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
# PARAMS

circo_url = "http://circo.2025.ctfcompetition.com:1337/circo.circo"
# circo_url = "http://localhost:49153/circo.circo"
program = b"\x10\x00\x00\x10\xaa\xaa\xaa\xFF"
program += (b"\x00"*(256-len(program)))
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
#!pip3 install z3-solver
```

## Source

- Repository: `google/google-ctf`
- Path: `2025/quals/rev-circo/solution.ipynb`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/rev-circo/solution.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
