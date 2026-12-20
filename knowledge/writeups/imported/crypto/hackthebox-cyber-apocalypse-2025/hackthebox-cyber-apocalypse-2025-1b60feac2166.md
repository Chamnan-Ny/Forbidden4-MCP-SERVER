# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-751EF692D8458A57`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: crypto/hourcle/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/hourcle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Hourcle ​ 28th March 2025 ​ Prepared By: rasti ​ Challenge Author: rasti ​ Difficulty: Easy ​ Classification: Official

## Concept

Before diving into the vulnerability, let us recall how AES-CBC decryption works. Since it is used for encryption, Ciphertext and Plaintext are swapped. One might notice that for identical plaintext blocks, the encryption produces the same blocks. This is an AES-ECB characteristic and it is the reason we avoid using it for cryptographic purposes. In this challenge though, AES is used in CBC decryption mode, which does not really change the exploitation process a lot.

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Familiar with auditing Python source code
- Good knowledge of how AES-CBC and AES-ECB work
- Good research skills

## Tools

python, file, docker, pycryptodome

## Phases

### exploitation: Analyzing the source code

The main script is provided below: We are given three options: We can provide our username, then the server encrypts our username along with the hardcoded application password and outputs them in hex format. Moreover, the username has to be at least 16 characters long. We can provide the application password and if it is correct, we get the flag. We can simply exit the application. Our options are limited so let us focus on the first option and more specifically on the encryption scheme being us

```python
def show_menu():
    return input('''
=========================================
||                                     ||
||   🏰 Eldoria's Shadow Keep 🏰       ||
||                                     ||
||  [1] Seal Your Name in the Archives ||
||  [2] Enter the Forbidden Sanctum    ||
||  [3] Depart from the Realm          ||
||                                     ||
=========================================

Choose your path, traveler :: ''')

def main():
    while True:
        ch = show_menu()
        print()
        if ch == '1':
            username = input('[+] Speak thy name, so it may be sealed in the archives :: ')
            pattern = re.compile(r"^[\w]{16,}$")
            if not pattern.match(username):
                print('[-] The ancient scribes only accept proper names-no forbidden symbols allowed.')
                continue
            encrypted_creds = encrypt_creds(username)
            print(f'[+] Thy credentials have been sealed in the encrypted scrolls: {encrypted_creds.hex()}')
        elif ch == '2':
            pwd = <REDACTED_SECRET>'[+] Whisper the sacred incantation to enter the Forbidden Sanctum :: ')
            if admin_login(pwd):
                print(f"[+] The gates open before you, Keeper of Secrets! {open('flag.txt').read()}")
                exit()
            else:
                print('[-] You salt not pass!')
        elif ch == '3':
            print('[+] Thou turnest away from the shadows and fade into the mist...')
            exit()
        else:
            print('[-] The oracle does not understand thy words.')
```

**Expected:** outputs them in hex format.

### exploitation: Analyzing the source code (command 2)

The main script is provided below: We are given three options: We can provide our username, then the server encrypts our username along with the hardcoded application password and outputs them in hex format. Moreover, the username has to be at least 16 characters long. We can provide the application password and if it is correct, we get the flag. We can simply exit the application. Our options are limited so let us focus on the first option and more specifically on the encryption scheme being us

```python
import os, random, string
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

KEY = os.urandom(32)

password = ''.join([random.choice(string.ascii_letters+string.digits) for _ in range(57)])

def encrypt_creds(user):
    padded = pad((user + password).encode(), 16)
    IV = os.urandom(16)
    cipher = AES.new(KEY, AES.MODE_CBC, iv=IV)
    ciphertext = cipher.decrypt(padded)
    return ciphertext
```

**Expected:** outputs them in hex format.

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `crypto/hourcle/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/hourcle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
