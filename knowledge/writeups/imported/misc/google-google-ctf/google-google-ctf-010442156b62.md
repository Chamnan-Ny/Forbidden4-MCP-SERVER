# crypto chunk norris

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46DF15DCC8C30116`
> Repository: google/google-ctf
> Original path: 2020/quals/crypto-chunk-norris/solve.py
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/crypto-chunk-norris/solve.py
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2020
**Difficulty:** 

## Description

Copyright 2024 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License. # changed the encryption function to return 64 bit integer

## Concept

Copyright 2024 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License. # changed the encryption function to return 64 bit integer

## Objective

Use the documented crypto chunk norris script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- crypto chunk norris
- miscellaneous
- Express
- Apache
- crypto yafm
- solve first
- solve second
- challenge
- Python

## Tools

file, gmpy2, pycryptodome, sympy, pwntools, python

## Phases

### analysis: Review the documented script

Copyright 2020 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: crypto chunk norris

Run the documented crypto chunk norris script with challenge-specific values.

```python
#Copyright 2020 Google LLC
#
#Licensed under the Apache License, Version 2.0 (the "License");
#you may not use this file except in compliance with the License.
#You may obtain a copy of the License at
#
#    https://www.apache.org/licenses/LICENSE-2.0
#
#    Unless required by applicable law or agreed to in writing, software
#    distributed under the License is distributed on an "AS IS" BASIS,
#    WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#    See the License for the specific language governing permissions and
#    limitations under the License.

import gmpy2
import sympy
from Crypto.Util.number import *

n = 0xab802dca026b18251449baece42ba2162bf1f8f5dda60da5f8baef3e5dd49d155c1701a21c2bd5dfee142fd3a240f429878c8d4402f5c4c7f4bc630c74a4d263db3674669a18c9a7f5018c2f32cb4732acf448c95de86fcd6f312287cebff378125f12458932722ca2f1a891f319ec672da65ea03d0e74e7b601a04435598e2994423362ec605ef5968456970cb367f6b6e55f9d713d82f89aca0b633e7643ddb0ec263dc29f0946cfc28ccbf8e65c2da1b67b18a3fbc8cee3305a25841dfa31990f9aab219c85a2149e51dff2ab7e0989a50d988ca9ccdce34892eb27686fa985f96061620e6902e42bdd00d2768b14a9eb39b3feee51e80273d3d4255f6b19
e = 0x10001
c = 0x6a12d56e26e460f456102c83c68b5cf355b2e57d5b176b32658d07619ce8e542d927bbea12fb8f90d7a1922fe68077af0f3794bfd26e7d560031c7c9238198685ad9ef1ac1966da39936b33c7bb00bdb13bec27b23f87028e99fdea0fbee4df721fd487d491e9d3087e986a79106f9d6f5431522270200c5d545d19df446dee6baa3051be6332ad7e4e6f44260b1594ec8a588c0450bcc8f23abb0121bcabf7551fd0ec11cd61c55ea89ae5d9bcc91f46b39d84f808562a42bb87a8854373b234e71fe6688021672c271c22aad0887304f7dd2b5f77136271a571591c48f438e6f1c08ed65d0088da562e0d8ae2dadd1234e72a40141429f5746d2d41452d916

a = 0xe64a5f84e2762be5
chunk_size = 64

a_inv = gmpy2.invert(a, 2**chunk_size)
ab = n % 2**chunk_size
abg = a_inv * ab * 2 % 2 ** chunk_size
xab = (n - (abg << chunk_size)) % 2**(chunk_size*2)

for x in sympy.divisors(xab):
  if x.bit_length() <= chunk_size and xab // x <= x:
    print('testing', hex(x))
    chunks = n.bit_length() // (chunk_size*2)
    p = 0
    a = x
    for i in range(chunks):
      p += a << (i * chunk_size)
      a = a * a_inv % 2**chunk_size
    if n % p == 0:
      print('factor found:', hex(p))
      q = n//p
      phi = (p-1)*(q-1)
      assert gmpy2.gcd(e, phi) == 1
      d = gmpy2.invert(e, phi)
      print(long_to_bytes(pow(c, d, n)))
      break
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: crypto yafm

