# Reversing01, RE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F73DE4246BD7B26`
> Repository: p4-team/ctf
> Original path: 2020-01-04-whitehat/reversing01/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-01-04-whitehat/reversing01/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** 2020 01 04 Whitehat
**Difficulty:** 

## Description

Public 2020 01 04 whitehat write-up for Reversing01, RE.

## Concept

Public 2020 01 04 whitehat write-up for Reversing01, RE.

## Objective

Reproduce the documented solution for Reversing01, RE and recover the flag.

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

```cpp
v17 = fopen("data", "rb");
data = (DwordyBoi **)operator new[](60u);
for ( i = 0; i header + data[2 * k + 1]->header) & 1) )
    std::swap((int *)&data[2 * k], (int *)&data[2 * k + 1]);
}
if ( (*data)->funny_byte != 7 || data[13]->funny_byte != 12 )
  return 1;
for ( l = 1; l funny_byte - 52;
  if ( p_sum > 9u )
    return 1;
}
for ( m = 7; m funny_byte - 77;
  if ( p_sum > 9u )
    return 1;
}
if ( data[12]->funny_byte - 34 > 9 )
  return 1;
p1 = pow((long double)data[1]->funny_byte, 3.0);
p2 = pow((long double)data[2]->funny_byte, 3.0) + p1;
p_sum = (signed int)(pow((long double)data[3]->funny_byte, 3.0) + p2);
if ( p_sum != 0x62 )
  return 1;
p4 = pow((long double)data[4]->funny_byte, 3.0);
p5 = pow((long double)data[5]->funny_byte, 3.0) + p4;
p6 = pow((long double)data[6]->funny_byte, 3.0) + p5;
p_sum = (signed int)(pow((long double)data[7]->funny_byte, 3.0) + p6);
if ( p_sum != 0x6B )
  return 1;
p9 = pow((long double)data[9]->funny_byte, 3.0);
p10 = pow((long double)data[10]->funny_byte, 3.0) + p9;
p11 = pow((long double)data[11]->funny_byte, 3.0) + p10;
p_sum = (signed int)(pow((long double)data[12]->funny_byte, 3.0) + p11);
if ( p_sum != 0xBFu )
  return 1;
v14 = (unsigned __int8 *)operator new[](0xF000u);
for ( n = 0; (signed int)(chonk_count + 0xE000) > n; ++n )
  v14[n] = *(&data[n / 0x1000]->header + n % 4096);
v12 = SHF(v14, chonk_count + 0xE000);
flag(v12);
bytes[0] = 0;
bytes[1] = 27;
bytes[2] = 0xBAu;
bytes[3] = 0x30;
bytes[4] = 0x50;
bytes[5] = 0xB1u;
bytes[6] = 0x7E;
bytes[7] = 0xD4u;
bytes[8] = 0xF;
bytes[9] = 0x44;
bytes[10] = 0x31;
bytes[11] = 0x77;
bytes[12] = 0xD6u;
bytes[13] = 0xB5u;
for ( ii = 0; ii funny_byte = bytes[ii];
v17 = fopen("output.png", "wb");
for ( jj = 0; jj <= 13; ++jj )
  fwrite(data[jj], 1u, 0x1000u, v17);
fwrite(data[14], 1u, chonk_count, v17);
fclose(v17);
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```cpp
// 1. read data from file
DwordyBoi** data = read_file("data")

// 2. do some weird swaps
for ( k = 0; k header + data[2 * k + 1]->header) & 1) )
    std::swap((int *)&data[2 * k], (int *)&data[2 * k + 1]);
}

// 3. some easy checks
lots_of_checks(data);

// 4. final check, and maybe print flag
flag(v12); // with a final check

// 5. overwrite some bytes, and save result to file "output.png"
for ( ii = 0; ii funny_byte = hardcoded_bytes[ii];

v17 = fopen("output.png", "wb");
for ( jj = 0; jj <= 13; ++jj )
  fwrite(data[jj], 1u, 0x1000u, v17);
fwrite(data[14], 1u, chonk_count, v17);
fclose(v17);
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import struct
from typing import List

class DwordyBoi:
    def __init__(self, chonk) -> None:
        self.chonk = chonk

    @property
    def header(self):
        return self.chonk[0]

    @property
    def fun(self):
        return self.chonk[10]

    @fun.setter
    def fun(self, value):
        self.chonk[10] = value

def validate(data: List[DwordyBoi]):
    for k in range(7):
        if (data[k*2].header + data[k*2+1].header) & 1 == 0:
            data[k*2], data[k*2+1] = data[k*2+1], data[k*2]

    if data[0].fun != 7:
        raise RuntimeError("nope 1")

    if data[13].fun != 12:
        raise RuntimeError("nope 2")

    for l in range(1, 7):
        if not 0  int:
    return struct.unpack('> 8) & 0xFF) + 0x7C) & 0xFF
    v2 = (((b >> 16) & 0xFFFF) - 0x5100) & 0xFFFF
    if v0 != 0x46:  # F
        return False
    if v1 != 0x6C:  # l
        return False
    if v2 != 0x6761:
        return False
    return True

print(options0)
print(options1)
print(options2)

waszumfick = open('output.png', 'rb').read()

chonks = [bytearray(waszumfick[i*0x1000:(i+1)*0x1000]) for i in range(15)]

print(len(chonks[-1]))
assert len(chonks[-1]) == 3226

data = [
    DwordyBoi(chonk) for chonk in chonks
]

data[0].fun = 7
data[13].fun = 12
for i, j, k in options0:
    data[1].fun = i
    data[2].fun = j
    data[3].fun = k
    for i, j, k, l in options1:
        data[4].fun = i
        data[5].fun = j
        data[6].fun = k
        data[7].fun = l
        for b in range(77, 77+10):
            data[8].fun = b
            for i, j, k, l in options2:
                data[9].fun = i
                data[10].fun = j
                data[11].fun = k
                data[12].fun = l

                data0 = list(data)
                for k in range(7):
                    if (data0[k*2].header + data0[k*2+1].header) & 1 == 0:
                        data0[k*2], data0[k*2+1] = data0[k*2+1], data0[k*2]

                validate(list(data0))

                denkoo = b''.join(x.chonk for x in data)
                hashoo = hash_it(denkoo)
                if check_it(hashoo):
                    print('gasp')
                    open('denk.bin', 'wb').write(b''.join(x.chonk for x in data0))
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `p4-team/ctf`
- Path: `2020-01-04-whitehat/reversing01/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-01-04-whitehat/reversing01/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
