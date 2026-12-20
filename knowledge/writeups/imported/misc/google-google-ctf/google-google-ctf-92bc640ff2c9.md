# extract vars

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AAEA60D7C3689580`
> Repository: google/google-ctf
> Original path: 2018/quals/re-basics/src/extract_vars.py
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2018/quals/re-basics/src/extract_vars.py
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2018
**Difficulty:** 

## Description

!/usr/bin/python Copyright 2018 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.   A small tool to dump in-memory BASIC variables from a VICE image. It's kind of a hack, but works well enough for debugging.

## Concept

!/usr/bin/python Copyright 2018 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.   A small tool to dump in-memory BASIC variables from a VICE image. It's kind of a hack, but works well enough for debugging.

## Objective

Use the documented extract vars script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- extract vars
- miscellaneous
- Express
- Python
- Apache
- quicksolver

## Tools

python, file

## Phases

### analysis: Review the documented script

!/usr/bin/python Copyright 2018 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.   A small tool to dump in-memory BASIC variables from a VICE image. It's kind of a hack, but works well enough for debugging.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: extract vars

Run the documented extract vars script with challenge-specific values.

```python
#!/usr/bin/python
# Copyright 2018 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
#
# A small tool to dump in-memory BASIC variables from a VICE image. It's kind
# of a hack, but works well enough for debugging.

import sys
from struct import pack, unpack

def rb(v):
  return unpack("H", str(v[:2]))[0]

def rd(v):
  return unpack("I", str(v[:4]))[0]

def rq(v):
  return unpack("")

d = bytearray(open(sys.argv[1], "rb").read())[OFFSET:]

VARS = rw(d[0x2d:0x2d+2])
print "vars at 0x%x" % VARS

def fbin(m):
  o = ""
  for i in range(30, -1, -1):
    o += "01"[(m >> i) & 1]

  return o

i = VARS
while True:
  print "%.4x:" % i,
  s = getname(d, i)
  i += 2

  if not s:
    break

  t = "FLOAT"
  if s.endswith('$'):
    t = "STRING"
  elif s.endswith('%'):
    t = "INT"

  print "%7s %-10s" % (t, s),

  if t == "FLOAT":
    exp = d[i] - 128
    i += 1
    ms = rdBE(d[i:i+4])
    i += 4

    s = (ms >> 31) & 1
    m = ms & 0x7fffffff

    fb = fbin(m)
    print "+-"[s], "0.1%s" % fb, "* 2 ** %i  ~ " % (exp),

    v = "%.8x" % (int(fb, 2) << 1)
    st = '0x1.%sp%i' % (v, exp - 1)
    f = float.fromhex(st)
    print "%.15f" % f
  elif t == "STRING":
    l = d[i]
    i += 1
    ptr = rw(d[i:i+2])
    i += 2

    xxx = rw(d[i:i+2])
    i += 2  # Skip whatever.

    s = str(d[ptr:ptr+l])

    print "%i @ %.4x (%.4x): %s" % (l, ptr, xxx, s)

  elif t == "INT":
    v = rwBE(d[i:i+2])
    i += 2

    i += 3
    print "%i (%.4x)" % (v, v)

  else:
    sys.exit(t)
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

Copyright 2021 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: quicksolver

Run the documented quicksolver script with challenge-specific values.

```python
# Copyright 2021 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

CONST_A = 0
for i in range(100):
    CONST_A |= 0xdeadc0de >1)) & MASK
        x = ((x>>1) | (x>1) | (x>(BITS-1))) & MASK

# x = (x ^ (x>>1)) & MASK
# https://marc-b-reynolds.github.io/math/2017/10/13/IntegerBijections.html
# This is grey code, inverse is this loop:
i = 1
while i >i)) & MASK
    i *= 2

# x = (x * 3) & MASK
x = (x * pow(3, -1, 2**BITS)) & MASK
# x = (x ^ CONST_A) & MASK
x ^= CONST_A
x &= MASK

print(bytes.fromhex(hex(x)[2:])[::-1])
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `google/google-ctf`
- Path: `2018/quals/re-basics/src/extract_vars.py`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2018/quals/re-basics/src/extract_vars.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/hw-parking/src/quicksolver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
