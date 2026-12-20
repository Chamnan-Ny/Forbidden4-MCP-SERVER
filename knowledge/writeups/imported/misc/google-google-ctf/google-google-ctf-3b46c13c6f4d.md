# extract raw

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-29AFC4CB21749C2F`
> Repository: google/google-ctf
> Original path: 2021/quals/hw-pcivault/challenge/solution/extract_raw.sh
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/hw-pcivault/challenge/solution/extract_raw.sh
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021
**Difficulty:** 

## Description

!/usr/bin/env python3 Copyright 2022 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License. io = gdb.debug('./../attachments/challenge', gdb_script)

## Concept

!/usr/bin/env python3 Copyright 2022 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License. io = gdb.debug('./../attachments/challenge', gdb_script)

## Objective

Use the documented crackme solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- extract raw
- miscellaneous
- Express
- Apache
- solution
- Python
- src
- crackme solve

## Tools

objdump, file, python, pwntools, gdb, z3

## Phases

### analysis: Review the documented script

!/usr/bin/env bash Copyright 2021 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: extract raw

Run the documented extract raw script with challenge-specific values.

```bash
#!/usr/bin/env bash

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

CNT=$(riscv64-unknown-elf-objdump -x $1 | grep memsz | cut -d 'm' -f 3 | cut -d 'x' -f2 | cut -d ' ' -f 1)
CNT=$(printf '%d' 0x$CNT)

OFF=$(riscv64-unknown-elf-objdump -x $1 | grep off | cut -d 'x' -f 2 | cut -d ' ' -f 1)
OFF=$(printf '%d' 0x$OFF)

dd if=$1 skip=$OFF bs=1 count=$CNT of=$2

echo "Offset $OFF Count $CNT"
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

!/usr/bin/env python3 Copyright 2022 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License. io = gdb.debug('./../attachments/challenge', gdb_script)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solution

Run the documented solution script with challenge-specific values.

```python
#!/usr/bin/env python3
# Copyright 2022 Google LLC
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

from pwn import *

context(os='linux', arch='amd64')

HOST = 'localhost'
PORT = 43181

gdb_script = """
pie break 0x142e
continue
"""

io = process('./../attachments/challenge', level='debug')
#io = gdb.debug('./../attachments/challenge', gdb_script)

#io = remote(HOST, PORT, level='debug')
#io.recvline_contains(b'== proof-of-work')
#io.sendline()

io.recvline_contains(b'Welcome to the Segfault Labyrinth')

code = """
mov r8, rdi

// NUM_LAYERS
mov rbx, 10
layer_loop:
test rbx, rbx
jz print_flag
// LAYER_SIZE
mov rcx, 16
element_loop:
test rcx, rcx
jz element_loop_end

// sys_stat
mov rax, 4
mov rdi, qword ptr [r8]
lea rsi, [rip+0x200]
syscall
// EFAULT
cmp rax, -14
jne element_loop_end
add r8, 8

dec rcx
jmp element_loop

element_loop_end:
mov r8, qword ptr [r8]
dec rbx
jmp layer_loop

print_flag:
mov rax, 1
mov rsi, r8
mov rdi, 1
mov rdx, 128
syscall

loop:
jmp loop
"""

payload = asm(code.strip())
io.send(p64(len(payload)))
io.send(payload)

output = io.recvall().strip(b'\0').strip()
flag = output.decode()
log.info('Flag: %s', flag)
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

!/usr/bin/env python -*- coding: utf-8 -*- Copyright 2018 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```python
#!/usr/bin/env python
# -*- coding: utf-8 -*-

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

from z3 import *
import code
import re
import sys

def Rem(a, b):
  if type(a) == int and type(b) == int:
    return a % b
  else:
    return URem(a, b)

def adler(s, a, b):
  for c in s:
    a = Rem((a + c), 65521);
    b = Rem((b + a), 65521);
  return a, b

def xor(a, b, offset=0):
  return [c ^ b[(i + offset) % len(b)] for i, c in enumerate(a)], (i + offset) % len(b)

# Encrypted text
encrypted = map(ord, '\xa2\xd7&\x81\xca\xb4c\xca\xaf\xac$\xb6\xb3\xb4}\xcd\xc8\xb4T\x97\xa9\xd08\xcd\xb3\xcd|\xd4\x9c\xf7a\xc8\xd0\xdd&\x9b\xa8\xfeJ')

s = Solver()
BITS = 18

# The initial A and B when invoking the adler
a0, b0 = (2714, 33310)
secret = <REDACTED_SECRET>'s%s' % i, BITS) for i in range(len(encrypted))]
a, b = adler(secret, a0, b0)
key = [BitVec('k%s' % i, BITS) for i in range(4)]
s.add([key[0] == b >> 8, key[1] == b & 0xFF, key[2] == a >> 8, key[3] == a & 0xFF])
result, offset = xor(secret, key)

s.add([And(r = 0x20) for r in secret])
s.add([result[i] == encrypted[i] for i in range(len(encrypted))])

print s.check()
model = s.model()
print(model)
secret = <REDACTED_SECRET> for i in secret]
key = [model[i].as_long() for i in key]
print secret, key, adler(secret, 1, 0), xor(secret, key), encrypted
print ''.join(map(unichr, secret)),
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

!/usr/bin/env python3 Copyright 2025 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  http://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License. # GDB commands here

**Expected:** The script's inputs and assumptions match the target.

### exploitation: crackme solve

Run the documented crackme solve script with challenge-specific values.

```python
#!/usr/bin/env python3
# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import ctypes

from pwn import *

FLAG = "<REDACTED_FLAG>"
p = process(["../../rev-multiarch-1/challenge/multiarch", "crackme.bin"], env={"FLAG": FLAG})
if "debug" in sys.argv:
    context.terminal = ["tmux", "splitw", "-v"]
    gdb.attach(p, "\n".join([
        # GDB commands here
        "b execute_regvm_insn",
    ]))

def chal1_solve() -> int:
    a = (0x1337  bytes:
    val = ((0x7331  int:
    """Logic for how this can be solved for real. Usually finds a seed in  int:
    """Fast return to avoid making the test take a long time."""

    return 2629548852

chal1_ans = chal1_solve()
log.info(f"chal1 answer: {chal1_ans}")
p.sendline(str(chal1_ans).encode())

chal2_ans = chal2_solve()
log.info(f"chal2 answer: {chal2_ans}")
p.sendline(chal2_ans)

# chal3_ans = chal3_solve()
chal3_ans = chal3_solve_cached()
log.info(f"chal3 answer: {chal3_ans}")
p.sendline(str(chal3_ans).encode())

output = p.recvall(timeout=3).decode()
assert FLAG in output, f"test failed, output:\n{output}"
log.success("chal solved successfully")
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `google/google-ctf`
- Path: `2021/quals/hw-pcivault/challenge/solution/extract_raw.sh`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/hw-pcivault/challenge/solution/extract_raw.sh
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2022/quals/misc-segfault-labyrinth/solution/solve.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2018/quals/web-js-safe-2/src/solve.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/rev-multiarch-1/challenge/src/part1_rev/crackme_solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