Run the documented crypto yafm script with challenge-specific values.

```python
#Copyright 2020 Google LLC
#
#Licensed under the Apache License, Version 2.0 (the "License");
#you may not use this file except in compliance with the License.
#You may obtain a copy of the License at
#
#    https://www.apache.org/licenses/LICENSE-2.0
#
#    Unless required by applicable law or agreed to in writing, software
#    distributed under the License is distributed on an "AS IS" BASIS,
#    WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#    See the License for the specific language governing permissions and
#    limitations under the License.

import heapq
from Crypto.Util.number import *
from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA

from pwn import *

def CheckLowHammingWeight(n, cutoff = 2500, maxsteps = 10**6):
  """Tries to factor n assuming that the factors have a low Hamming weight.

  This algorithm is loosly based on crackpot claims that the bit
  patterns for the prime factors can be derived from the bit pattern
  of the product. This doesn't work for general integers, but may
  work if n is the product of two factors with a small Hamming weight.

  Args:
      n: the modulus to test
      cutoff: the number or steps after which the search is abandoned if
           no promissing branch has been found. The default of 2500 means that
           the function takes about 100 ms when n is not a product of factors
           with a low Hamming weight.
      maxsteps: an upper bound on the maximal number of steps. The default
           value 10**6 means that the search spends about 20 seconds before
           giving up. A value of 10**7 is the largest value tested with
           64 GB of memory.
  Returns:
      A tuple (weak, factors), where the value weak is True if the modulus
      is (probably) weak, and a list of factors that were found.
      The test can fail even if no factors were found. This happens when
      the search finds a partial factorization with unusually low
      Hamming weight. E.g., the following cases can be detected without
      finding a factorization:
         * the Hamming weight of the factors is close to the bound that
           can be factored. E.g. products of two 1024-bit primes with
           Hamming weight 96 often require 10**7 or more steps to factor.
         * only the most significant bits of the factors have a small
           Hamming weight. The key may still be weak because other methods
           such as Coppersmith may be used to find the least significant bits.
         * the primes are not of equal size. The search will still find
           partial factorizations with low Hamming weight, but fail to factor n.
         * the search spends a lot of time with false positives. The product
           of two factors of very low Hamming weight often has other partial
           factorizations with low Hamming weight.
  """

  def Heuristic(hamming_weight, rem_size):
    """The heuristic used for the search.

    The heuristc (in particular the factor 5) has been determined
    experimentally. Using a factor 5 in this heuristic allows to factor
    some 2048 bit products where each of the 1024-bit factors has a Hamming
    weight 96. The factor 5 has the property that the heuristic of correct
    guesses are expected to slowly decrease with more bits of the factors
    guessed, while the heuristic of incorrect guesses are slowly increasing.

    Args:
      hamming_weight: the Hamming weight of the partial factors p0 and q0
      rem_size: (n - (p0 > bit.
  #   q0: a guess for the msbs of q, i.e., the value q >> bit.
  heap = []

  def Push(p0, q0, hw, bit, rem_size):
    """Computes the heuristic and pushes the values into the priority queue.

    Args:
      p0: a partial factor.
      q0: a partial factor.
      hw: the sum of the Hamming weights of p0 and q0
      bit: the number of bits that are still to guess.
      rem_size: (n - (p = threshold_cutoff:
        break

    v, hw, bit, p, q = heapq.heappop(heap)
    if v = 1:
      p > (2 * bit)
      for dp, dq in ((0, 1), (1, 0), (1, 1)):
        # min = pq + p, pq + q, pq + p + q + 1
        p0 = p + dp
        q0 = q + dq
        # The algorithm guesses at this point that the factors of n are
        # in the range [p0  0:
          break
  potentially_weak = minv >> ")
for i in range(100):
  p.sendline("1")
  pk = RSA.importKey(p.recvuntil("\n\n"))
  res = p.recvuntil(">>> ")

  p.sendline("2")
  ciphertext = long_to_bytes(int(p.recvuntil("\n\n"), 16))

  res, factors = CheckLowHammingWeight(pk.n)
  if res and factors:
    p, q = factors
    d = inverse(pk.e, (p-1)*(q-1))
    key = RSA.construct((pk.n, pk.e, d))
    cipher = PKCS1_OAEP.new(key)
    print(cipher.decrypt(ciphertext))
    break
  else:  
    print("Retrying...") 

  res = p.recvuntil(">>> ")
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

Copyright 2020 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  http://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License. #r = remote("{target_ip}", 1337)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve first

Run the documented solve first script with challenge-specific values.

```python
# Copyright 2020 Google LLC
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

