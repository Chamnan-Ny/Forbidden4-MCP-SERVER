# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F493C89096637788`
> Repository: hackthebox/university-ctf-2025
> Original path: crypto/Disguised/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/crypto/Disguised/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

Disguised ​ 8th November 2025 ​ Prepared By: rasti ​ Challenge Author(s): rasti ​ Difficulty: Medium

## Concept

Let us start by analyzing server.py. The goal is clearly to login as admin and get the flag: The login method accepts the id and the username of the user that we are trying to login as and their encrypted token. Given the user id and the username (and the value of a secret key), the real encrypted token is reconstructed and verified against the provided encrypted token. If the token is verified and the username is TinselwickAdmin and the provided user id is 0, we get the flag. We know the target username and the target user id, the only thing that remains unknown is the secret key. The HearthProtoctol class is initialized with an instance of the SnowCipher which receives a random 32-byte str

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Good knowledge of the AES internals
- Good familiriazation with Python source code auditing
- Know how to identify cryptosystems from cryptographic constants such as S-boxes.
- Good knowledge of PKCS#7 padding
- Know about graph traversal algorithms, such as DFS.

## Tools

python, pwntools, pycryptodome, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def login(self, uid, username, token):
    snowprint = hashlib.shake_256(self.cipher.KEY + username + str(uid).encode()).digest(64)
    real_token = self.cipher.encrypt(json.dumps({"s": snowprint.hex(), "i": uid}).encode())
    if real_token == token:
        if uid == self.admin_uid and username == b'TinselwickAdmin':
            return { "success": f"Warm greetings, admin! Your Starshard scroll: {open('flag.txt').read()}" }
        else:
            return { "success": f"Welcome {username.decode()}! No Starshard scrolls for you today." }
    else:
        return { "error": "Frostbitten session token. Identity unclear." }
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
class HearthProtocol:
    def __init__(self, cipher):
        self.cipher = cipher
        self.admin_uid = 0
        self.uid = 1

class SnowCipher:
    def __init__(self, key):
        self.KEY = key

prot = HearthProtocol(SnowCipher(os.urandom(32)))
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def register(self, username):
    if self.uid >= 32:
        return { "error": "The Hearth Registry is full for now... try again after the solstice." }
    snowprint = hashlib.shake_256(self.cipher.KEY + username + str(self.uid).encode()).digest(64)
    token = <REDACTED_SECRET>"s": snowprint.hex(), "i": self.uid}).encode())
    self.uid += 1
    return { "token": token.hex() }
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def encrypt_block(self, block):
    rk = _ek(self.KEY)
    s = b2m(block)
    s = self._ark(s, rk[0])
    s = self._sb(s)
    s = self._sr(s)
    s = self._mc(s)
    s = self._ark(s, rk[1])
    return m2b(s)
    
  def encrypt(self, m):
      plaintext = pad(m, 16)
      return b''.join(self.encrypt_block(plaintext[i:i+16]) for i in range(0, len(plaintext), 16))
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
def _sb(self, s, b=B):
    return [[b[val] for val in row] for row in s]

def _sr(self, s):
    res = [s[i].copy() for i in range(4)]
    res[0][1], res[1][1], res[2][1], res[3][1] = res[1][1], res[2][1], res[3][1], res[0][1]
    res[0][2], res[1][2], res[2][2], res[3][2] = res[2][2], res[3][2], res[0][2], res[1][2]
    res[0][3], res[1][3], res[2][3], res[3][3] = res[3][3], res[0][3], res[1][3], res[2][3]
    return res

def _mc(self, s):
    return [_msc(s[i].copy()) for i in range(4)]

def _ark(self, s, k):
    return [[t[0] ^ t[1] for t in list(zip(row[0], row[1]))] for row in zip(s, k)]
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
B = (
    0x63, 0x7C, 0x77, 0x7B, 0xF2, 0x6B, 0x6F, 0xC5, 0x30, 0x01, 0x67, 0x2B, 0xFE, 0xD7, 0xAB, 0x76,
    0xCA, 0x82, 0xC9, 0x7D, 0xFA, 0x59, 0x47, 0xF0, 0xAD, 0xD4, 0xA2, 0xAF, 0x9C, 0xA4, 0x72, 0xC0,
  	# REDACTED
)
```

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `crypto/Disguised/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/crypto/Disguised/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
