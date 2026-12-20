# XOR Crypter Crypto200

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6DCA58CCB4ECF033`
> Repository: bl4de/ctf
> Original path: 2015/Ekoparty_CTF_2015/XOR_Crypter_Crypto200.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2015/Ekoparty_CTF_2015/XOR_Crypter_Crypto200.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2015
**Difficulty:** 

## Description

Description: The state of art on encryption, can you defeat it? CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA=

## Concept

Description: The state of art on encryption, can you defeat it? CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA=

## Objective

Reproduce the documented solution for XOR Crypter Crypto200 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python

## Phases

### exploitation: Solution

We get Python script used for encrypt the flag. Output of this script is Base64 string contains encrypted flag (CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA=) To resolve this, we have to create "decrypter". Here's my sample solution for this, maybe not state-of-the-art, but I was able to get the flag :) And here's output with flag:

```python
import struct
import sys
import base64

if len(sys.argv) != 2:
    print "Usage: %s data" % sys.argv[0]
    exit(0)

data = sys.argv[1]
padding = 4 - len(data) % 4
if padding != 0:
    data = data + "\x00" * padding

result = []
blocks = struct.unpack("I" * (len(data) / 4), data)
for block in blocks:
    result += [block ^ block >> 16]

output = ''
for block in result:
    output += struct.pack("I", block)

print base64.b64encode(output)
```

**Expected:** Output of this script is Base64 string contains encrypted flag (CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA=) To resolve this, we have to create "decrypter".

### exploitation: Solution (command 2)

We get Python script used for encrypt the flag. Output of this script is Base64 string contains encrypted flag (CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA=) To resolve this, we have to create "decrypter". Here's my sample solution for this, maybe not state-of-the-art, but I was able to get the flag :) And here's output with flag:

```python
#!/usr/bin/env python

import struct
import sys
import base64

data = base64.b64decode(sys.argv[1])
padding = 4 - len(data) % 4

if padding != 0:
    data = data + "\x00" * padding

print data

i = 0
padding = 4
output = ''
result = ''
while i > 16
        result += struct.pack("I", r)
    i += 4

print result
```

**Expected:** Output of this script is Base64 string contains encrypted flag (CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA=) To resolve this, we have to create "decrypter".

### exploitation: Solution (command 3)

We get Python script used for encrypt the flag. Output of this script is Base64 string contains encrypted flag (CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA=) To resolve this, we have to create "decrypter". Here's my sample solution for this, maybe not state-of-the-art, but I was able to get the flag :) And here's output with flag:

```bash
./test.py CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA=

<REDACTED_FLAG>
0 4
4 4
8 4
12 4
16 4
20 4
24 4
28 4
32 4
<REDACTED_FLAG>
```

**Expected:** Output of this script is Base64 string contains encrypted flag (CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA=) To resolve this, we have to create "decrypter".

## Source

- Repository: `bl4de/ctf`
- Path: `2015/Ekoparty_CTF_2015/XOR_Crypter_Crypto200.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2015/Ekoparty_CTF_2015/XOR_Crypter_Crypto200.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
