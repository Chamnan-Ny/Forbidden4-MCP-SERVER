# weebox.py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC43A74D0AF4B051`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/THCon/2021/crypto/weebox.py/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/THCon/2021/crypto/weebox.py/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Ctfs
**Difficulty:** 

## Description

Public ctfs write-up for weebox.py.

## Concept

Reproduce the documented solution for weebox.py and recover the flag.

## Objective

Reproduce the documented solution for weebox.py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```py
% python weebox.py bonjour
signature: 6d6c3064db439812dedbe1ad676d5a404cf19a7b40327396baf70f072e95797a37e394e59e8f323a5dd2e1fd1c58b181015c9ae01c822e1b08f811b0c90b59bb
public key: 9274d0bb1bd842d732a3ddc415032e45efa0130d8140a4fa77e67e284224968e
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```text
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

cipher = Cipher(algorithms.AES(bytes(32)), modes.ECB())
decryptor = cipher.decryptor()
print(decryptor.update(private_key) + decryptor.finalize()) # <REDACTED_FLAG>
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/THCon/2021/crypto/weebox.py/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/THCon/2021/crypto/weebox.py/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
