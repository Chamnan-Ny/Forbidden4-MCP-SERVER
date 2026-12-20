# 西小电银行

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14FB1ED9629CDF04`
> Repository: XDSEC/MoeCTF_2026
> Original path: writeups/Lo4pca/Crypto.md
> Source: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/writeups/Lo4pca/Crypto.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** MoeCTF 2026
**Difficulty:** 

## Description

Public moectf 2026 write-up for 西小电银行.

## Concept

Reproduce the documented solution for 西小电银行 and recover the flag.

## Objective

Reproduce the documented solution for 西小电银行 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

radare2, pycryptodome, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```py
from itertools import product
from hashlib import sha256
TAIL = ";risk=low;ok"
def serialize_record(record) -> bytes:
    text = (
        f"bank=XiXiaoDianBank;"
        f"branch={record['branch']};"
        f"serial={record['serial']};"
        f"card={record['card']};"
        f"pin={record['pin']};"
        f"user_id={record['user_id']}"
        f"{TAIL}"
    )
    return text.encode("utf-8")
def xor(a,b):
    return bytes([i^j for i,j in zip(a,b)])
record2=
plain=serialize_record(record2)
cipher=bytes.fromhex("")
key=xor(cipher,plain)[16:]
target=bytes.fromhex("")
print(xor(target[:len(key)],key))
user_id=""
salt=b""
for i in product('0123456789abcdef',repeat=4):
    candidate=''.join(i)
    if sha256(salt + b':' + (user_id+candidate).encode()).hexdigest()[:12]=="":
        print(user_id+candidate)
        break
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
from hashlib import shake_256
from operator import xor
p3 = 2^521 - 1
E = EllipticCurve(GF(p3), [1, 0])
order=E.order()
G = E(,)
Q = E(,)
factors=[]
dlogs=[]
#smooth attack
for fac in list(factor(order)):
    fac=pow(fac[0],fac[1])
    factors.append(fac)
    t = order // fac
    dlogs.append((t*Q).log(t*G))
h=crt(dlogs,factors)
assert h*G==Q
n = 
c = 
#二项式展开
if (c-1)%n==0:
    msg=((c-1)//n)%n
else:
    msg=((c+1)//n)%n
p1 = 
g = 4
LOWER = 2^72
WIDTH = 2^50
Fp = IntegerModRing(p1)
#Pollard's kangaroo
x = discrete_log(Fp(h), Fp(g), bounds=(LOWER, LOWER + WIDTH))
def int_to_bytes(value, size):
    return int(value).to_bytes(size, "big")
ct = bytes.fromhex("")
stream = shake_256(int_to_bytes(x, 16) + int_to_bytes(msg,16)).digest(len(ct))
print(bytes(xor(a, b) for a, b in zip(ct, stream)))
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** from Crypto.Util.number import *
cipher=
x0,x1,x2,x3,x4,x5=cipher
L = Matrix([
    [1, x1, x2, x3,x4,x5],
    [0, x0 , 0 , 0,0,0],
    [0, 0 , x0 , 0,0,0],
    [0, 0 , 0 , x0,0,0],
    [0, 0 , 0 , 0,x0,0],
    [0, 0 , 0 , 0,0,x0],
])
m0=L.LLL()[0][0]
e0=x0%m0
M=(x0-e0)//m0
flag=long_to_bytes(m0)
for i in range(1,len(cipher)):
    flag+=long_to_bytes((cipher[i]-(cipher[i]%M))//M)
print(flag)

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** #我的sagemath环境中没有pwntools
import socket
class Remote():
    def __init__(self,host:str,port:int):
        self.s=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.s.connect((host,port))
    def recvuntil(self,marker:str):
        data = b""
        marker=marker.encode()
        while marker not in data:
            data += self.s.recv(1)
        return data
    def sendline(self,content:str):
        self.s.sendall(content.encode() + b"\n")
    def sendlineafter(self,marker:str,content:str):
        self.recvuntil(marker)
        self.sendline(content)
    def recvline(self):
        return self.recvuntil("\n")
    def recvlines(self,num:int):
        return [self.recvline() for _ in range(num)]
    def close(self):
        self.s.close()
r=Remote("127.0.0.1",64776)
def query(x):
    r.sendlineafter(": ",'1')
    r.sendlineafter(": ",str(x))
    return int(r.recvline())
r.recvuntil("p = ")
p=int(r.recvline())
roots=[]
res=[]
N_EQS=10
for i in range(N_EQS):
    roots.append(random_prime(1<<255))
    res.append(query(roots[-1]))
P = PolynomialRing(ZZ,','.join(f'a{i}' for i in range(31+13)))
coeffs=list(P.gens())
eqs=[]
for i in range(N_EQS):
    eq=0
    for j,coeff in e

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```py
b = var('b0 b1 b2 b3 b4 b5')
def is_digit_string(value):
    return isinstance(value, str) and value.isdigit()
def pad_digits(text):    
    if not is_digit_string(text):
        raise ValueError("input must be a non-empty digit string")
    missing = (6 - len(text) % 6) % 6
    for value in range(1, missing + 1):
        text += str(value)
    return text
def symbolic_block_hash(block):
    expr = 0
    for i, ch in enumerate(block):
        d = int(ch)
        expr += (1 - 2*b[i]) * d
    return expr
def symbolic_hash_with_key(text):
    padded = pad_digits(text)
    total = 0
    group_index = 0
    for idx in range(0, len(padded), 6):
        block = padded[idx:idx+6]
        sign = 1 if group_index % 2 == 0 else -1
        total += sign * symbolic_block_hash(block)
        group_index += 1
    return total.expand()
print(symbolic_hash_with_key("124477011547"))
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```py
#省略Remote类
r=Remote("127.0.0.1",61194)
def query(x):
    r.sendlineafter(": ",'1')
    r.sendlineafter(": ",str(x))
    return int(r.recvline())
res=query(256)
coef = []
for i in range(31):
    coef.append(res % 256)
    res //= 256
r.sendlineafter(": ",str(int(''.join(str(c) for c in coef))))
print(r.recvlines(2))
```

## Source

- Repository: `XDSEC/MoeCTF_2026`
- Path: `writeups/Lo4pca/Crypto.md`
- Commit: `2142bcfa264b78022aeb44c6eb187a6e2956c071`
- URL: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/writeups/Lo4pca/Crypto.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
