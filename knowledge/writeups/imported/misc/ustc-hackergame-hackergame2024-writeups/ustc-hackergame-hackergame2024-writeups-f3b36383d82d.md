# solve4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62E3495B2FBA2D74`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Jemmy/关灯/solve4/solve.py
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/关灯/solve4/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

# m1 = [[0 for _ in range(n)] for _ in range(n)]

## Concept

# m1 = [[0 for _ in range(n)] for _ in range(n)]

## Objective

Use the documented solve4 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve4
- miscellaneous
- Python

## Tools

python, pwntools, pycryptodome, sage

## Phases

### analysis: Review the documented script

# m1 = [[0 for _ in range(n)] for _ in range(n)]

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve4

Run the documented solve4 script with challenge-specific values.

```python
from sage.all import *
from pwn import *
from tqdm import tqdm
from hashlib import sha256

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import zlib

n = 149

def getVector(v, rs=None):
    m0 = [[0 for _ in range(n)] for _ in range(n)]
    m1 = [[v[i * n + j] for j in range(n)] for i in range(n)]
    # m1 = [[0 for _ in range(n)] for _ in range(n)]

    for i in range(1, n + 1):
        m = [[0 for _ in range(n)] for _ in range(n)]
        r = rs[i - 1] if rs else [0 for _ in range(n * n)]
        r = [r[i * n: (i + 1) * n] for i in range(n)]
        for j in range(n):
            for k in range(n):
                v = m0[j][k] + m1[j][k] + r[j][k]
                if j > 0:
                    v += m1[j - 1][k]
                if j  0:
                    v += m1[j][k - 1]
                if k  0:
                    v += m1[j - 1][k]
                if j  0:
                    v += m1[j][k - 1]
                if k  str:
    data = base64.b64decode(data.encode('utf-8'))
    cipher = AES.new(key, AES.MODE_CBC, iv=data[:AES.block_size])
    decrypted_data = unpad(cipher.decrypt(
        data[AES.block_size:]), AES.block_size)
    decompressed_data = zlib.decompress(decrypted_data).decode('utf-8')
    return decompressed_data

def solve(question):
    global A
    question = [int(question[i]) for i in range(n ** 3)]
    question = [question[i * n**2: (i + 1) * n**2] for i in range(n)]

    v0 = [0 for _ in range(n * n)]
    r0 = getVector(v0, question)
    hint = get_hint(r0)

    result = getAnswer(hint, question)
    result = [str(result[i][j][k]) for i in range(n)
              for j in range(n) for k in range(n)]
    return ''.join(result)

prepare_hint()
local = False
if local:
    io = process(["python3", "lights.py"])
else:
    io = remote('{target_ip}', 10098)
    io.recvuntil(b'Please input your token: \n')
    io.sendline(
        b'1411:MEQCIAplFMrlOcSGiuyvXbD2viXkZel+YtLmOBzUXj48+rzXAiBrX2C/xRLIxhAn+TJYUsQtGEDzpleulEFWzyijebwTXA==')

io.recvuntil(b"Enter difficulty level (1~4): ")
io.sendline(b"4")
# io.recvuntil(b"Hint: ")
# hint = io.recvline().decode().strip()
encrypted_data = io.recvline().decode().strip()
io.recvuntil(
    b"Press [Enter] to reveal the decryption key and start the timer: ")
io.sendline()
key = bytes.fromhex(io.recvline().decode().strip())
question = decrypt_and_decompress(encrypted_data, key)

answer = solve(question)
# print('Answer', answer)
sha256_of_answer = hashlib.sha256(answer.encode('utf-8')).hexdigest()
io.recvuntil(b"Enter SHA-256 hash of your answer as soon as possible: ")
io.sendline(sha256_of_answer.encode())

io.recvuntil(b"Enter your answer: ")
io.sendline(answer.encode())
print(io.recvall())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Jemmy/关灯/solve4/solve.py`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/关灯/solve4/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