from pwn import *
from collections import Counter
import string

context.log_level = "ERROR"

def timeit(password):
    #r = remote("{target_ip}", 1337)
    r = process(["simavr/examples/board_simduino/obj-x86_64-linux-gnu/simduino.elf", "avr/code_server.hex"])

    r.send("\nagent\n"+password+"\n")
    r.recvline()
    r.recvline()
    r.recvline()
    r.recvline()
    r.recvline()
    r.recvline()
    s = r.recvline()
    r.close()
    return int(s.split()[1][:-2])

password = ["~"] * 50
time0 = timeit("".join(password))
for i in range(50):
    longest = float("-inf")
    cc = None
    baseline = []
    for j in range(25):
        baseline.append(timeit("".join(password)))
    most = Counter(baseline).most_common(1)[0][0]
    print(most)

    for c in range(33, 127):
        password[i] = chr(c)
        times = []
        while len(times)  longest:
            longest = time
            cc = c

    password[i] = chr(cc)
    print("".join(password))
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

Copyright 2020 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  http://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve second

Run the documented solve second script with challenge-specific values.

```python
# Copyright 2020 Google LLC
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

from pwn import *
import random
import string

context.log_level = "ERROR"
firstpass = "doNOTl4unch_missi1es!"

i = 0
while True:
    print(i)
    i += 1
    arr = ["agent\n" + firstpass[:random.randint(0, len(firstpass))]
            + "a" * random.randint(1, 50) + "\n"
            for _ in range(20)]
    data = "\n" + "".join(arr) + "agent\n" + firstpass + "\n" + "2\n" * 200 + "4\n"
    
    r = process(["simavr/examples/board_simduino/obj-x86_64-linux-gnu/simduino.elf", "avr/code_server.hex"])
    r.send(data)
    s = r.recvall()
    r.close()
    if b"FLAG" in s:
        print("Good")
        print("---")
        print(data)
        print("---")
        open("exploit", "w").write(data)
        break
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

Copyright 2024 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```python
# Copyright 2024 Google LLC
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

import ast
import socket
from Crypto.Random import random
import hashlib
from rich.progress import track
from ecdsa.curves import NIST256p
from ecdsa.numbertheory import jacobi, square_root_mod_prime
from ecdsa.ellipticcurve import Point

curve = NIST256p.curve

def H(id):
    a, b, p = curve.a(), curve.b(), curve.p()

    hash = hashlib.sha256(f'id={id}'.encode()).digest()
    x = int.from_bytes(hash, 'big')

    while True:
        y2 = (x**3 + a*x + b) % p
        if jacobi(y2, p) == 1: break
        x += 1

    y = square_root_mod_prime(y2, p)
    return Point(curve, x, y)

