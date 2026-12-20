# department of flying vehicles

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D2896EEBE1EF2C3`
> Repository: ByteBandits/writeups
> Original path: b01lers-ctf-2020/pwn/department_of_flying_vehicles/jaiverma/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/b01lers-ctf-2020/pwn/department_of_flying_vehicles/jaiverma/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** B 01 Lers CTF 2020
**Difficulty:** 

## Description

Public b 01 lers ctf 2020 write-up for department of flying vehicles.

## Concept

Reproduce the documented solution for department of flying vehicles and recover the flag.

## Objective

Reproduce the documented solution for department of flying vehicles and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
xor_key = 0x1052949205934052
xor_value = 0x5641444C4F4F43 # hex for 'COOLDAV'
xor_result = xor_key ^ xor_value

s = gets() # buffer overflow here

if (s ^ xor_result != xor_value):
    # fail
else:
    # checks if the first 8 characters of our input are
    # 'COOLDAV\x00' using strncmp
    # if they aren't we get the flag!
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python solve.py
[+] Opening connection to pwn.ctf.b01lers.com on port 1001: Done
b"\nIf you can please make it work, we'll reward you!\n\nWelcome to the Department of Flying Vehicles.\nWhich liscense plate would you like to examine?\n > "
b"Thank you so much! Here's your reward!\\n"
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `b01lers-ctf-2020/pwn/department_of_flying_vehicles/jaiverma/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/b01lers-ctf-2020/pwn/department_of_flying_vehicles/jaiverma/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
