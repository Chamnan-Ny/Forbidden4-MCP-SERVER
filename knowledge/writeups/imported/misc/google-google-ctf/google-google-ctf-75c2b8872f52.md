# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9D1C44546D24BF5A`
> Repository: google/google-ctf
> Original path: 2018/quals/crypto-better-zip/src/solver.py
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2018/quals/crypto-better-zip/src/solver.py
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2018
**Difficulty:** 

## Description

!/usr/bin/python Copyright 2018 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.  NOTE: You need to comment out crc checking & encryption bit checking in the zipfile module (just copy it to te directory with solver.py and patch it locally).

## Concept

!/usr/bin/python Copyright 2018 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.  NOTE: You need to comment out crc checking & encryption bit checking in the zipfile module (just copy it to te directory with solver.py and patch it locally).

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous
- Express
- Python
- Apache
- solve

## Tools

python, file, z3, radare2, gmpy2, sage, fpylll, pwntools

## Phases

### analysis: Review the documented script

!/usr/bin/python Copyright 2018 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.  NOTE: You need to comment out crc checking & encryption bit checking in the zipfile module (just copy it to te directory with solver.py and patch it locally).

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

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
# NOTE: You need to comment out crc checking & encryption bit checking in the
# zipfile module (just copy it to te directory with solver.py and patch it
# locally).
import zipfile
import hashlib
from z3 import *
import sys

POLY_SZ = 20

class BitStream:
  def __init__(self, data, sz=None):
    if sz is None:
      sz = len(data) * 8

    self.sz = sz
    self.data = bytearray(data)
    self.idx = 0

  def get_bit(self):
    if self.idx >= self.sz:
      raise Exception('All bits used. Go away.')

    i_byte = self.idx / 8
    i_bit = self.idx % 8

    bit = (self.data[i_byte] >> i_bit) & 1
    self.idx += 1

    return bit

  def get_bits(self, sz):
    v = 0
    for i in xrange(sz):
      v |= self.get_bit() > (self.sz - 1)) & 1

    new_bit = 1
    masked = self.r & self.poly
    for i in xrange(self.sz):
      new_bit ^= (masked >> i) & 1

    self.r = ((self.r > i) & 1 for i in xrange(sz)
  ]

def rsplit_bits(byte, sz=8):
  return [
    (byte >> i) & 1 for i in xrange(sz - 1, -1, -1)
  ]

def known_keystream(data, known):
  ks = []
  for offset, known_data in known:
    known_data = bytearray(known_data)
    if offset is None:
      continue # TODO(gynvael): Add support

    if offset  %i / %i\r" % (j, end_offset))
      sys.stdout.flush()
    s = []
    for i in xrange(8):
      new_r, gen_bit = general_lsfr_iterate(poly[i], r[i])
      r[i] = new_r
      s.append(gen_bit)
    state.append(s)

  print "Done!                             "

  print "Solving..."
  sys.stdout.flush()

  s = Solver()
  for offset, bits in ks:
    for i in xrange(8):
      s.add(state[offset][i] == bits[i])

  res = s.check()

  key_iv = BitStream(org_key_iv)
  key_xor = BitVecVal(key_iv.get_bits(POLY_SZ * 8), POLY_SZ * 8)

  while res.r == 1:
    m = s.model()

    key_bv = poly[0]
    for i in xrange(1, 8):
      key_bv = Concat(poly[i], key_bv)

    key = m.eval(key_bv ^ key_xor).as_long()
    key = hex(key)[2:-1].decode('hex')[::-1]

    print "Key:", `key`, len(key)

    if len(key) == POLY_SZ:
      # Try it.
      d = LFSRCipher(key, POLY_SZ, org_key_iv, org_cipher_iv)
      dec = d.crypt(data)
      dec_hash = d.crypt(enc_hash)
      act_hash = hashlib.sha256(dec).digest()
      print "hash match:", act_hash == dec_hash
      if act_hash == dec_hash:
        with open("dump_%s.png" % key.encode("hex"), "wb") as f:
          f.write(dec)

    s.add(key_bv != m.eval(key_bv).as_long())

    res = s.check()
  print res

  return key

# Fun fact: this requires a hacked zipfile module which ignores the
# 'encrypted' flag and crc32 errors.
z = zipfile.ZipFile("../attachments/flag.zip")
data = z.read("flag.png")