class BlindersAPI:
    def __init__(self, host, port):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((host, port))
        s.settimeout(10)
        self.s = s

    def recvline(self):
        output = []
        while True:
            c = self.s.recv(1)
            if c == b'' or c == b'\n': break
            output.append(c)
        return b''.join(output)

    def handle(self, eid):
        self.s.send(f'handle {eid.x()} {eid.y()}\n'.encode())
        eids = ast.literal_eval(self.recvline().decode())
        deid = ast.literal_eval(self.recvline().decode())
        return [Point(curve, *eid) for eid in eids], Point(curve, *deid)

    def submit(self, S):
        sorted_S = sorted(S)
        hash = hashlib.sha256(','.join(map(str, sorted_S)).encode()).hexdigest()
        self.s.send(f'submit {hash}\n'.encode())
        return self.recvline().decode()
    
    def final(self):
        return self.recvline().decode()

# Implements the client side of Blinders
class BlindersClient:
    def __init__(self, api):
        self.api = api

    def query(self, id):
        # 1.1. Generate a random key R
        r = random.randrange(q)
        r_inverse = int(pow(r, -1, q))
        # 1.2. Compute encrypted identified eid = H(id)^R
        eid = H(id) * r
        # 1.3. Send eid to P2
        server_eids, deid = self.api.handle(eid)
        
        # 3.1. Compute eid' = deid^(1/R)
        new_eid = deid * r_inverse
        # If eid' = eidi for any i = 1, ..., n, return S = {id}
        # Otherwise return S = {}.
        return new_eid in server_eids
    
    def submit(self, S: list[str]):
        return self.api.submit(S)

    def final(self) -> str:
        return self.api.final()

def attempt(api):
    eid = sum([H(j + 0) for j in range(0, 256, 2)], start=NIST256p.generator*0)
    server_eids_0, deid_0 = api.handle(eid)

    eid = sum([H(j + 1) for j in range(0, 256, 2)], start=NIST256p.generator*0)
    server_eids_1, deid_1 = api.handle(eid)

    for x in range(256):
        S = list(range(256))
        S.remove(x)

        if x % 2 == 1:
            # an odd number is removed, i.e., [0, 2, ..., 254] ⊆ S
            # idxs are the indices of [0, 2, ..., 254] in S
            idxs = [S.index(x) for x in range(0, 256, 2)]
            if sum([server_eids_0[idx] for idx in idxs], start=NIST256p.generator*0) == deid_0: break
        else:
            # an even number is removed, i.e., [1, 3, ..., 255] ⊆ S
            # idxs are the indices of [1, 3, ..., 255] in S
            idxs = [S.index(x) for x in range(1, 256, 2)]
            if sum([server_eids_1[idx] for idx in idxs], start=NIST256p.generator*0) == deid_1: break
    else:
        assert False, 'skill issue'

    assert api.submit(S) == 'OK!'

def main():
    api = BlindersAPI('localhost', 1337)
    api.recvline()

    for _ in track(range(16)): attempt(api)

    print(api.final())

if __name__ == '__main__':
    main()
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```python
# Copyright 2024 Google LLC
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

class RemoteChall:
    def __init__(self, host_port=None):
        if host_port:
            self.rem = remote(*host_port)
        else:
            self.rem = process("python3 chall.py", shell=True)
        self.rem.recvuntil(b"Get the flag\n")

    def get_challenge(self):
        self.rem.sendline(b"1")
        data = self.rem.recvuntil(b"Get the flag\n")
        hex_data=re.search(b'([0-9a-f]+)\n', data)[1]
        return bytes.fromhex(hex_data.decode())

    def decrypt(self, pt):
        self.rem.sendline(b"2")
        self.rem.sendline(pt.hex().encode())
        # breakpoint()
        data = self.rem.recvuntil(b"Get the flag\n")
        hex_data=re.search(b'([0-9a-f]+)\n', data)[1]
        # breakpoint()
        return bytes.fromhex(hex_data.decode())

    def get_flag(self, guess):
        self.rem.sendline(b"3")
        self.rem.sendline(guess.hex().encode())
        print(self.rem.recvall().decode())

from collections import Counter

rem = RemoteChall(('localhost', 1337))
chal_enc = rem.get_challenge()
num_blocks = len(chal_enc)//8

seen = [Counter() for i in range(num_blocks)]

for k in range(2):
    enc_not = bytearray(chal_enc)
    for i in range(k, num_blocks, 2):
        for j in range(8):
            enc_not[i * 8 + j] ^= 255

    for i in range(64):
        dd = bytearray(rem.decrypt(enc_not))
        for i in range(k, num_blocks, 2):
            chunk = bytes(dd[i * 8 + j] ^ 255 for j in range(8))
            seen[i][chunk] += 1

chall_dec = b''.join(i.most_common(1)[0][0] for i in seen)
rem.get_flag(chall_dec)
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

Copyright 2024 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License. # changed the encryption function to return 64 bit integer

**Expected:** The script's inputs and assumptions match the target.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```python
# Copyright 2024 Google LLC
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

