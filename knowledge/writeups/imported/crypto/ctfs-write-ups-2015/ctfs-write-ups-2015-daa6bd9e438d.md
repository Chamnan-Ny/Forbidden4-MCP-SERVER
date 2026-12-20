# TUM CTF Teaser 2015: bad apple

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46673DAA7CAC80B4`
> Repository: ctfs/write-ups-2015
> Original path: tum-ctf-teaser-2015/crypto/bad_apple/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/tum-ctf-teaser-2015/crypto/bad_apple/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Tum CTF Teaser 2015
**Difficulty:** 

## Description

by f0rki The code for the service is pretty small and given the low amount of points it will be pretty straight forward. The service expects a message with a very simple format: If the service cannot verify the tag it will just print bad. Otherwise if it contains the string hello pls it will return the string hello and if it contains the string flag pls it will return the flag. Additionally we are given the content of good.bin, which is a valid message that contains the hello pls string. Obviously our goal is to craft a valid message that contains the string to print the flag. If we look at the computation of the tag, it is just SHA256(K || M). This is a very unfortunate implementation of an

## Concept

by f0rki The code for the service is pretty small and given the low amount of points it will be pretty straight forward. The service expects a message with a very simple format: If the service cannot verify the tag it will just print bad. Otherwise if it contains the string hello pls it will return the string hello and if it contains the string flag pls it will return the flag. Additionally we are given the content of good.bin, which is a valid message that contains the hello pls string. Obviously our goal is to craft a valid message that contains the string to print the flag. If we look at the computation of the tag, it is just SHA256(K || M). This is a very unfortunate implementation of an

## Objective

Reproduce the documented solution for TUM CTF Teaser 2015: bad apple and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, pwntools, pycryptodome

## Phases

### analysis: Write-up

by f0rki The code for the service is pretty small and given the low amount of points it will be pretty straight forward. The service expects a message with a very simple format: If the service cannot verify the tag it will just print bad. Otherwise if it contains the string hello pls it will return the string hello and if it contains the string flag pls it will return the flag. Additionally we are given the content of good.bin, which is a valid message that contains the hello pls string. Obvious

```python
#!/usr/bin/env python3
import sys, binascii
from Crypto.Hash import SHA256

key = open('key.bin', 'rb').read()

message = sys.stdin.buffer.read(0x100)
if len(message) < SHA256.digest_size:
  print('len')
  exit(0)

tag, message = message[:SHA256.digest_size], message[SHA256.digest_size:]

if SHA256.new(key + message).digest() != tag:
  print('bad')
  exit(0)

if b'hello pls' in message:
  print('hello')
if b'flag pls' in message:
  print(open('flag.txt', 'r').read())
```

**Expected:** [tag][message]

### analysis: Write-up (command 2)

by f0rki The code for the service is pretty small and given the low amount of points it will be pretty straight forward. The service expects a message with a very simple format: If the service cannot verify the tag it will just print bad. Otherwise if it contains the string hello pls it will return the string hello and if it contains the string flag pls it will return the flag. Additionally we are given the content of good.bin, which is a valid message that contains the hello pls string. Obvious

```python
from pwn import *
from base64 import b16encode, b16decode
from hashpumpy import hashpump

taglen = 256 / 8
tag = None
orig_msg = None
append_msg = "flag pls"

with open("./good.bin") as f:
    tag = f.read(taglen)
    orig_msg = f.read()

log.info("original tag was: \n" + hexdump(tag))
log.info("original message was: " + orig_msg)

def check_for_flag(msg):
    """send msg to service and check if we received the flag"""
    rem = remote("1.ctf.link", 1027)
    rem.send(msg)
    rem.shutdown("write")
    data = rem.recv()
    rem.close()
    if "bad" in data:
        return False
    m = re.search("(<REDACTED_FLAG>", data)
    if m:
        log.info("hooray found the flag: " + m.groups()[0])
        return True
    log.info("received\n" + hexdump(data))
    return False

def perform_hlext(tag, orig_msg, append_msg, keylen):
    """take the tag and the orig_msg, perform hash length extension
    for the given key length.
    returns [tag][message]"""
    newdgst, newmsg = hashpump(b16encode(tag),
                               orig_msg,
                               append_msg,
                               keylen)
    log.info("hashpump returned: \ndigest: {}\nmsg: {}"
             .format(newdgst, repr(newmsg)))
    return b16decode(newdgst.strip().upper()) + newmsg

# bruteforce the key length
for i in range(256):
    log.info("Trying key length {}".format(i))
    m = perform_hlext(tag, orig_msg, append_msg, i)
    if check_for_flag(m):
        break
```

**Expected:** [tag][message]

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `tum-ctf-teaser-2015/crypto/bad_apple/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/tum-ctf-teaser-2015/crypto/bad_apple/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
