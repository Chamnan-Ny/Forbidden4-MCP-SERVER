# Symatrix Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D838446D520240EC`
> Repository: google/google-ctf
> Original path: 2023/quals/misc-symatrix/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/misc-symatrix/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2023
**Difficulty:** 

## Description

Public 2023 write-up for Symatrix Writeup.

## Concept

Public 2023 write-up for Symatrix Writeup.

## Objective

Reproduce the documented solution for Symatrix Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
/* "encoder.py":6
 * 
 * def hexstr_to_binstr(hexstr):
 *     n = int(hexstr, 16)             #  0:
 */

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```text
from PIL import Image             #  0:
        bstr = str(n % 2) + bstr
        n = n >> 1
    if len(bstr) % 8 != 0:
        bstr = '0' + bstr
    return bstr             #  0 and next_position <= 0 and not full_pixel(pixel):             # <<<<<<<<<<<<<<
            new_matrix[nx_len - j, i] = embed(pixel_bit(int(binary_string[0])),pixel)
            next_position = randint(1, 17)
            binary_string = binary_string[1:]
            remaining_bits -= 1
        else:
            new_matrix[nx_len - j, i] = pixel
            next_position -= 1             # <<<<<<<<<<<<<<

new_image.save("./symatrix.png")
new_image.close()
base_image.close()

print("Work done!")
exit(1)             # <<<<<<<<<<<<<<
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```text
from PIL import Image             # <<<<<<<<<<<<<<

def full_pixel(pixel):             # <<<<<<<<<<<<<<
    return pixel[1] == 255 or pixel[2] == 255

image = Image.open("./symatrix.png")
matrix = image.load()

x_len, y_len = image.size
x_len //= 2
nx_len = x_len * 2 - 1
bits = ""

for i in range(0, y_len):             # <<<<<<<<<<<<<<
    for j in range(0, x_len):
        pixel = matrix[j, i]
        if not full_pixel(pixel):             # <<<<<<<<<<<<<<
            if matrix[nx_len - j, i] != pixel:
              bit = "1" if matrix[nx_len -j, i][2] != pixel[2] else "0"
              bits += bit

flag = ""
for i in range(0, len(bits), 8):
  ch = chr(int(bits[i:i+8], 2))
  flag += ch

print(flag)

λ python3 solve.py 
<REDACTED_FLAG>
```

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/misc-symatrix/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/misc-symatrix/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
