# TeamItaly CTF 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA063F97DD736791`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: EllipticPizza/README.md
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/EllipticPizza/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

All italians have a secret key to order a special pizza at Sorbillo. It's impossible to fool them, you can't even read their conversations...

## Concept

All italians have a secret key to order a special pizza at Sorbillo. It's impossible to fool them, you can't even read their conversations...

## Objective

Reproduce the documented solution for TeamItaly CTF 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

python, pwntools, pycryptodome, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
from hashlib import sha256
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from pwn import process, remote
from rcrack import Untwister
import os
import warnings

# https://github.com/jack4818/Castryck-Decru-SageMath
# Thanks to all the people who contributed to this  = GF(p^2, modulus=x^2+1)
E_start = EllipticCurve(Fp2, [0,6,0,1,0])
two_i = generate_distortion_map(E_start)
P2 = E_start([689824709835763661212917891210192229166873119806353925*i + 2478485702646772354085217778801988934296596878299338050, 942903695767137584026537717052710977828250723819628138*i + 364625566770303975901492217768553886851432032784755076])
Q2 = E_start([2742917099100796602246115112758864407275043210045673210*i + 1224220368752701250142143989282248366644465532537779451, 3027039163506222584359297393447359222232947335466083600*i + 3169601705630822879781127309238868216961138055829555931])
P3 = E_start([3490059421151589241282844776547134156509060455350829321*i + 1794875097282666540523000574016315517012678449510183952, 3164937069244528012501785994511807136863378511336753997*i + 1615640198356510736828007505990397689903302760897759569])
Q3 = E_start([1359082117671312119351641025674270894687770763828316567*i + 1701631453787849568492693572465367443829807713991899911, 1743784037307975250157545016470187260457358261256646798*i + 2069327206845474638589006802971309729221166400917212890])

HOST = os.environ.get("HOST", "elliptic-pizza.challs.teamitaly.eu")
PORT = int(os.environ.get("PORT", 15012))
chall = remote(HOST, PORT)

def curve_from_str(curve_str: str):
    split_str = curve_str.split(" + ")
    a2 = eval(split_str[1].split('*x')[0])
    a4 = eval(split_str[2].split('*x')[0])
    a6 = eval(split_str[3].split()[0])
    if debug:
        print("a2 =", split_str[1].split('*x')[0])
        print("a4 =", split_str[2].split('*x')[0])
        print("a6 =", split_str[3].split()[0])
    E = EllipticCurve(Fp2, [0, a2, 0, a4, a6])
    return E

def point_from_str(point_str: str, E):
    split_str = point_str.split('(')[1].split(')')[0].split(" : ")
    x = eval(split_str[0])
    y = eval(split_str[1])
    return E([x, y])

def attack(EA, PA, QA, EB, PB, QB):
    x = PB.weil_pairing(QB, 2**a)
    base = P2.weil_pairing(Q2, 2**a)
    sol = log(x, base)
    assert base**sol == x
    sol = Zmod(2**a)(3**b)^-1*sol
    possible_bs = sol.nth_root(2,all=True)
    possible_bs = [possible_bs[0], possible_bs[2]]

    for hope in possible_bs:
        origin_PB = int(Zmod(2**a)(hope)^-1)*PB
        origin_QB = int(Zmod(2**a)(hope)^-1)*QB
        try:
            priv_B = CastryckDecruAttack(E_start, P2, Q2, EB, origin_PB, origin_QB, two_i, num_cores=1)
            j = compute_final_curve(EA, priv_B, PA, QA)
            shared = int(j.polynomial().coefficients()[0]).to_bytes(int(p).bit_length()//8 + 1, "big")
            key = sha256(shared).digest()
            print(f"{key.hex() = }")
            return priv_B, hope, key
        except:
            print("Nope")

# This is to split the numbers in the right format for the Untwister
def split_in_words(random_number, num_of_words):
    words = []
    for _ in range(num_of_words):
        words.append(bin(random_number & 0xffffffff)[2:].zfill(32))
        random_number >>= 32
    return words

def encrypt_message(plaintext, key):
    iv = os.urandom(16)
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    ciphertext = cipher.encrypt(pad(plaintext, AES.block_size))
    return iv.hex() + ciphertext.hex()

def decrypt_message(ciphertext, key):
    iv = ciphertext[:16]
    ciphertext = ciphertext[16:]
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)
    return plaintext.decode()

def decrypt_conversation(key):
    words = []
    chall.sendlineafter(b"> ", b'2')
    chall.recvline()
    for _ in range(29):
        for _ in range(3):
            chall.recvline()
        ciphertext = bytes.fromhex(chall.recvline().decode().split()[-1])
        plain = decrypt_message(ciphertext, key)
        ciphertext = bytes.fromhex(chall.recvline().decode().split()[-1])
        if plain == "Send me r: ":
            r = int(decrypt_message(ciphertext, key))
            words.extend(split_in_words(r, 8))
        else:
            for _ in range(8):
                words.append('?'*32)
        chall.recvline()
        words.append('?'*32)
    chall.recvline()
    return words

def get_words(words, key):
    while len([w for w in
```

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `EllipticPizza/README.md`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/EllipticPizza/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
