# Miro

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9BC9DA51EB3C8A3A`
> Repository: pwning/public-writeup
> Original path: codegate2018/Miro/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/Miro/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Codegate 2018
**Difficulty:** 

## Description

Miro was a cryptography challenge in which a Python script, client.py, and PCAP, miro.pcap are given. client.py allowed us to connect to a maze game, where the maze was the same every time and there was a single path. At first, we could move down and right, but once we tried to move left, it gave an error. Examining client.py, we noticed the following section of code. The client script didn't just send the character representing the move we wanted to make - it sent under TLSv1.2 a 64-byte hash that represented the move. The main issue was that the up and left moves weren't implemented, and we didn't know the hashes that were to be sent for them. Looking at the PCAP, we saw that it contained data being sent under TLSv1.2. A reasonable guess given the context of the problem was that the PCAP was a capture of a game which included the left and up moves via the hashes that represent them. We

## Concept

Miro was a cryptography challenge in which a Python script, client.py, and PCAP, miro.pcap are given. client.py allowed us to connect to a maze game, where the maze was the same every time and there was a single path. At first, we could move down and right, but once we tried to move left, it gave an error. Examining client.py, we noticed the following section of code. The client script didn't just send the character representing the move we wanted to make - it sent under TLSv1.2 a 64-byte hash that represented the move. The main issue was that the up and left moves weren't implemented, and we didn't know the hashes that were to be sent for them. Looking at the PCAP, we saw that it contained data being sent under TLSv1.2. A reasonable guess given the context of the problem was that the PCAP was a capture of a game which included the left and up moves via the hashes that represent them. We

## Objective

Reproduce the documented solution for Miro and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Miro - Cryptography Challenge
- Miro - Cryptography Challenge (command 2)
- Miro - Cryptography Challenge (command 3)

## Tools

python, file, wireshark, openssl

## Phases

### analysis: Miro - Cryptography Challenge

Miro was a cryptography challenge in which a Python script, client.py, and PCAP, miro.pcap are given. client.py allowed us to connect to a maze game, where the maze was the same every time and there was a single path. At first, we could move down and right, but once we tried to move left, it gave an error. Examining client.py, we noticed the following section of code. The client script didn't just send the character representing the move we wanted to make - it sent under TLSv1.2 a 64-byte hash t

```python
while 1:
    data = recv_until(tls_client, "Input : ")
    print data
    #message
    user_input = raw_input()
    
    if user_input == "u":
        print "Sorry.. Not support function.."
        exit()
    elif user_input == "d": 
        tls_client.send("6423e47152f145ee5bd1c014fc916e1746d66e8f5796606fd85b9b22ad333101\n")
    elif user_input == "r":
        tls_client.send("34660cfdd38bb91960d799d90e89abe49c1978bad73c16c6ce239bc6e3714796\n")
    elif user_input == "l":
        print "Sorry.. Not support function.."
        exit()
    else:
        print "Invalid input!"
        exit()
```

### analysis: Miro - Cryptography Challenge (command 2)

Miro was a cryptography challenge in which a Python script, client.py, and PCAP, miro.pcap are given. client.py allowed us to connect to a maze game, where the maze was the same every time and there was a single path. At first, we could move down and right, but once we tried to move left, it gave an error. Examining client.py, we noticed the following section of code. The client script didn't just send the character representing the move we wanted to make - it sent under TLSv1.2 a 64-byte hash t

```bash
openssl x509 -inform-DER -in public.der -text
openssl x509 -inform DER -in public.der -modulus -noout
```

### analysis: Miro - Cryptography Challenge (command 3)

Miro was a cryptography challenge in which a Python script, client.py, and PCAP, miro.pcap are given. client.py allowed us to connect to a maze game, where the maze was the same every time and there was a single path. At first, we could move down and right, but once we tried to move left, it gave an error. Examining client.py, we noticed the following section of code. The client script didn't just send the character representing the move we wanted to make - it sent under TLSv1.2 a 64-byte hash t

```python
def isqrt(n):
    x = n
    y = (x + n // x) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x

def fermat(n, verbose=False):
    a = isqrt(n)
    b2 = a*a - n
    b = isqrt(n)
    count = 0
    while b*b != b2:
        if verbose:
            print('Trying: a=%s b2=%s b=%s' % (a, b2, b))
        a = a + 1
        b2 = a*a - n
        b = isqrt(b2)
        count += 1
    p = a+b
    q = a-b
    print('a=',a)
    print('b=',b)
    print('p=',p)
    print('q=',q)
    print('pq=',p*q)
    return p,q

fermat(0x1C20BDC017E3CAA3C579B40D439E2ECD70F12C4D7F2764784C95A3FDDBA00981BA9CE5B227ADE47B0A7A0A8ACABA4541AB95C52F6B6DE3DF9EC090C6C356445B21BE437ABE10214D0B4A398A96743BBF70C864687FB2EC929F01D6EDAB2D987FE09799AD2204A2704F33061DBF9C2E03B332F0BA1A446644C864A06CD586D480B, False)
```

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2018/Miro/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/Miro/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
