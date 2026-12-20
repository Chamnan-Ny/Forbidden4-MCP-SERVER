# F is for flag (re)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D85EE3C09B51DB6`
> Repository: justcatthefish/ctf-writeups
> Original path: 2024-11-23-Seccon-Quals13/re_f_is_for_flag.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/re_f_is_for_flag.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2024 11 23 Seccon Quals 13
**Difficulty:** 

## Description

Public 2024 11 23 seccon quals 13 write-up for F is for flag (re).

## Concept

Public 2024 11 23 seccon quals 13 write-up for F is for flag (re).

## Objective

Reproduce the documented solution for F is for flag (re) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
void fix1() { // 50D2
  ret = []
  for (int i = 0; ; i += 4) {
    if (i + 4 >= a4.size()) { // A6DE
      uint x = (getcharat(a4, i+3) I111
     uint v = find(?, j);
     subret = 0
     for (int k = 0; k I11111
       subret |= find(a2[8], (a2[1] >> (4 * k)) & 15) << (4 * k);
     }
     ret.append(subret)
   }

    ret =[0]
    for (int j = 0; j < 16; j++)
      ret.append(0x4E6A44B9 * find(, j));

     ret = [0]
     for (int j = 0; j < 16; j++) {
       if ((j + 16 < a2[5] + 16 && a2[5] + 12 < j + 16) || (j < a2[5] + 16 && a2[5] + 12 < j)) {
         ret.append(find(a2[2], j))
       } else {
         x = rotl(find(, (j + 3) % 16), 29)
         x ^= rotl(find(, (j + 2) % 16), 17)
         x ^= rotl(find(, (j + 1) % 16), 7)
         x ^

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
tab1 = [-1209425244,419743314,-1098187187,-1122470054,-2105271052,-759048785,255368266,1159664922,-714564980,-1837409319,-127106345,884767840,-1750140823,739036381,-1999442789,293154835][::-1]
tab2 = [7, 0, 12, 13, 2, 15, 11, 8, 6, 5, 9, 4, 10, 1, 14, 3][::-1]

obf_indices_s = [13, 14, 15, 0, 1, 2, 3, 4]

import ctypes
tab1 = [ctypes.c_uint32(x).value for x in tab1]

tab2r = [0] * 16
for i, x in enumerate(tab2):
    tab2r[x] = i

def rotl(x, n):
    return ((x > (32 - n))) & 0xFFFFFFFF

flag = 'abbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'

tab = [0] * 16
for i in range(16):
    tab[i] = int.from_bytes(flag[4*i:4*i+4].encode(), 'little')

# for i in range(8):
#     for j in range(16):
#         rv = 0
#         for k in range(8):
#             rv |= tab2[(tab[j] >> (k * 4)) & 0xf] > (k * 4)) & 0xf] << (k * 4)
        tab[j] = rv

print(tab)

ds = []
for j in range(16):
    ds.append(int.to_bytes(tab[j], 4, 'little'))
print(b''.join(ds))
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2024-11-23-Seccon-Quals13/re_f_is_for_flag.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/re_f_is_for_flag.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