key_iv = data[:POLY_SZ]
cipher_iv = data[POLY_SZ:POLY_SZ*2]
enc = bytearray(data[POLY_SZ*2:-32])
enc_hash = data[-32:]

known = [
  (0, "89504E470D0A1A0A".decode('hex')),  # PNG magic
  (8, "0000000D".decode('hex')),  # IHDR length
  (0x0c, "IHDR"),  # IHDR
  (0x10, "\0\0"),  # Width, last two bytes 0 (BE)
  (0x10 + 4, "\0\0"),  # Height, last two bytes 0 (BE)
  (0x18, "\x08"),  # Bit depth (1, 2, 4, 8 or 16)
  (0x19, "\2"),  # Color type, probably 2 (possible values: 0, 2, 3, 4, 6)
  (0x1A, "\0"),  # Compression method.
  (0x1B, "\0"),  # Filter method.
  (0x1C, "\0"),  # Interlace method, must be 0 or 1, assuming 0
  (0x1D + 4, "\0\0\0\1"),  # Length of IDAT will be \0\0 or \0\1
  (0x1D + 8, "sRGB\0\xae\xce\x1c\xe9\0\0"),  # IDAT will have to be there. Probably.
  #(-12, "0000000049454E44AE426082".decode('hex')),  # full IEND header
]

key = solve(key_iv, cipher_iv, enc, enc_hash, known)
#print "Key:", `key`
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

!/usr/bin/env python3 Copyright 2019 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  http://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
# Copyright 2019 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import asyncio
import base64
import struct

PATCHER = None

def untemper(x):
  x ^=  x >> 43;
  x ^= (x > 29) & 0x0000000555555540;
  x ^= (x >> 29) & 0x0000000000000015;
  return x

assert(untemper(202) == 1193466305211289738)
assert(untemper(112) == 1188967069255749744)
assert(untemper(131) == 58549458119823811)

async def parse_point(reader):
  data = await reader.readline()
  return base64.b64decode(data.decode('utf-8').split()[1])

async def discard_line(reader):
  return  await reader.readline()
  print("Discarding {}", data)

async def send_bogus_point(writer):
  return writer.write(base64.b64encode(b"\x01"*32) + b"\n")

async def send_zero_point(writer):
  return writer.write(base64.b64encode(b"\x00"*32) + b"\n")

async def send_line(data, writer):
  return writer.write(base64.b64encode(data) + b"\n")

async def give_me_the_flag(x, writer, reader):
  writer.write(str(x).encode('utf-8') + b"\n")
  return (await reader.readline()).decode('utf-8').strip()

# Solution based on bit twiddling
async def solve(n, c1, writer, reader):
  nsq = n * n
  d = {0:c1}
  i, p, x = 0, 2, c1
  while p = 0:
    nx = (x * d[i]) % nsq
    ans = await give_me_the_flag(nx, writer, reader)
    if ans == TOO_LOW:
      print("Too low")
      x = nx
    elif ans == TOO_HIGH:
      print("Too high")
      pass
    else:
      print("good")
      return 0
    i -= 1
  return 1

def format_patch(ints):
  return struct.pack("<%dQ"%len(ints), *ints)

M = 156

async def async_main(address, port):
  reader, writer = await asyncio.open_connection(address, port)
  point = await parse_point(reader)
  print(point)
  await send_bogus_point(writer)
  await send_bogus_point(writer)
  ints = [0]*M + [untemper(x) for x in point]
  print(ints)
  await send_line(format_patch(ints), writer)
  await reader.readline()  # BOO, try again.
  print(await parse_point(reader))
  await send_zero_point(writer)
  await send_zero_point(writer)
  await send_line(b"Give me the flag, you bloody scoundrel!", writer)
  flag = await reader.readline()
  print(flag)

def main():
  loop = asyncio.get_event_loop()
  loop.run_until_complete(async_main('localhost', 1338))
  loop.close()

if __name__ == '__main__':
  main()
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

Copyright 2021 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  http://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
# Copyright 2021 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from sage.all import *
import fpylll
import gmpy2
import hashlib
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

