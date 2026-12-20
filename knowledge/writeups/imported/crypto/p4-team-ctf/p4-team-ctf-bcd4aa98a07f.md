# broken box

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-87948763E142251F`
> Repository: p4-team/ctf
> Original path: 2016-09-16-csaw/broken_box/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-16-csaw/broken_box/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2016 09 16 CSAW
**Difficulty:** 

## Description

We are given web service signing data for us, and we are told that it is somehow "broken". Indeed, this service looks suspicious - for example, it sometimes give different signature for the same data. We guessed that somewhere, somehow bit is flipped, because this is common trope with RSA on CTFs (so called RSA fault attacks). So we hacked simple script, to get more data: I promise that someday I will learn pwnlib and stop this socket madness. Nevertheless, this script gave us all the data we needed. It is attached as responses.txt file. N is the same everywhere, so is was not very interesting. So we used this script, to extract only signatures: So what can we do with this information? We kn

## Concept

We are given web service signing data for us, and we are told that it is somehow "broken". Indeed, this service looks suspicious - for example, it sometimes give different signature for the same data. We guessed that somewhere, somehow bit is flipped, because this is common trope with RSA on CTFs (so called RSA fault attacks). So we hacked simple script, to get more data: I promise that someday I will learn pwnlib and stop this socket madness. Nevertheless, this script gave us all the data we needed. It is attached as responses.txt file. N is the same everywhere, so is was not very interesting. So we used this script, to extract only signatures: So what can we do with this information? We kn

## Objective

Reproduce the documented solution for broken box and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Broken Box (Crypto, 300p)
- Broken Box (Crypto, 300p) (command 2)
- Broken Box (Crypto, 300p) (command 3)

## Tools

python, file

## Phases

### analysis: Broken Box (Crypto, 300p)

We are given web service signing data for us, and we are told that it is somehow "broken". Indeed, this service looks suspicious - for example, it sometimes give different signature for the same data. We guessed that somewhere, somehow bit is flipped, because this is common trope with RSA on CTFs (so called RSA fault attacks). So we hacked simple script, to get more data: I promise that someday I will learn pwnlib and stop this socket madness. Nevertheless, this script gave us all the data we ne

```python
import socket

    s = socket.socket()
    s.connect(('crypto.chal.csaw.io', 8002))

    import time
    result = open('responses_' + str(int(time.time())), 'w')
    print s.recv(9999)
    while True:
        s.send('2')
        response = s.recv(9999)
        print 'response', response
        result.write(response + '\n')
        s.send('yes')
        s.recv(9999)
        s.recv(9999)
```

**Expected:** 1010010010000001011011011001100100100110100111111010000111100101111000100111101101111111001001011001001101101010000100111010111110111100100100111110000011001010110101110001011010000010000100001000101001110101100110000101010001000110011101100001001110111001100110001000110100100100010010010001011100111010000101101100011100000111011010011010000010010011101001111110111101011001111011111111110100110001101100101001000110100111111011000010110001111111010000101111001101010001110101111010001011000010000100111010011011100101101111001000011101110111011001111111111101111101110100111010011100001111110000110110011101000000010111101110000100010000110110000000011100011110110111010110111110010010110000000010101000101011000011001101011000110001010111100101011101001100101110111010110001110000001000101100100011011011101110100010001100100001001100100111000000100000000000001010100101100011011101011010101111010100001100010011000110000001111011000000111011110111100111100110110101010011011011001110111011111100

### analysis: Broken Box (Crypto, 300p) (command 2)

We are given web service signing data for us, and we are told that it is somehow "broken". Indeed, this service looks suspicious - for example, it sometimes give different signature for the same data. We guessed that somewhere, somehow bit is flipped, because this is common trope with RSA on CTFs (so called RSA fault attacks). So we hacked simple script, to get more data: I promise that someday I will learn pwnlib and stop this socket madness. Nevertheless, this script gave us all the data we ne

```python
import argparse

parser = argparse.ArgumentParser(description='Merge signatures')
parser.add_argument('signatures', nargs='+', help='signatures')

args = parser.parse_args()

signatures = set()
for sigfile in args.signatures:
    with open(sigfile, 'r') as sigdata:
        sigdata = sigdata.read()
        for line in sigdata.split('\n'):
            if len(line) < 3:
                continue
            signatures.add(line.split(':')[1][:-3])

for sig in signatures:
    print sig
```

**Expected:** 1010010010000001011011011001100100100110100111111010000111100101111000100111101101111111001001011001001101101010000100111010111110111100100100111110000011001010110101110001011010000010000100001000101001110101100110000101010001000110011101100001001110111001100110001000110100100100010010010001011100111010000101101100011100000111011010011010000010010011101001111110111101011001111011111111110100110001101100101001000110100111111011000010110001111111010000101111001101010001110101111010001011000010000100111010011011100101101111001000011101110111011001111111111101111101110100111010011100001111110000110110011101000000010111101110000100010000110110000000011100011110110111010110111110010010110000000010101000101011000011001101011000110001010111100101011101001100101110111010110001110000001000101100100011011011101110100010001100100001001100100111000000100000000000001010100101100011011101011010101111010100001100010011000110000001111011000000111011110111100111100110110101010011011011001110111011111100

### analysis: Broken Box (Crypto, 300p) (command 3)

We are given web service signing data for us, and we are told that it is somehow "broken". Indeed, this service looks suspicious - for example, it sometimes give different signature for the same data. We guessed that somewhere, somehow bit is flipped, because this is common trope with RSA on CTFs (so called RSA fault attacks). So we hacked simple script, to get more data: I promise that someday I will learn pwnlib and stop this socket madness. Nevertheless, this script gave us all the data we ne

Documented artifact:
pow(data, d, n) = sig

**Expected:** 1010010010000001011011011001100100100110100111111010000111100101111000100111101101111111001001011001001101101010000100111010111110111100100100111110000011001010110101110001011010000010000100001000101001110101100110000101010001000110011101100001001110111001100110001000110100100100010010010001011100111010000101101100011100000111011010011010000010010011101001111110111101011001111011111111110100110001101100101001000110100111111011000010110001111111010000101111001101010001110101111010001011000010000100111010011011100101101111001000011101110111011001111111111101111101110100111010011100001111110000110110011101000000010111101110000100010000110110000000011100011110110111010110111110010010110000000010101000101011000011001101011000110001010111100101011101001100101110111010110001110000001000101100100011011011101110100010001100100001001100100111000000100000000000001010100101100011011101011010101111010100001100010011000110000001111011000000111011110111100111100110110101010011011011001110111011111100

## Source

- Repository: `p4-team/ctf`
- Path: `2016-09-16-csaw/broken_box/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-16-csaw/broken_box/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
