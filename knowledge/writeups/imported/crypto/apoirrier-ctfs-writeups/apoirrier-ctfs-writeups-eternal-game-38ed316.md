# Eternal Game

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1E364E6D951BBDE`
> Repository: apoirrier/CTFs-writeups
> Original path: TAMUCTF2020/Crypto/Eternal Game.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TAMUCTF2020/Crypto/Eternal%20Game.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** TAMUCTF 2020
**Difficulty:** 

## Description

No one has ever won my game except me! nc challenges.tamuctf.com 8812 The source code of the game is given:

## Concept

Reproduce the documented solution for Eternal Game and recover the flag.

## Objective

Reproduce the documented solution for Eternal Game and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/3 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)
- Implementation of the attack

## Tools

netcat, python, pwntools

## Phases

### exploitation: Solution

From the python script we understand easily what happens. The game rules are as follow: begin with a score of x = 1 for each round, choose an integer between 2 and 10. Every integer can be chosen at most 5 times. Then the value x is multiplied by the chosen value. when we want to end the game, the game gives us a proof that we have reached the value x in the game. to get the flag, we need to input a value greater than 653086069891774904466108141306028536722619133804 and have a proof that we reac

```python
def prize():
    print 'Input the number you reached: '
    sys.stdout.flush()
    num = raw_input()
    sys.stdout.flush()
    print 'Present the proof of your achievement: '
    sys.stdout.flush()
    proof = raw_input()
    sys.stdout.flush()
    num_hash = gen_hash(num)
    num = extract_int(num)

    if proof == num_hash:
        if num > high_score:
            with open('flag.txt', 'r') as f:
                print f.read()
        # Other not interesting cases
    else:
        print 'Don\'t play games with me. I told you you couldn\'t beat my high score, so why are you even trying?'
    sys.stdout.flush()
```

**Expected:** gives us a proof that we have reached the value x in the game.

### exploitation: Solution (command 2)

From the python script we understand easily what happens. The game rules are as follow: begin with a score of x = 1 for each round, choose an integer between 2 and 10. Every integer can be chosen at most 5 times. Then the value x is multiplied by the chosen value. when we want to end the game, the game gives us a proof that we have reached the value x in the game. to get the flag, we need to input a value greater than 653086069891774904466108141306028536722619133804 and have a proof that we reac

```python
def gen_hash(x):
    with open('key.txt', 'r') as f:
        key = f.read()[:-1]
        return hashlib.sha512(key + x).hexdigest()
```

**Expected:** gives us a proof that we have reached the value x in the game.

### exploitation: Implementation of the attack

We're using hlextend to carry out the length extension attack. The following code shows the attack. Flag:

```python
import hlextend
from pwn import *

# This hash is H(key || 1)
original_hash = "a17b713167841563563ac6903a8bd44801be3c0fb81b086a4816ea457f8c829a6d5d785b49161972b7e94ff9790d37311e12b32221380041a99c16d765e8776c"
# This is a big enough score to win (written in reverse order)
score = "6530860698917749044661081413060285367226191338057"

# Init algorithm with SHA512
sha = hlextend.new('sha512')

# Connect to service
sh = remote('challenges.tamuctf.com', 8812)

#Brute force key size (number of characters)
for key_size in range(1, 100):
    sh.recvuntil("Exit")

    sh.sendline("2")
    sh.recvuntil("reached:")

    # Create 128-bit part of the pad holding len(key || x). The len is the size in bits, so we need to multiply by 8.
    originalHashLength = bin((key_size+len("1")) * 8)[2:].rjust(128, "0")

    # Select the correct number of zeroes in the pad. We need to have |key|*8 + 1*8 + 1 + t + 128 multiple of 1024.
    t = 1024 - key_size*8 - 8 - 1 -128
    if t<0:
        t+=1024
    # This is the padding: bit 1, then t zeroes, then the 128 bits for the length
    bitString = '0b1' + '0'*t + originalHashLength
    bitString = int(bitString, 2)

    # Our payload (string s) is x || pad(key || x) || y
    # Here x is '1', we have just computed the pad, and y is our big number.
    num = b"1" + bitString.to_bytes((bitString.bit_length() + 7) // 8, 'big') + score.encode()
    sh.sendline(num)

    sh.recvuntil("achievement:")
    # Now we send the hash using length extension
    # score is the added payload, "1" is known hash, key_size is the size of unknown input and original_hash is the hash gotten from the server.
    sha.extend(score, '1', key_size, original_hash)
    sh.sendline(sha.hexdigest())

    # Get response from server
    result = ""
    while len(result) <= 6: 
        result = sh.recvline()
    print(key_size, result)
    if b"gigem" in result:
        break
```

**Expected:** shows the attack.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TAMUCTF2020/Crypto/Eternal Game.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TAMUCTF2020/Crypto/Eternal%20Game.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