from collections import defaultdict
from functools import cache
import itertools
from rich.progress import track
from pwn import *

from chall import IDEA

def split_chunks(num_64):
    # changed the encryption function to return 64 bit integer
    return (num_64 >> 48)&0xffff, (num_64 >> 32)&0xffff, (num_64 >> 16)&0xffff, num_64&0xffff

class RemoteChall:
    def __init__(self, host_port=None):
        if host_port:
            self.rem = remote(*host_port)
        else:
            self.rem = process("python3 chall.py", shell=True)
        self.rem.recvuntil(b"Get balance\n")
        self.oracle_count = 0
        self.bit_flips = 0

    def enc(self, m):
        self.oracle_count += 1
        self.rem.sendline(b"1")
        self.rem.sendline(hex(m).encode())
        data = self.rem.recvuntil(b"Get balance\n")
        ct = int(re.search(b'\(hex\) text: (\d+)\n',data)[1])
        return split_chunks(ct)

    def switch_key(self, mask):
        self.bit_flips += mask.bit_count()
        self.rem.sendline(b"2")
        self.rem.sendline(hex(mask).encode())
        data = self.rem.recvuntil(b"Get balance\n")

    def get_balance(self):
        self.rem.sendline(b"4")
        data = self.rem.recvuntil(b"Get balance\n")
        return int(re.search(b'Credits Remaining: (\d+)\n',data)[1])

    def get_flag(self, guess):
        self.rem.sendline(b"3")
        self.rem.sendlineafter(b'key_guess: ', hex(guess).encode())
        return self.rem.recvall().decode().strip()

BIT_INDEXES_LIST = [
    list(range(127, 112-1, -1)),
    list(range(111,  96-1, -1)),
    list(range( 95,  80-1, -1)),
    list(range( 79,  64-1, -1)),
    list(range( 63,  48-1, -1)),
    list(range( 47,  32-1, -1)),
    list(range( 31,  16-1, -1)),
    list(range( 15,   0-1, -1)),

    list(range(102,  87-1, -1)),
    list(range( 86,  71-1, -1)),
    list(range( 70,  55-1, -1)),
    list(range( 54,  39-1, -1)),
    list(range( 38,  23-1, -1)),
    list(range( 22,   7-1, -1)),
    list(range(  6,   0-1, -1)) + list(range(127, 119-1, -1)),
    list(range(118, 103-1, -1)),

    list(range( 77,  62-1, -1)),
    list(range( 61,  46-1, -1)),
    list(range( 45,  30-1, -1)),
    list(range( 29,  14-1, -1)),
    list(range( 13,   0-1, -1)) + list(range(127, 126-1, -1)),
    list(range(125, 110-1, -1))
]

