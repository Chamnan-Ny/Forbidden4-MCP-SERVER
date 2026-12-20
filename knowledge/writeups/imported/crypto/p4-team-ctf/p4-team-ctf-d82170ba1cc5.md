# dam

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB1DEB0933AB4614`
> Repository: p4-team/ctf
> Original path: 2016-09-09-asis-final/dam/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-09-asis-final/dam/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2016 09 09 Asis Final
**Difficulty:** 

## Description

ENG PL In the task we get access to a service providing some form of encryption. The server challenges us for a PoW before we can interact, so first we had to solve the PoW, but it was the same as for some others tasks (prefix for string giving some hash value). After beating the PoW we could query the server for encryption code, key generation code, encrypted flag with current session key, current public session key and we could also encrypt something. The encryption code is: It looked very much like Paillier Cryptosystem so a little googling told us that this is actually a generalized version known as Damgård–Jurik Cryptosystem: https://en.wikipedia.org/wiki/Damgård–Jurik_cryptosystem It l

## Concept

ENG PL In the task we get access to a service providing some form of encryption. The server challenges us for a PoW before we can interact, so first we had to solve the PoW, but it was the same as for some others tasks (prefix for string giving some hash value). After beating the PoW we could query the server for encryption code, key generation code, encrypted flag with current session key, current public session key and we could also encrypt something. The encryption code is: It looked very much like Paillier Cryptosystem so a little googling told us that this is actually a generalized version known as Damgård–Jurik Cryptosystem: https://en.wikipedia.org/wiki/Damgård–Jurik_cryptosystem It l

## Objective

Reproduce the documented solution for dam and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Dam (Crypto, 277p)
- Dam (Crypto, 277p) (command 2)
- Dam (Crypto, 277p) (command 3)

## Tools

python, gmpy2

## Phases

### analysis: Dam (Crypto, 277p)

ENG PL In the task we get access to a service providing some form of encryption. The server challenges us for a PoW before we can interact, so first we had to solve the PoW, but it was the same as for some others tasks (prefix for string giving some hash value). After beating the PoW we could query the server for encryption code, key generation code, encrypted flag with current session key, current public session key and we could also encrypt something. The encryption code is: It looked very muc

```python
def encrypt(msg, pubkey):
    n, g, u = pubkey
    u += 1
    r = getRandomRange(1, n ** u - 1)
    enc = pow(g, msg, n ** u) * pow(r, n ** u, n ** u) % n ** u
    return enc
```

### analysis: Dam (Crypto, 277p) (command 2)

ENG PL In the task we get access to a service providing some form of encryption. The server challenges us for a PoW before we can interact, so first we had to solve the PoW, but it was the same as for some others tasks (prefix for string giving some hash value). After beating the PoW we could query the server for encryption code, key generation code, encrypted flag with current session key, current public session key and we could also encrypt something. The encryption code is: It looked very muc

```python
def get_keypair(kbit, u):
    l = getRandomRange(kbit >> 4, kbit)
    p = long(gmpy.next_prime(2 << l))
    q = long(getPrime(kbit - l - 1))
    n = p * q
    d = (p - 1) * (q - 1) / GCD(p - 1, q - 1)
    r = getRandomRange(1, n - 1)
    while True:
        t = getRandomRange(1, n - 1)
        if GCD(t, n) == 1:
            break
    g = pow(n + 1, t, n ** (u + 1)) * r % n ** (u + 1)
    pubkey = (n, g, u)
    privkey = (n, d)
    return pubkey, privkey
```

### analysis: Dam (Crypto, 277p) (command 3)

ENG PL In the task we get access to a service providing some form of encryption. The server challenges us for a PoW before we can interact, so first we had to solve the PoW, but it was the same as for some others tasks (prefix for string giving some hash value). After beating the PoW we could query the server for encryption code, key generation code, encrypted flag with current session key, current public session key and we could also encrypt something. The encryption code is: It looked very muc

```python
import codecs
import hashlib
import re
import socket
import itertools
import string
from time import sleep

def recvuntil(s, tails):
    data = ""
    while True:
        for tail in tails:
            if tail in data:
                return data
        data += s.recv(1)

def proof_of_work(s):
    data = recvuntil(s, ["Enter X:"])
    x_suffix, hash_prefix = re.findall("X \+ \"(.*)\"\)\.hexdigest\(\) = \"(.*)\.\.\.\"", data)[0]
    len = int(re.findall("\|X\| = (.*)", data)[0])
    print(data)
    print(x_suffix, hash_prefix, len)
    for x in itertools.product(string.ascii_letters + string.digits, repeat=len):
        c = "".join(list(x))
        h = hashlib.sha512(c + x_suffix).hexdigest()
        if h.startswith(hash_prefix):
            return c

def grab_data(s):
    s.sendall("G\n")  # get public key
    sleep(1)
    public = recvuntil(s, "\n") + recvuntil(s, "\n")
    s.recv(99999)
    s.sendall("S\n")  # get flag
    sleep(1)
    encflag = recvuntil(s, "\n")
    s.recv(99999)
    return public, encflag

def main():
    while True:
        try:
            url = "dam.asis-ctf.ir"
            port = 34979
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((url, port))
            x = proof_of_work(s)
            print(x)
            s.sendall(x + "\n")
            sleep(2)
            data = s.recv(9999)
            print(data)
            public, encflag = grab_data(s)
            with codecs.open("data.txt", "a") as keys_data:
                keys_data.write(public)
                keys_data.write(encflag + "\n")
        except:
            pass

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-09-09-asis-final/dam/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-09-asis-final/dam/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
