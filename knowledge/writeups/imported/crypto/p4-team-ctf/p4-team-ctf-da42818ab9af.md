# sleeping guard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED388106383E1BDB`
> Repository: p4-team/ctf
> Original path: 2016-09-16-csaw/sleeping_guard/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-16-csaw/sleeping_guard/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2016 09 16 CSAW
**Difficulty:** 

## Description

ENG PL In the task we get code: Which sends a png file over network, but we can see that there is some encryption involved and the key len is 12. Connecting to the server returns the encrypted data. 12 bytes is a lot to brute-force, but we know it should be a png so we know the first 8 bytes of the header: [137, 80, 78, 71, 13, 10, 26, 10]. We assumed this might be simply a XOR "encryption", therefore we can xor the first 8 bytes of the data we have with expected value and thus we get the xor key values. Next we xored everything with 12 bytes key (missing 4 bytes were 0) and we checked if the file contents look reasonable, and they did! There were some metadata that looked fine so our guess

## Concept

ENG PL In the task we get code: Which sends a png file over network, but we can see that there is some encryption involved and the key len is 12. Connecting to the server returns the encrypted data. 12 bytes is a lot to brute-force, but we know it should be a png so we know the first 8 bytes of the header: [137, 80, 78, 71, 13, 10, 26, 10]. We assumed this might be simply a XOR "encryption", therefore we can xor the first 8 bytes of the data we have with expected value and thus we get the xor key values. Next we xored everything with 12 bytes key (missing 4 bytes were 0) and we checked if the file contents look reasonable, and they did! There were some metadata that looked fine so our guess

## Objective

Reproduce the documented solution for sleeping guard and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Sleeping guard (Crypto, 50p)
- Sleeping guard (Crypto, 50p) (command 2)
- Sleeping guard (Crypto, 50p) (command 3)

## Tools

python, file

## Phases

### analysis: Sleeping guard (Crypto, 50p)

ENG PL In the task we get code: Which sends a png file over network, but we can see that there is some encryption involved and the key len is 12. Connecting to the server returns the encrypted data. 12 bytes is a lot to brute-force, but we know it should be a png so we know the first 8 bytes of the header: [137, 80, 78, 71, 13, 10, 26, 10]. We assumed this might be simply a XOR "encryption", therefore we can xor the first 8 bytes of the data we have with expected value and thus we get the xor ke

```python
import base64
from twisted.internet import reactor, protocol
import os

PORT = 9013

import struct
def get_bytes_from_file(filename):  
    return open(filename, "rb").read()  
    
KEY = "[CENSORED]"

def length_encryption_key():
    return len(KEY)

def get_magic_png():
    image = get_bytes_from_file("./sleeping.png")
    encoded_string = base64.b64encode(image)
    key_len = length_encryption_key()
    print 'Sending magic....'
    if key_len != 12:
        return ''
    return encoded_string 
    

class MyServer(protocol.Protocol):
    def connectionMade(self):
        resp = get_magic_png()
        self.transport.write(resp)

class MyServerFactory(protocol.Factory):
    protocol = MyServer

factory = MyServerFactory()
reactor.listenTCP(PORT, factory)
reactor.run()
```

**Expected:** returns the encrypted data.

### analysis: Sleeping guard (Crypto, 50p) (command 2)

ENG PL In the task we get code: Which sends a png file over network, but we can see that there is some encryption involved and the key len is 12. Connecting to the server returns the encrypted data. 12 bytes is a lot to brute-force, but we know it should be a png so we know the first 8 bytes of the header: [137, 80, 78, 71, 13, 10, 26, 10]. We assumed this might be simply a XOR "encryption", therefore we can xor the first 8 bytes of the data we have with expected value and thus we get the xor ke

```python
import base64
import binascii
import codecs
import socket

def get_initial_key(decoded):
    expected = [137, 80, 78, 71, 13, 10, 26, 10]
    xor_key = [-1 for i in range(12)]
    for i in range(8):
        xor_key[i] = ord(decoded[i]) ^ expected[i]
    print(xor_key)

def decrypt(decoded):
    xor_key = [87, 111, 65, 104, 95, 65, 95, 75, 101, 121, 33, 63] # recovered key
    result = ""
    for i in range(len(decoded)):
        result += chr(ord(decoded[i]) ^ xor_key[i % 12])
    print(xor_key)
    return result

url = "crypto.chal.csaw.io"
port = 8000
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((url, port))
data = ""

while True:
    data += s.recv(9999)
    if data.endswith("VyYEJhvvHSvn"):
        break
try:
    decoded = base64.b64decode(data)
    decrypted = decrypt(decoded)
    with codecs.open("img.png", "wb") as output_file:
        output_file.write(decrypted)
except Exception as ex:
    print ex
```

**Expected:** returns the encrypted data.

### analysis: Sleeping guard (Crypto, 50p) (command 3)

ENG PL In the task we get code: Which sends a png file over network, but we can see that there is some encryption involved and the key len is 12. Connecting to the server returns the encrypted data. 12 bytes is a lot to brute-force, but we know it should be a png so we know the first 8 bytes of the header: [137, 80, 78, 71, 13, 10, 26, 10]. We assumed this might be simply a XOR "encryption", therefore we can xor the first 8 bytes of the data we have with expected value and thus we get the xor ke

```python
import base64
from twisted.internet import reactor, protocol
import os

PORT = 9013

import struct
def get_bytes_from_file(filename):  
    return open(filename, "rb").read()  
    
KEY = "[CENSORED]"

def length_encryption_key():
    return len(KEY)

def get_magic_png():
    image = get_bytes_from_file("./sleeping.png")
    encoded_string = base64.b64encode(image)
    key_len = length_encryption_key()
    print 'Sending magic....'
    if key_len != 12:
        return ''
    return encoded_string 
    

class MyServer(protocol.Protocol):
    def connectionMade(self):
        resp = get_magic_png()
        self.transport.write(resp)

class MyServerFactory(protocol.Factory):
    protocol = MyServer

factory = MyServerFactory()
reactor.listenTCP(PORT, factory)
reactor.run()
```

**Expected:** returns the encrypted data.

## Source

- Repository: `p4-team/ctf`
- Path: `2016-09-16-csaw/sleeping_guard/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-16-csaw/sleeping_guard/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