class IDEAPartialKey:
    def __init__(self):
        self.bits = [None for _ in range(128)]
    
    # return a tuple of length 16 indicating the indexes of the bits
    def __subkey_bit_indexes(self, round: int, index: int) -> list[int]:
        real_index = 6*(round-1) + (index-1)
        return BIT_INDEXES_LIST[real_index]

    def subkey(self, round: int, index: int) -> int:
        bit_indexes = self.__subkey_bit_indexes(round, index)
        # The subkey is not deterministic
        subkey_bits = [self.bits[idx] for idx in bit_indexes]
        if any([b is None for b in subkey_bits]): return None
        return sum(b>i) & 1):
                return False
            self.bits[bit_indexes[15-i]] = (subkey>>i) & 1
        return True

    def subkeys(self, round: int, index: int) -> list[int]:
        subkeys = []
        for subkey_bits in itertools.product(
            *[
                [self.bits[idx]] if self.bits[idx] is not None else [0, 1]
                for idx in self.__subkey_bit_indexes(round, index)
            ]
        ):
            subkeys.append(sum([b>i) & 1):
                return False
            self.bits[i] = (key>>i) & 1
        return True

    @property
    def keys(self):
        for key_bits in itertools.product(
            *[
                [self.bits[idx]] if self.bits[idx] is not None else [0, 1]
                for idx in range(128)
            ]
        ):
            yield sum(b 16:
            print(f"Too many candidates. Let's skip this attempt...")
            rem.rem.close()
            return False

    assert len(candidate_key_list) == 1
    pk, = candidate_key_list
    key = pk.key
    print(f'Key recovered: {hex(key)}')
    
    flag = rem.get_flag(key)
    print(f'{flag = }')
    return True

def main():
    while not attempt(): continue

if __name__ == '__main__':
    main()
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

Copyright 2024 Google LLC  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at  https://www.apache.org/licenses/LICENSE-2.0  Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License. r = remote("localhost", int(sys.argv[1]))

**Expected:** The script's inputs and assumptions match the target.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```python
# Copyright 2024 Google LLC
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

from Cryptodome.Cipher import AES

r = process(["python3", "chal.py"])
#r = remote("localhost", int(sys.argv[1]))

r.recvuntil(b"run command (e.g. 'run ")

encrypted_echo = bytes.fromhex(r.recvline().split(b"'")[0].decode())

r.sendline(("encrypt ls " + "ą" * 13).encode())
r.recvuntil(b"Encrypted command: ")
line = r.recvline().strip()
r.sendline(b"run " + line)
r.recvuntil(b"Output: ls: cannot access ")
line = r.recvuntil(b": No such file or directory").rsplit(b":", 1)[0]

import subprocess
# parse bash string...
cmd = b"echo -n " + line
print("cmd", cmd)
out = subprocess.check_output(["bash", "-c", cmd])

print("bash string", out)
key = [0, 0, 0] + [0x52 ^ o for o in out]

print("key (no first bytes)", bytes(key))

found = False
# Cheating for speedy healthcheck, normally we would start from zero.
for a in range(76, 256):
  if found: break
  print(a)
  key[0] = a
  for b in range(256):
    if found: break
    key[1] = b
    for c in range(256):
      key[2] = c
      cipher = AES.new(bytes(key), AES.MODE_ECB)
      pt = cipher.decrypt(encrypted_echo)
      if pt.startswith(b'echo'):
        print("plaintext", pt)
        found = True
        break

print("full key", bytes(key))

cmd = b"echo ;cat /flag"
cmd += b"\x00" * (16-len(cmd))
cipher = AES.new(bytes(key), AES.MODE_ECB)
ct = cipher.encrypt(cmd).hex()

r.sendline(b"run " + ct.encode())
r.recvuntil(b"Output:")
out = r.recvuntil(b"What do")
flag = out.splitlines()[1].decode()

r.sendline(b"exit")
r.recvall()

print("Flag:", flag)

assert flag.startswith("<REDACTED_FLAG>")
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `google/google-ctf`
- Path: `2020/quals/crypto-chunk-norris/solve.py`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/crypto-chunk-norris/solve.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/crypto-yafm/solve.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/hardware-avr/src/solve_first.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/hardware-avr/src/solve_second.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/crypto-blinders/challenge/solve.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/crypto-desfunctional/challenge/solve.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/crypto-idea/challenge/solve.py
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/pwn-encrypted-runner/challenge/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
