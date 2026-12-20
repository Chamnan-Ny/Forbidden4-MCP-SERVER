# Integrity (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-812F3AE61A4CE185`
> Repository: p4-team/ctf
> Original path: 2017-03-18-0ctf-quals/integrity/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-03-18-0ctf-quals/integrity/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2017 03 18 0 CTF Quals
**Difficulty:** 

## Description

Public 2017 03 18 0 ctf quals write-up for Integrity (crypto).

## Concept

Public 2017 03 18 0 ctf quals write-up for Integrity (crypto).

## Objective

Reproduce the documented solution for Integrity (crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
#!/usr/bin/python -u

from Crypto.Cipher import AES
from hashlib import md5
from Crypto import Random
from signal import alarm

BS = 16
pad = lambda s: s + (BS - len(s) % BS) * chr(BS - len(s) % BS) 
unpad = lambda s : s[0:-ord(s[-1])]

class Scheme:
    def __init__(self,key):
        self.key = key

    def encrypt(self,raw):
        raw = pad(raw)
        raw = md5(raw).digest() + raw

        iv = Random.new().read(BS)
        cipher = AES.new(self.key,AES.MODE_CBC,iv)

        return ( iv + cipher.encrypt(raw) ).encode("hex")

    def decrypt(self,enc):
        enc = enc.decode("hex")

        iv = enc[:BS]
        enc = enc[BS:]

        cipher = AES.new(self.key,AES.MODE_CBC,iv)
        blob = cipher.decrypt(enc)

        checksum = blob[:BS]
        data = blob[BS:]

        if md5(data).digest() == checksum:
            return unpad(data)
        else:
            return

key = Random.new().read(BS)
scheme = Scheme(key)

flag = open("flag",'r').readline()
alarm(30)

print "Welcome to 0CTF encryption service!"
while True:
    print "Please [r]egister or [l]ogin"
    cmd = raw_input()

    if not cmd:
        break

    if cmd[0]=='r' :
        name = raw_input().strip()

        if(len(name) > 32):
            print "username too long!"
            break
        if pad(name) == pad("admin"):
            print "You cannot use this name!"
            break
        else:
            print "Here is your secret:"
            print scheme.encrypt(name)

    elif cmd[0]=='l':
        data = raw_input().strip()
        name = scheme.decrypt(data)

        if name == "admin":
            print "Welcome admin!"
            print flag
        else:
            print "Welcome %s!" % name
    else:
        print "Unknown cmd!"
        break
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import hashlib
from crypto_commons.netcat.netcat_commons import nc, send, receive_until_match

BS = 16
pad = lambda s: s + (BS - len(s) % BS) * chr(BS - len(s) % BS)

def generate_payload(ct):
    stripped_ct = ct[:-64]  # skip last 2 blocks, the PKCS padding and the dummy block
    target_md5 = hashlib.md5(pad("admin")).digest()  # md5 we want to get from decryption
    source_md5 = hashlib.md5(pad(pad("admin") + ("a" * 16))).digest()  # md5 the server calculated
    original_iv = stripped_ct[:32].decode("hex")
    new_iv = []
    for i in range(len(original_iv)):
        new_iv.append(chr(ord(original_iv[i]) ^ ord(source_md5[i]) ^ ord(target_md5[i])))
    iv = "".join(new_iv).encode("hex")
    payload = iv + stripped_ct[32:]
    return payload

def main():
    s = nc("{target_ip}", 8221)
    print(receive_until_match(s, ".*ogin"))
    send(s, "r")
    send(s, pad("admin") + ("a" * 16))
    print(receive_until_match(s, ".*secret:"))
    ct = s.recv(9999).split("\n")[1]
    send(s, "l")
    send(s, generate_payload(ct))
    print(s.recv(9999))
    print(s.recv(9999))
    print(s.recv(9999))

main()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
#!/usr/bin/python -u

from Crypto.Cipher import AES
from hashlib import md5
from Crypto import Random
from signal import alarm

BS = 16
pad = lambda s: s + (BS - len(s) % BS) * chr(BS - len(s) % BS) 
unpad = lambda s : s[0:-ord(s[-1])]

class Scheme:
    def __init__(self,key):
        self.key = key

    def encrypt(self,raw):
        raw = pad(raw)
        raw = md5(raw).digest() + raw

        iv = Random.new().read(BS)
        cipher = AES.new(self.key,AES.MODE_CBC,iv)

        return ( iv + cipher.encrypt(raw) ).encode("hex")

    def decrypt(self,enc):
        enc = enc.decode("hex")

        iv = enc[:BS]
        enc = enc[BS:]

        cipher = AES.new(self.key,AES.MODE_CBC,iv)
        blob = cipher.decrypt(enc)

        checksum = blob[:BS]
        data = blob[BS:]

        if md5(data).digest() == checksum:
            return unpad(data)
        else:
            return

key = Random.new().read(BS)
scheme = Scheme(key)

flag = open("flag",'r').readline()
alarm(30)

print "Welcome to 0CTF encryption service!"
while True:
    print "Please [r]egister or [l]ogin"
    cmd = raw_input()

    if not cmd:
        break

    if cmd[0]=='r' :
        name = raw_input().strip()

        if(len(name) > 32):
            print "username too long!"
            break
        if pad(name) == pad("admin"):
            print "You cannot use this name!"
            break
        else:
            print "Here is your secret:"
            print scheme.encrypt(name)

    elif cmd[0]=='l':
        data = raw_input().strip()
        name = scheme.decrypt(data)

        if name == "admin":
            print "Welcome admin!"
            print flag
        else:
            print "Welcome %s!" % name
    else:
        print "Unknown cmd!"
        break
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
import hashlib
from crypto_commons.netcat.netcat_commons import nc, send, receive_until_match

BS = 16
pad = lambda s: s + (BS - len(s) % BS) * chr(BS - len(s) % BS)

def generate_payload(ct):
    stripped_ct = ct[:-64]  # skip last 2 blocks, the PKCS padding and the dummy block
    target_md5 = hashlib.md5(pad("admin")).digest()  # md5 we want to get from decryption
    source_md5 = hashlib.md5(pad(pad("admin") + ("a" * 16))).digest()  # md5 the server calculated
    original_iv = stripped_ct[:32].decode("hex")
    new_iv = []
    for i in range(len(original_iv)):
        new_iv.append(chr(ord(original_iv[i]) ^ ord(source_md5[i]) ^ ord(target_md5[i])))
    iv = "".join(new_iv).encode("hex")
    payload = iv + stripped_ct[32:]
    return payload

def main():
    s = nc("{target_ip}", 8221)
    print(receive_until_match(s, ".*ogin"))
    send(s, "r")
    send(s, pad("admin") + ("a" * 16))
    print(receive_until_match(s, ".*secret:"))
    ct = s.recv(9999).split("\n")[1]
    send(s, "l")
    send(s, generate_payload(ct))
    print(s.recv(9999))
    print(s.recv(9999))
    print(s.recv(9999))

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-03-18-0ctf-quals/integrity/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-03-18-0ctf-quals/integrity/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
