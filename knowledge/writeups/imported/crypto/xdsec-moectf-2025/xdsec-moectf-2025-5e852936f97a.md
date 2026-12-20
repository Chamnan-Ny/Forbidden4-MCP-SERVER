# 半^3)部电台

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8F8F2D3DB33D874B`
> Repository: XDSEC/MoeCTF_2025
> Original path: writeups/lo4pca/Crypto/(半^3)部电台.md
> Source: https://github.com/XDSEC/MoeCTF_2025/blob/da9e708029f4666da270064c5776ddd29c61dd6f/writeups/lo4pca/Crypto/(半^3)部电台.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** MoeCTF 2025
**Difficulty:** 

## Description

Public moectf 2025 write-up for 半^3)部电台.

## Concept

Public moectf 2025 write-up for 半^3)部电台.

## Objective

Reproduce the documented solution for 半^3)部电台 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

radare2, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
𝐿1=𝑅0
𝑅1=𝐿0⊕𝐹(𝑅0,𝐾0)

𝐿2=𝑅1=𝐿0⊕𝐹(𝑅0,𝐾0)
𝑅2=𝐿1⊕𝐹(𝑅1,𝐾1)=𝐿1⊕𝐹(𝐿0⊕𝐹(𝑅0,𝐾0),𝐾1)

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
𝐹(𝑅0,𝐾0)=𝐿2⊕𝐿0
𝐹(𝑅1,𝐾1)=𝑅2⊕𝑅0

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```py
from Crypto.Util.number import *
from itertools import product
#省略8个S盒，IP，P和E表
S = [S1, S2, S3, S4, S5, S6, S7, S8]
P_inv=[P.index(i) + 1 for i in range(1, 33)]
IP_inv = [IP.index(i) + 1 for i in range(1, 65)]
def xor(a,b):
    return ''.join(str(int(a[i]) ^ int(b[i])) for i in range(len(a)))
def apply(a,table):
    return ''.join(a[i - 1] for i in table)
def inv_IP(a):
    return ''.join(a[i - 1] for i in IP_inv)
def inv_P(a):
    return ''.join(a[i - 1] for i in P_inv)
def to_bin(text):
    bin_text = ''.join([bin(byte)[2:].zfill(8) for byte in text])
    padded_len = (64 - (len(bin_text) % 64)) % 64
    return bin_text + '0' * padded_len
def split(bin_text):
    return [bin_text[i * 64:(i + 1) * 64] for i in range(0, len(bin_text) // 64)]
flag=
m=
c=
c=long_to_bytes(c)
m=long_to_bytes(m)
flag=long_to_bytes(flag)
splitted_m=split(to_bin(m))
splitted_flag=split(to_bin(flag))
split_c=split(to_bin(c))
possible_keys=[[] for _ in range(2)]
def brute(res,R_expanded,idx):
    R_groups=[[] for _ in range(8)]
    for j in range(8):
        int_res=int(res[j*4:j*4+4],2)
        for row in range(4):
            col=bin(S[j][16*row:16*row+16].index(int_res))[2:].zfill(4)
            row=bin(row)[2:].zfill(2)
            R_groups[j].append(row[0]+col+row[1])
    for comb in product(*R_groups):
        possible_keys[idx].append(xor(''.join(comb),R_expanded))
block=split_c[0]
m_block=apply(splitted_m[0],IP)
init_L, init_R = m_block[:32], m_block[32:]
c_block = apply(block,IP)
L2, R2 = c_block[32:], c_block[:32] #因为最后得到的t = R + L
brute(inv_P(xor(L2, init_L)),apply(init_R,E),0)
brute(inv_P(xor(R2, init_R)),apply(L2,E),1)
def F(R,k):
    R_expanded = ''.join(R[i - 1] for i in E)
    R_xor = [str(int(R_expanded[i]) ^ int(k[i])) for i in range(48)]
    R_groups = [R_xor[i:i + 6] for i in range(0, 48, 6)]
    res = ''
    for i in range(8):
        row = int(R_groups[i][0] + R_groups[i][5], base=2)
        col = int(''.join(R_groups[i][1:5]), base=2)
        int_res = S[i][16 * row + col]
        res += bin(int_res)[2:].zfill(4)
    return ''.join(res[i - 1] for i in P)
def brute_k1(possible_keys,L2,R2,expected_R0):
    keys=set()
    for k1 in possible_keys:
        res=xor(R2,F(L2,k1))
        if res==expected_R0 and k1 not in keys:
            keys.add(k1)
    return keys
def brute_k0(possible_keys,L2,expected_R0,expected_L0):
    keys=set()
    for k0 in possible_keys:
        res=xor(L2,F(expected_R0,k0))
        if res==expected_L0 and k0 not in keys:
            keys.add(k0)
    return keys
print("Finish gathering possible keys")
print("Finding k1 now")
keys=set(possible_keys[1])
for i in range(1,len(splitted_m)):
    test_block=apply(split_c[i],IP)
    L2,R2=test_block[32:], test_block[:32]
    candidates=brute_k1(keys,L2,R2,apply(splitted_m[i],IP)[32:])
    if len(candidates)==0:
        continue
    keys&=candidates
    if len(keys)==1:
        break
k1=keys.pop()
print(f"{k1=}")
print("Finding k0 now")
keys=set(possible_keys[0])
for i in range(1,len(splitted_m)):
    test_block=apply(split_c[i],IP)
    L2=test_block[32:]
    candidates=brute_k0(keys,L2,apply(splitted_m[i],IP)[32:],apply(splitted_m[i],IP)[:32])
    if len(candidates)==0:
        continue
    keys&=candidates
    if len(keys)==1:
        break
k0=keys.pop()
print(f"{k0=}")
def decrypt(k0,k1,block):
    block=apply(block,IP)
    L2, R2 = block[32:], block[:32]
    R0=xor(R2,F(L2,k1))
    L0=xor(L2,F(R0,k0))
    return inv_IP(L0+R0)
flag=''
for i in range(len(splitted_flag)):
    flag+=decrypt(k0,k1,splitted_flag[i])
message=long_to_bytes(int(flag,2)).decode()
print(message)
flag=''
for i in range(len(message)-1):
    if message[i+1]=='.':
        flag+=message[i]
print(flag)
```

## Source

- Repository: `XDSEC/MoeCTF_2025`
- Path: `writeups/lo4pca/Crypto/(半^3)部电台.md`
- Commit: `da9e708029f4666da270064c5776ddd29c61dd6f`
- URL: https://github.com/XDSEC/MoeCTF_2025/blob/da9e708029f4666da270064c5776ddd29c61dd6f/writeups/lo4pca/Crypto/(半^3)部电台.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
