# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDFDA3DA62564B3B`
> Repository: hackthebox/business-ctf-2025
> Original path: crypto/Transcoded/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/crypto/Transcoded/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Transcoded ​ 5th May 2025 ​ Prepared By: rasti ​ Challenge Author(s): rasti ​ Difficulty: Very Easy ​ Classification: Official

## Concept

Transcoded ​ 5th May 2025 ​ Prepared By: rasti ​ Challenge Author(s): rasti ​ Difficulty: Very Easy ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Familiar with Base64 encoding

## Tools

python, pwntools, file, docker

## Phases

### exploitation: Analyzing the source code

If we look at the source.py script we can see that the flow is straight forward. Let us start with main. We have three options: 1. The server encodes our own message and outputs it. 2. The server encodes the challenge flag and outputs it. 3. Exit the application Let us see what b64e looks like: We can see the standard alphabet used for Base64 and then the custom alphabet 0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWX)*+,. However, the custom alphabet is shuffled and the resulting a

```python
def get_option():
    print('1. Try custom transcoder')
    print('2. Get transcoded secret')
    print('3. Exit')
    return input('> ')

FLAG = open('flag.txt', 'rb').read().strip()

if __name__ == '__main__':
    while True:
        option = get_option()
        if option == '1':
            msg = input('Enter the message you want to transcode :: ').encode()
            print(b64e(msg).decode())
        elif option == '2':
            print(b64e(FLAG).decode())
        elif option == '3':
            print('[!] See you.')
            break
        else:
            print('[-] Unknown option.')
```

**Expected:** outputs it.

### exploitation: Analyzing the source code (command 2)

If we look at the source.py script we can see that the flow is straight forward. Let us start with main. We have three options: 1. The server encodes our own message and outputs it. 2. The server encodes the challenge flag and outputs it. 3. Exit the application Let us see what b64e looks like: We can see the standard alphabet used for Base64 and then the custom alphabet 0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWX)*+,. However, the custom alphabet is shuffled and the resulting a

```python
from base64 import b64encode
from random import shuffle
import string

STD_ALPHABET    = list(b'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/')
CUSTOM_ALPHABET = list((string.digits + string.ascii_letters[:-2] + string.punctuation[8:12]).encode())
shuffle(CUSTOM_ALPHABET)

def b64e(m: bytes) -> bytes:
    nm = b64encode(m).strip(b'=')
    return bytes(CUSTOM_ALPHABET[STD_ALPHABET.index(nm[i])] for i in range(len(nm)))
```

**Expected:** outputs it.

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `crypto/Transcoded/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/crypto/Transcoded/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