mod = 8948962207650232551656602815159153422162609644098354511344597187200057010413552439917934304191956942765446530386427345937963894309923928536070534607816947
a = 6294860557973063227666421306476379324074715770622746227136910445450301914281276098027990968407983962691151853678563877834221834027439718238065725844264138
b = 3245789008328967059274849584342077916531909009637501918328323668736179176583263496463525128488282611559800773506973771797764811498834995234341530862286627 
n = 8948962207650232551656602815159153422162609644098354511344597187200057010413418528378981730643524959857451398370029280583094215613882043973354392115544169
G = (5139617820728399941653175323358137352238277428061991823713659546881441331696699723004749024403291797641521696406798421624364096550661311227399430098134141,
     1798860115416690485862271986832828064808333512613833729548071279524320966991708554765227095605106785724406691559310536469721469398449016850588110200884962,
     5042518522433577951395875294780962682755843408950010956510838422057522452845550974098236475624683438351211176927595173916071040272153903968536756498306512)
E = EllipticCurve(Zmod(mod), [a, b])
# Converts to Affine:
G = E((G[0]*gmpy2.invert(G[2], mod)**2, G[1]*gmpy2.invert(G[2], mod)**3))

def lll_reduce(matrix):
    tmp = [[int(v) for v in row] for row in matrix]
    m = fpylll.IntegerMatrix.from_matrix(tmp)
    reduced = fpylll.LLL.reduction(m)
    res = [[0] * reduced.ncols for _ in range(reduced.nrows)]
    reduced.to_matrix(res)
    return res

def HNPProblem(a, b, w, p, basis):
    words = len(basis)
    # size of the lattice
    lat_size = 2 * words + 2
    lat = [[0] * lat_size for i in range(lat_size)]
    for j, v in enumerate(basis):
        lat[j][j] = 1
        lat[j][-1] = v * a % p
        lat[j + words][j + words] = 1
        lat[j + words][-1] = v * b % p
    lat[-2][-2] = 256
    lat[-2][-1] = w
    lat[-1][-1] = p
    reduced = lll_reduce(lat)
    for row in reduced:
        k1 = abs(sum(v * w for v, w in zip(basis, row[:words])))
        k2 = abs(sum(v * w for v, w in zip(basis, row[words:2 * words])))
        if (k1 * a + k2 * b - w) % p == 0:
            yield k1, k2

