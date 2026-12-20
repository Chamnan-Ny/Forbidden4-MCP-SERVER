# Crypto Be Crushed

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F6AF7E586714DC68`
> Repository: apoirrier/CTFs-writeups
> Original path: DGHack2021/Crypto/CBC.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2021/Crypto/CBC.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** DGHack 2021
**Difficulty:** 

## Description

We get the ciphertext encrypted with AES-CBC of a flag sent by Alice for the tenth challenge and need to find the flag. To help us, we get access to an encryption oracle that gives us the IV that will be used for encryption, then encrypts our message. Let's recall how AES encryption works. Given a message m, pad it by adding between 1 and 16 bytes so it is a multiple of 16 bytes, and split it as blocks pad(m) = m[1] | ... | m[n]. Then choose a random 16-bytes Initialisation Vector c[0] = m[0] and compute the ciphertext blocks for i > 0: which is summarized on this picture: The vulnerability is that IVs used for encryption are predictable. Thus we can get an oracle that tells us if some guess m[i] is the plaintext corresponding to ciphertext block c[i]. Indeed, to do that given a predictable next IV IV, we give P ^ IV ^ c[i-1] to encrypt. This gives back to us the ciphertext IV || AES(IV

## Concept

Reproduce the documented solution for Crypto Be Crushed and recover the flag.

## Objective

Reproduce the documented solution for Crypto Be Crushed and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Description of the vulnerability
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, pwntools, file, pycryptodome

## Phases

### analysis: Description of the vulnerability

We get the ciphertext encrypted with AES-CBC of a flag sent by Alice for the tenth challenge and need to find the flag. To help us, we get access to an encryption oracle that gives us the IV that will be used for encryption, then encrypts our message. Let's recall how AES encryption works. Given a message m, pad it by adding between 1 and 16 bytes so it is a multiple of 16 bytes, and split it as blocks pad(m) = m[1] | ... | m[n]. Then choose a random 16-bytes Initialisation Vector c[0] = m[0] an

Documented artifact:
c[i] = AES(c[i-1] ^ m[i])

**Expected:** gives us the IV that will be used for encryption, then encrypts our message.

### exploitation: Solution

For our purpose, we can first try out all 16 possible paddings. To do so, we know the end of the string given the format: ", "user":"Alice","cid":10}. Then we add our candidate padding, take out the last 16 characters to form a block and test the padding. We find a padding of 16. This gives us the block format, with | separating the blocks: That's why the flag is in a strange format, so we only have 4 characters at the same time to brute force (and we need to do it twice). Here is for example ho

```python
from pwn import *
from Crypto.Util.strxor import strxor

CTXT = bytes.fromhex("61499b3f31cee611a72eaf3cbfcf7d1cebb228a44db94e7b0504c145fcf00e57d2e0b9e24c7259bbeebccd03c100a645f418f2f58cc073cc71f214eb64a3b20ddfb406f6ebbd6781119efe13116af3abfe52609961727213ea69b8f8f1e4298ed3a42bc9ae4b8f1785184153ee3e113a8c9d55ddec48c85c53d5aa4a4089e47c3026a0bdb4d5d2659e57c31a76cca407ea0a92430d8540b8ef677405e8c4b193")
N_BLOCKS = len(CTXT) // 16

def receive_iv():
    sh.recvuntil(b"IV for encryption (hex):\n")
    iv = bytes.fromhex(sh.recvline().decode())
    return iv

def oracle_encrypt(data):
    sh.recvuntil(b"Enter message (as a hex bytes string):\n")
    sh.sendline(data.hex())
    sh.recvuntil(b"Ciphertext (hex):")
    ctxt = sh.recvline().decode()
    return bytes.fromhex(ctxt)

def find_padding():
    end_string = b'"user":"Alice","cid":10}'
    last_block = CTXT[16*(N_BLOCKS-1):]
    previous_block = CTXT[16*(N_BLOCKS-2):16*(N_BLOCKS-1)]
    print(last_block)
    
    for i in range(1, 17):
        candidate_ptxt = end_string + bytes([i] * i)
        candidate_ptxt = candidate_ptxt[len(candidate_ptxt)-16:]
        current_iv = receive_iv()
        block_to_send = strxor(current_iv, strxor(previous_block, candidate_ptxt))
        candidate_ctxt = oracle_encrypt(block_to_send)[16:32]
        if candidate_ctxt == last_block:
            print("Found", i)
            return i
```

**Expected:** gives us the block format, with | separating the blocks: That's why the flag is in a strange format, so we only have 4 characters at the same time to brute force (and we need to do it twice).

### exploitation: Solution (command 2)

For our purpose, we can first try out all 16 possible paddings. To do so, we know the end of the string given the format: ", "user":"Alice","cid":10}. Then we add our candidate padding, take out the last 16 characters to form a block and test the padding. We find a padding of 16. This gives us the block format, with | separating the blocks: That's why the flag is in a strange format, so we only have 4 characters at the same time to brute force (and we need to do it twice). Here is for example ho

Documented artifact:
| :"DG'hAck-{{b516 | 13f7}}","user":" | Alice","cid":10} | padding

**Expected:** gives us the block format, with | separating the blocks: That's why the flag is in a strange format, so we only have 4 characters at the same time to brute force (and we need to do it twice).

### exploitation: Solution (command 3)

For our purpose, we can first try out all 16 possible paddings. To do so, we know the end of the string given the format: ", "user":"Alice","cid":10}. Then we add our candidate padding, take out the last 16 characters to form a block and test the padding. We find a padding of 16. This gives us the block format, with | separating the blocks: That's why the flag is in a strange format, so we only have 4 characters at the same time to brute force (and we need to do it twice). Here is for example ho

```python
import itertools
alphabet = "0123456789abcdef"
C5 = CTXT[16*5:16*6]
C6 = CTXT[16*6:16*7]

def test(PTXT):
    current_iv = receive_iv()
    block_to_send = strxor(current_iv, strxor(C5, PTXT))
    candidate_ctxt = oracle_encrypt(block_to_send)[16:32]
    return candidate_ctxt == C6

for v in itertools.product(alphabet, repeat=4):
    plaintext = ':"DG' + "'" + 'hAck-{{' + '{}{}{}{}'.format(v[0], v[1], v[2], v[3])
    print(plaintext[12:])
    if test(plaintext.encode()):
        print("FOUND!!!")
        print(plaintext)
        break
```

**Expected:** gives us the block format, with | separating the blocks: That's why the flag is in a strange format, so we only have 4 characters at the same time to brute force (and we need to do it twice).

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `DGHack2021/Crypto/CBC.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2021/Crypto/CBC.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
