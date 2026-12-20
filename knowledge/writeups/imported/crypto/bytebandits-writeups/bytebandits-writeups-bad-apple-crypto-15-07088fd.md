# bad apple (crypto 15)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4CB8DB45215C87DF`
> Repository: ByteBandits/writeups
> Original path: tum-ctf-teaser-2015/crypto/bad_apple/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/tum-ctf-teaser-2015/crypto/bad_apple/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Tum CTF Teaser 2015
**Difficulty:** 

## Description

Public tum ctf teaser 2015 write-up for bad apple (crypto 15).

## Concept

Reproduce the documented solution for bad apple (crypto 15) and recover the flag.

## Objective

Reproduce the documented solution for bad apple (crypto 15) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/4 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Baby's 1st

ctf.link/assets/downloads/cry/bad_apple.tar.xz

try:
    ncat 1.ctf.link 1027 < good.bin
expect:
    "hello"

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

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

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
xxd good.bin
0000000: 2628 455f 6617 ecea 0248 95a4 8578 ebce  &(E_f....H...x..
0000010: 00fa 9204 983d 09b6 d175 7d05 dc43 0567  .....=...u}..C.g
0000020: 6865 6c6c 6f20 706c 73                   hello pls
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
import hashpumpy
original='hello pls'
add='flag pls'
hash_old='2628455f6617ecea024895a48578ebce00fa9204983d09b6d1757d05dc430567'
limit=100
for i in xrange(limit):
	f=open('lol/'+str(i),'w')
	l=hashpumpy.hashpump(hash_old,original,add,i)
	f.write(l[0].decode('hex')+l[1])
	f.close()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
for i in {1..100}; do ncat 1.ctf.link 1027 

bad
^C
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `tum-ctf-teaser-2015/crypto/bad_apple/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/tum-ctf-teaser-2015/crypto/bad_apple/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