def Guesses(r1, s1, h1, r2, s2, h2, n):
    a = r2 * s1 % n
    b = -r1 * s2 % n
    w = (r2 * h1 - r1 * h2) % n
    basis = [0x1010101  0:
        z >>= shift
    return z

def Decrypt(ciphertext, x):
    key = hashlib.sha256(str(x).encode()).digest()
    aes = algorithms.AES(key)
    decryptor = Cipher(aes, modes.ECB(), default_backend()).decryptor()
    unpadder = padding.PKCS7(aes.block_size).unpadder()
    decrypted_data = decryptor.update(ciphertext) + decryptor.finalize() 
    plaintext = unpadder.update(decrypted_data) + unpadder.finalize()
    return plaintext

msgb1 = b'Hello Alice.'
msgb2 = b'Dinner sounds good. Thanks for the flag.'
hb1 = hashlib.sha512(msgb1)
zb1 = Transform(int.from_bytes(hb1.digest(), 'big'), hb1.digest_size*8)
hb2 = hashlib.sha512(msgb2)
zb2 = Transform(int.from_bytes(hb2.digest(), 'big'), hb2.digest_size*8)

msga1 = b'Hello Bob.'
ha1 = hashlib.sha512(msga1)
za1 = Transform(int.from_bytes(ha1.digest(), 'big'), ha1.digest_size*8)

lines = open("output.txt").readlines()
ra1, sa1, ca1 = list(map(int, lines[0][15:-2].split(", ")))
rb1, sb1, cb1 = list(map(int, lines[1][15:-2].split(", ")))
ra2, sa2, ca2 = list(map(int, lines[2][15:-2].split(", ")))
rb2, sb2, cb2 = list(map(int, lines[3][15:-2].split(", ")))

db = Guesses(rb1, sb1, zb1, rb2, sb2, zb2, n)[0]
print(db % n)
Qas = GetSigPKs(ra1, sa1, za1)
for Qa in Qas:
    x, y = (db * Qa).xy()
    try:
        print(Decrypt(int.to_bytes(ca2, math.ceil(ca2.bit_length() / 8), 'big'), x))
    except:
        pass
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

Copyright 2021 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License. context.log_level = "DEBUG"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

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

import sys, random
from pwn import *

#context.log_level = "DEBUG"

solution_file = sys.argv[1]
flagbits = sys.argv[2]
solution = int(flagbits, 2)
s = open(solution_file).read()
paths = s.split("---")
cleanpaths = []
for path in paths:
    lines = path.splitlines()
    cleanpaths.append([])
    for line in lines:
        line = line.strip()
        if not line:
            continue
        cleanpaths[-1].append(line)

cleanpaths, inputs = cleanpaths[:-1], cleanpaths[-1][0]
inputs = [int(i) for i in inputs.strip().split()]

#for solution in range(2**len(inputs)):
if 1:
    r = process(["python3", "../attachments/game.py", "../attachments/level2"], env={"DRAW":"0"})
    r.recvline()
    r.recvline()
    r.recvline()
    for bit in range(len(inputs)):
        if (solution & (1<<bit)):
            r.sendline("%d %d %d" % (inputs[bit], 0, -1))
            r.sendline("%d %d %d" % (inputs[bit], 1, 0))
            r.recvline()
            r.recvline()
            r.recvline()
            r.recvline()
            r.recvline()

    iterations_since_progress = 0
    found = False
    maxiters = 0
    totaliters = 0
    while not found:
        numdone = 0
        for path in cleanpaths:
            totaliters += 1
            maxiters = max(maxiters, iterations_since_progress)
            iterations_since_progress += 1
            #print("Trying", path)
            for move in path:
                r.sendline(move)
                s = r.recvline()
                if b"Moved" in s:
                    iterations_since_progress = 0
                    numdone += 1
                    #print("Ok!")
                elif b"collision" in s:
                    r.recvline() # Invalid
                    #print("Nope")
                    break
                else:
                    s = r.recvall()
                    print(s)
                    found = True
                    break
            if found: break
        if numdone == 0: break
        print("Done %d" % numdone)
    print(bin(solution), found)
    if found:
        print("Max", maxiters)
        print("Total", totaliters)
    r.close()
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

Copyright 2021 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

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

from pwn import *

charset = string.ascii_letters + string.digits + "{}_"

r = process(["python3", "filestore.py"])
r.sendline("store")
r.sendline("#"*16 + "X")
r.recvuntil("Stored")

def getquota():
    r.sendline("status")
    r.recvuntil("Quota:")
    s = r.recvline()
    return float(s.strip().split(b"kB")[0].decode())

quota = getquota()
flag = ""
while True:
    good = False
    for ch in charset:
        r.sendline("store")
        r.sendline(ch + flag + "#" * 16)
        r.recvuntil("Stored")
        q2 = getquota()
        diff = q2 - quota
        quota = q2
        if diff < 0.008:
            flag = ch + flag
            print(flag)
            good = True
            break
    if not good:
        break

print(quota)
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: solver

Run the documented solver script with challenge-specific values.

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

rom = "187 85 171 197 185 157 201 105 187 55 217 205 33 179 207 207 159 9 181 61 235 127 87 161 235 135 103 35 23 37 209 27 8 100 100 53 145 100 231 160 6 170 221 117 23 157 109 92 94 25 253 233 12 249 180 131 134 34 66 30 87 161 40 98 250 123 27 186 30 180 179 88 198 243 140 144 59 186 25 110 206 223 241 37 141 64 128 112 224 77 28"
rom = [int(c) for c in rom.split()]

def fib(n):
    a, b = 0, 1
    for i in range(n):
        a, b = b, a+b
    return a

multipliers, xors, exp = rom[:32], rom[32:64], rom[64:]
pref = 0
flag = ""
for i, e in enumerate(exp):
    this = e - pref
    pref = e

    this += 256
    this &= 255

    this ^= xors[i]
    this -= fib(i+1)
    this += 256
    this &= 255
    this *= pow(multipliers[i], -1, 256)
    this &= 255
    flag += chr(this)
print(flag)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `google/google-ctf`
- Path: `2018/quals/crypto-better-zip/src/solver.py`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2018/quals/crypto-better-zip/src/solver.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2019/finals/crypto-ofidiologist/solve/solve.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/crypto-H1/src/solver.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/hw-parking/src/solver.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/misc-filestore/challenge/solver.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/rev-cpp/challenge/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
