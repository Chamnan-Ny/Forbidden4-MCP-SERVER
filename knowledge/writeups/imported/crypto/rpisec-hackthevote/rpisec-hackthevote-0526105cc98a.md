# sol

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7C8D56F74D00765`
> Repository: RPISEC/HackTheVote
> Original path: 2016/crypto/boxesOfBallots/sol/README.md
> Source: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/crypto/boxesOfBallots/sol/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2016
**Difficulty:** 

## Description

Boxes of Ballots Leaking information Interestingly enough, we don't get any source code for the Of course that would be too easy, and the key argument is ignored, and the real key is used. But our ciphertext is considerable longer than it should be. Could they be appending data to our ciphertext? We can confirm again that they don't mutate our input in debug mode. Recovering secret The server appends data to user input, and then encrypts it. where U is user data and S is secret. An attacker simply makes a map of all 256 possible ciphertexts, and then does a lookup. This can be performed again and again to fully recover the appended secret.

## Concept

Boxes of Ballots Leaking information Interestingly enough, we don't get any source code for the Of course that would be too easy, and the key argument is ignored, and the real key is used. But our ciphertext is considerable longer than it should be. Could they be appending data to our ciphertext? We can confirm again that they don't mutate our input in debug mode. Recovering secret The server appends data to user input, and then encrypts it. where U is user data and S is secret. An attacker simply makes a map of all 256 possible ciphertexts, and then does a lookup. This can be performed again and again to fully recover the appended secret.

## Objective

Reproduce the documented solution for sol and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
ebug": true, "data": "BBBBBBBBBBBBBBBB", "op": "enc"}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** {"debug": true, "data": "BBBBBBBBBBBBBBBB", "op": "enc"}
[+] Remote Debugging Enabled
Traceback (most recent call last):
  File "./blocks.py", line 115, in dataReceived
    self.key = encData['key']
KeyError: 'key'

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** {"debug": true, "data": "BBBBBBBBBBBBBBBB", "op": "enc", "key": "AAAAAAAAAAAAAAAA"}
[+] Remote Debugging Enabled
{"Status": "ok", "data": "0134c8a2c19a4c9af41d8dd5f34916e0"}

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** {"debug": false, "data": "BBBBBBBBBBBBBBBB", "op": "enc", "key": "AAAAAAAAAAAAAAAA"}
[+] Remote Debugging Enabled
{"Status": "ok", "data": "adf983dcb5f1d388ba06074330c0b9194376b61c668693277c00a5f3649fdea4b7f7e2e12ce6610fd54de6768483bcb5"}

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** {"debug": true, "data": "BBBBBBBBBBBBBBBB", "op": "enc", "key": "AAAAAAAAAAAAAAA"}
[+] Remote Debugging Enabled
Traceback (most recent call last):
  File "./blocks.py", line 97, in encrypt_data
    enc = encrypt_cbc(self.key, self.iv, encData['data'])
  File "./blocks.py", line 62, in encrypt_cbc
    ctxt = encrypt_block(key,ctxt)
  File "./blocks.py", line 28, in encrypt_block
    encobj = AES.new(key, AES.MODE_ECB)
  File "/usr/lib/python2.7/dist-packages/Crypto/Cipher/AES.py", line 94, in new
    return AESCipher(key, *args, **kwargs)
  File "/usr/lib/python2.7/dist-packages/Crypto/Cipher/AES.py", line 59, in __init__
    blockalgo.BlockAlgo.__init__(self, _AES, key, *args, **kwargs)
  File "/usr/lib/python2.7/dist-packages/Crypto/Cipher/blockalgo.py", line 141, in __init__
    self._cipher = factory.new(key, *args, **kwargs)
ValueError: AES key must be either 16, 24, or 32 bytes long

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** UUUUUUUUUUUUUUUS

## Source

- Repository: `RPISEC/HackTheVote`
- Path: `2016/crypto/boxesOfBallots/sol/README.md`
- Commit: `266fab23b441169435aa9fbaa8814cf33250b293`
- URL: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/crypto/boxesOfBallots/sol/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
