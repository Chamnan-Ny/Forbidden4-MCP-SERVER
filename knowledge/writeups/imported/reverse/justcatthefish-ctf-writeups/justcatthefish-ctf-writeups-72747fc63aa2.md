# Icthyo (re, 130pts, 79 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4202CF911BC314D7`
> Repository: justcatthefish/ctf-writeups
> Original path: 2019-04-25-Angstrom2019/re/Icthyo/Readme.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2019-04-25-Angstrom2019/re/Icthyo/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2019 04 25 Angstrom 2019
**Difficulty:** 

## Description

Public 2019 04 25 angstrom 2019 write-up for Icthyo (re, 130pts, 79 solves).

## Concept

Public 2019 04 25 angstrom 2019 write-up for Icthyo (re, 130pts, 79 solves).

## Objective

Reproduce the documented solution for Icthyo (re, 130pts, 79 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
for ( i = 0; i r ^= rand() & 1;
      v2->g ^= rand() & 1;
      v2->b ^= rand() & 1;
    }
    for ( k = 0; k > k) & 1;
      if ( pixel_32nd->b & 1 )
        pixel_32nd->b ^= 1u;
      pixel_32nd->b |= (pixel_32nd->r ^ pixel_32nd->g) & 1 ^ (unsigned __int8)kth_plain_bit;
    }
  }
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
b = r ^ g ^ flag

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
flag = r ^ g ^ b

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
from PIL import Image

img = Image.open("out.png").convert("RGB")

flag = ""

for crow in range(256):
	c_flag_char = 0
	for k in range(7,-1,-1):
		r,g,b = img.getpixel((32*k,crow))
		plain_bit = (b ^ r ^ g) & 1
		c_flag_char = (c_flag_char * 2) | plain_bit;
	flag += chr(c_flag_char)

print(flag)
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2019-04-25-Angstrom2019/re/Icthyo/Readme.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2019-04-25-Angstrom2019/re/Icthyo/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
