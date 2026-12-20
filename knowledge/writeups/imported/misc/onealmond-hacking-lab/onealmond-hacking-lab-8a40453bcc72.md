# lazy cbc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5C4FFAD7D42B007`
> Repository: onealmond/hacking-lab
> Original path: cryptohack/lazy-cbc/writeup.md
> Source: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/cryptohack/lazy-cbc/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Took a look into the code, the key was used for both key and IV for AES-CBC encryption and decryption, *get_flag* needed the key to get the flag. Function *receive* decrypts given cipher text, if failed, the decrypted message returned. Time to do some math. According to AES-CBC decription process, we have the following equations. *pn* for the nth block of plain text, *cn* for the nth block of cipher text, *d()* is the decryption function. If *c1 = 0* and *c2 = c0*, the equations above become If xor *p0* and *p2*, since key is used as IV, we have the following transformation to get the key. Made up plain text that takes 3 blocks. Encrypted it we have cipher text Altered the cipher text so that the second block is filled with zeroes and the third block equal to the first one. Attempted to decrypt the fake cipher text just made up, the serve gave this error with decrypted message. Xor'd the

## Concept

Took a look into the code, the key was used for both key and IV for AES-CBC encryption and decryption, *get_flag* needed the key to get the flag. Function *receive* decrypts given cipher text, if failed, the decrypted message returned. Time to do some math. According to AES-CBC decription process, we have the following equations. *pn* for the nth block of plain text, *cn* for the nth block of cipher text, *d()* is the decryption function. If *c1 = 0* and *c2 = c0*, the equations above become If xor *p0* and *p2*, since key is used as IV, we have the following transformation to get the key. Made up plain text that takes 3 blocks. Encrypted it we have cipher text Altered the cipher text so that the second block is filled with zeroes and the third block equal to the first one. Attempted to decrypt the fake cipher text just made up, the serve gave this error with decrypted message. Xor'd the

## Objective

Reproduce the documented solution for lazy cbc and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
@chal.route('/lazy_cbc/encrypt//')
def encrypt(plaintext):
    plaintext = bytes.fromhex(plaintext)
    if len(plaintext) % 16 != 0:
        return {"error": "Data length must be multiple of 16"}

    cipher = AES.new(KEY, AES.MODE_CBC, KEY)
    encrypted = cipher.encrypt(plaintext)

    return {"ciphertext": encrypted.hex()}

@chal.route('/lazy_cbc/get_flag//')
def get_flag(key):
    key = bytes.fromhex(key)

    if key == KEY:
        return {"plaintext": FLAG.encode().hex()}
    else:
        return {"error": "invalid key"}

@chal.route('/lazy_cbc/receive//')
def receive(ciphertext):
    ciphertext = bytes.fromhex(ciphertext)
    if len(ciphertext) % 16 != 0:
        return {"error": "Data length must be multiple of 16"}

    cipher = AES.new(KEY, AES.MODE_CBC, KEY)
    decrypted = cipher.decrypt(ciphertext)

    try:
        decrypted.decode() # ensure plaintext is valid ascii
    except UnicodeDecodeError:
        return {"error": "Invalid plaintext: " + decrypted.hex()}

    return {"success": "Your message has been received"}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
key = iv = d(c0) ^ p0

p0 = d(c0) ^ iv
p1 = d(c1) ^ c0 
p2 = d(c2) ^ c1
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
p0 = d(c0) ^ iv
p1 = d(0) ^ c0
p2 = d(c0) ^ 0
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
p0 ^ p2 = d(c0) ^ iv ^ d(c0)
        = iv = key
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
plain = (b'a'*(16*3)).hex()
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
cipher = '1c5ded2c669062d2cd3a11766371be1a38f0a5d3c96961eac8586bb4549dfc41c49a8a3d4c17740bf224d19d129fa9a8'
```

## Source

- Repository: `onealmond/hacking-lab`
- Path: `cryptohack/lazy-cbc/writeup.md`
- Commit: `631e615944add02db3c2afef47bf1de7171eb065`
- URL: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/cryptohack/lazy-cbc/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
