# Kaspersky Industrial CTF Quals 2017.

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-095157D0A98E1D07`
> Repository: VoidHack/write-ups
> Original path: Kaspersky 2017/crypto/decrypt the message/README.md
> Source: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/Kaspersky%202017/crypto/decrypt%20the%20message/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Kaspersky 2017
**Difficulty:** 

## Description

Category: Crypto Points: 700 Description: Could your decrypt the message? http://{target_ip}

## Concept

Category: Crypto Points: 700 Description: Could your decrypt the message? http://{target_ip}

## Objective

Reproduce the documented solution for Kaspersky Industrial CTF Quals 2017. and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- A piece of theory
- A piece of theory (command 2)

## Tools

python, file

## Phases

### exploitation: Solution

All we have is a web page asking for a name and setting some strange cookie (obviously, in base64). Decrypting it doesn't give anything, so let's try to vary name and cookie. Varying the cookie we may bump into exception with a plenty of useful information. From here we know that server uses Python 2.7 with Flask, it decrypts user data, decodes it into a string and loads into json. Function name (aes_decrypt) shows us the direction of research. Researching different tracebacks we find this line.

Documented artifact:
Traceback (most recent call last):
File "/usr/local/lib/python2.7/dist-packages/flask/app.py", line 1612, in full_dispatch_request
rv = self.dispatch_request()
File "/usr/local/lib/python2.7/dist-packages/flask/app.py", line 1598, in dispatch_request
return self.view_functions[rule.endpoint](**req.view_args)
File "/var/www/FlaskApp/FlaskApp/__init__.py", line 53, in index
user_info_decrypted = json.loads(aes_decrypt(user_info).decode())
File "/var/www/FlaskApp/FlaskApp/__init__.py", line 35, in aes_decrypt
return unpad(cipher.decrypt( enc[16:] ))
File "/var/www/FlaskApp/FlaskApp/__init__.py", line 23, in unpad
return s[:-ord(s[-1])]
IndexError: string index out of range

**Expected:** shows us the direction of research.

### exploitation: Solution (command 2)

All we have is a web page asking for a name and setting some strange cookie (obviously, in base64). Decrypting it doesn't give anything, so let's try to vary name and cookie. Varying the cookie we may bump into exception with a plenty of useful information. From here we know that server uses Python 2.7 with Flask, it decrypts user data, decodes it into a string and loads into json. Function name (aes_decrypt) shows us the direction of research. Researching different tracebacks we find this line.

```bash
File "/var/www/FlaskApp/FlaskApp/__init__.py", line 34, in aes_decrypt
cipher = AES.new(base64.b64decode(hardcoded_key), AES.MODE_CBC, iv )
```

**Expected:** shows us the direction of research.

### analysis: A piece of theory

After decoding the cookie we get a bytestring 64 bytes long. AES CBC is block cipher, knowing the block size is 16 (wich we know from another traceback), we understand that first block is IV, while three others are data (and the last block is padded). The first thing we try is bruteforcing IV byte by byte (starting from first) and concating it with the rest of ciphertext using simple script. What we receive are exception messages Oh, what is it? Server says _which_ character stands on 0 position

```py
import requests
from base64 import b64encode, b64decode

def main():
    ciphertext = 'oWTWItwxAFINQBrozTSNqW2q4HucO6nFjT+SSFMt4mO94Dm4M+dxMSktiRv+88tVt827KTLQrbu6v2Vmki9OSw=='
    decoded_cipher = b64decode(ciphertext)
    for pos in range(0, 16):
        for i in range(0, 256):
            data = decoded_cipher[:pos] + bytes([i]) + decoded_cipher[pos + 1:]
            make_request(b64encode(data).decode())

def make_request(cookie):
    url = 'http://{target_ip}/'
    headers = {'Cookie': 'user_info={}'.format(cookie)}
    r = requests.get(url, headers=headers)
    print(r.text[-100:])

if __name__ == '__main__':
    main()
```

### analysis: A piece of theory (command 2)

After decoding the cookie we get a bytestring 64 bytes long. AES CBC is block cipher, knowing the block size is 16 (wich we know from another traceback), we understand that first block is IV, while three others are data (and the last block is padded). The first thing we try is bruteforcing IV byte by byte (starting from first) and concating it with the rest of ciphertext using simple script. What we receive are exception messages Oh, what is it? Server says _which_ character stands on 0 position

Documented artifact:
UnicodeDecodeError: 'ascii' codec can't decode byte 0xda in position 0: ordinal not in range(128)
UnicodeDecodeError: 'ascii' codec can't decode byte 0xdb in position 0: ordinal not in range(128)
UnicodeDecodeError: 'ascii' codec can't decode byte 0xd8 in position 0: ordinal not in range(128)
UnicodeDecodeError: 'ascii' codec can't decode byte 0xd9 in position 0: ordinal not in range(128)

## Source

- Repository: `VoidHack/write-ups`
- Path: `Kaspersky 2017/crypto/decrypt the message/README.md`
- Commit: `d9f8d0114ebdbc43f7b8eb2a367d39aad396faba`
- URL: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/Kaspersky%202017/crypto/decrypt%20the%20message/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
