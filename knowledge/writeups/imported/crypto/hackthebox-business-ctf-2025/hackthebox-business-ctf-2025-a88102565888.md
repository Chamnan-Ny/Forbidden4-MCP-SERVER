# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D9FEA29F578B8DFD`
> Repository: hackthebox/business-ctf-2025
> Original path: crypto/Early Bird/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/crypto/Early%20Bird/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Early Bird ​ 2nd May 2025 ​ Prepared By: rasti ​ Challenge Author: rasti ​ Difficulty: Medium ​ Classification: Official

## Concept

If we look at the verification.py script we can see that it consists of two core methods implementing RSA-related functionality. Namely, there is encrypt and decrypt_and_verify and some additional helper functions for data conversion and data hashing. An instance of the LicenseVerificationScheme class is initialized in views.py: In the constructor, an RSA-2048 key is generated and some other variables are initialized that will be analyzed later. Let us analyze the encrypt function. Apparently, it does not encrypt the message $M$ using textbook RSA but there is some fancy padding added to the message. With some research, we are able to identify this scheme which is quite popular and known as

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Familiar with python source code analysis
- Good skill on researching and identifying about common cryptographic schemes
- Good knowledge of how RSA works
- Good understanding of how RSA-OAEP works
- Familiarity with identifying side-channel attacks in custom implementations
- Read RFC specifications

## Tools

python, file, docker, pycryptodome, sage

## Phases

### exploitation: Source Code Analysis

If we look at the verification.py script we can see that it consists of two core methods implementing RSA-related functionality. Namely, there is encrypt and decrypt_and_verify and some additional helper functions for data conversion and data hashing. An instance of the LicenseVerificationScheme class is initialized in views.py: In the constructor, an RSA-2048 key is generated and some other variables are initialized that will be analyzed later. Let us analyze the encrypt function. Apparently, i

```python
scheme = None
@bp.before_request
def initialize_crypto():
    global scheme
    if not scheme:
        scheme = LicenseVerificationScheme(2048)
```

### exploitation: Source Code Analysis (command 2)

If we look at the verification.py script we can see that it consists of two core methods implementing RSA-related functionality. Namely, there is encrypt and decrypt_and_verify and some additional helper functions for data conversion and data hashing. An instance of the LicenseVerificationScheme class is initialized in views.py: In the constructor, an RSA-2048 key is generated and some other variables are initialized that will be analyzed later. Let us analyze the encrypt function. Apparently, i

```python
class LicenseVerificationScheme:
    def __init__(self, bits):
        self.key = RSA.generate(bits)
        self.L = str(self.key.n)[:72].encode()
        self.k = self.key.n.bit_length() // 8
        self.hLen = HF.digest_size
        self.PRO_TOKEN = token_bytes(64)
```

### exploitation: Source Code Analysis (command 3)

If we look at the verification.py script we can see that it consists of two core methods implementing RSA-related functionality. Namely, there is encrypt and decrypt_and_verify and some additional helper functions for data conversion and data hashing. An instance of the LicenseVerificationScheme class is initialized in views.py: In the constructor, an RSA-2048 key is generated and some other variables are initialized that will be analyzed later. Let us analyze the encrypt function. Apparently, i

```python
from Crypto.Hash import SHA512 as HF

def H_verify(self, src, target):
    return target == self.H(src)

def H(self, m):
    salt = HF.new(str(self.key.n).encode()).hexdigest()
    return PBKDF2(m, salt, self.hLen, count=1_333_337, hmac_hash_module=HF)
```

### analysis: Finding the vulnerability

By carefully reading section 7.1.2 in the RFC 8017 document, we can see that the challenge implementation is slightly modified. The important lines are highlighted below: Quoting the final note of the section 7.1.2: Note: Care must be taken to ensure that an opponent cannot distinguish the different error conditions in Step 3.g Indeed, an adversary cannot learn partial information about the decrypted message as the error string is exactly the same for any reason the error is thrown. However, the

```python
if Y != 0 or not self.H_verify(self.L, DB[:self.hLen]) or self.os2ip(PS) != 0:
		return { "ok": False, "error": "decryption error" }
```

### analysis: Finding the vulnerability (command 2)

By carefully reading section 7.1.2 in the RFC 8017 document, we can see that the challenge implementation is slightly modified. The important lines are highlighted below: Quoting the final note of the section 7.1.2: Note: Care must be taken to ensure that an opponent cannot distinguish the different error conditions in Step 3.g Indeed, an adversary cannot learn partial information about the decrypted message as the error string is exactly the same for any reason the error is thrown. However, the

```python
sage: %time H_verify(b'test123'*20, b'this_is_a_test')
CPU times: user 1.03 s, sys: 6.33 ms, total: 1.04 s
Wall time: 1.04 s
False
```

### analysis: Finding the vulnerability (command 3)

By carefully reading section 7.1.2 in the RFC 8017 document, we can see that the challenge implementation is slightly modified. The important lines are highlighted below: Quoting the final note of the section 7.1.2: Note: Care must be taken to ensure that an opponent cannot distinguish the different error conditions in Step 3.g Indeed, an adversary cannot learn partial information about the decrypted message as the error string is exactly the same for any reason the error is thrown. However, the

```python
sage: import time
sage: def slow_function():
....:     time.sleep(3)
....: 
sage: %time 1 == 1 or slow_function()
CPU times: user 10 µs, sys: 1 µs, total: 11 µs
Wall time: 13.1 µs
True
sage: %time 1 == 0 or slow_function()
CPU times: user 387 µs, sys: 1.44 ms, total: 1.83 ms
Wall time: 3.01 s
```

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `crypto/Early Bird/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/crypto/Early%20Bird/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
