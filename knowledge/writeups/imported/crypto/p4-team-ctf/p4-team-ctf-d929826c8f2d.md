# ppc 70

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FAC6C4E211EAF82A`
> Repository: p4-team/ctf
> Original path: 2016-02-20-internetwache/ppc_70/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/ppc_70/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2016 02 20 Internetwache
**Difficulty:** 

## Description

Description: Math is used in cryptography, but someone got this wrong. Can you still solve the equations? Hint: You need to encode your answers. ENG PL Server sends input as: Hi, I like math and cryptography. Can you talk to me?! Level 1.: {target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip} And we are also given the encryption code: The goal is to decrypt the task, solve it and then send encrypted answer. First we split the encryption into two functions (one loop in each) and then wrote decryption for each one of them. We replaced constants like (2<<4) for their numeric values for readibility. First part of the encryption function takes each character of t

## Concept

Description: Math is used in cryptography, but someone got this wrong. Can you still solve the equations? Hint: You need to encode your answers. ENG PL Server sends input as: Hi, I like math and cryptography. Can you talk to me?! Level 1.: {target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip} And we are also given the encryption code: The goal is to decrypt the task, solve it and then send encrypted answer. First we split the encryption into two functions (one loop in each) and then wrote decryption for each one of them. We replaced constants like (2<<4) for their numeric values for readibility. First part of the encryption function takes each character of t

## Objective

Reproduce the documented solution for ppc 70 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- A numbers game II (PPC/Crypto, 70p)
- A numbers game II (PPC/Crypto, 70p) (command 2)
- A numbers game II (PPC/Crypto, 70p) (command 3)

## Tools

python, strings

## Phases

### analysis: A numbers game II (PPC/Crypto, 70p)

Description: Math is used in cryptography, but someone got this wrong. Can you still solve the equations? Hint: You need to encode your answers. ENG PL Server sends input as: Hi, I like math and cryptography. Can you talk to me?! Level 1.: {target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip} And we are also given the encryption code: The goal is to decrypt the task, solve it and then send encrypted answer. First we split the encryption into two functions (one l

```python
def encode(self, eq):
        out = []
        for c in eq:
            q = bin(self._xor(ord(c),(2<<4))).lstrip("0b")
            q = "0" * ((2<<2)-len(q)) + q
            out.append(q)
        b = ''.join(out)
        pr = []
        for x in range(0,len(b),2):
            c = chr(int(b[x:x+2],2)+51)
            pr.append(c)
        s = '.'.join(pr)
        return s
```

### analysis: A numbers game II (PPC/Crypto, 70p) (command 2)

Description: Math is used in cryptography, but someone got this wrong. Can you still solve the equations? Hint: You need to encode your answers. ENG PL Server sends input as: Hi, I like math and cryptography. Can you talk to me?! Level 1.: {target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip} And we are also given the encryption code: The goal is to decrypt the task, solve it and then send encrypted answer. First we split the encryption into two functions (one l

```python
def encode1(eq):
    out = []
    for c in eq:
        q = bin((ord(c) ^ 32)).lstrip("0b")
        q = "0" * (8 - len(q)) + q
        out.append(q)
    b = ''.join(out)
    return b

def decode1(b):
    result = []
    for i in range(0, len(b), 8):
        q = b[i:i + 8]
        q = chr(int(q, 2) ^ 32)
        result.append(q)
    return "".join(result)
```

### analysis: A numbers game II (PPC/Crypto, 70p) (command 3)

Description: Math is used in cryptography, but someone got this wrong. Can you still solve the equations? Hint: You need to encode your answers. ENG PL Server sends input as: Hi, I like math and cryptography. Can you talk to me?! Level 1.: {target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip}.{target_ip} And we are also given the encryption code: The goal is to decrypt the task, solve it and then send encrypted answer. First we split the encryption into two functions (one l

```python
def encode2(b):
    pr = []
    for x in range(0, len(b), 2):
        c = chr(int(b[x:x + 2], 2) + 51)
        pr.append(c)
    s = '.'.join(pr)
    return s

def decode2(task):
    return "".join("{0:02b}".format((ord(c) - 51)) for c in task.split("."))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-20-internetwache/ppc_70/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/ppc_70/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
