# Nuclear Sale

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B075A50B82455851`
> Repository: jon-brandy/hackthebox
> Original path: Categories/Cryptography/Nuclear Sale/README.md
> Source: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Cryptography/Nuclear%20Sale/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Plutonium Labs is a private laboratory experimenting with plutonium products. A huge sale is going to take place and our intelligence agency is interested in learning more about it. We have managed to intercept the traffic of their mail server. Can you find anything interesting?

## Concept

Plutonium Labs is a private laboratory experimenting with plutonium products. A huge sale is going to take place and our intelligence agency is interested in learning more about it. We have managed to intercept the traffic of their mail server. Can you find anything interesting?

## Objective

Reproduce the documented solution for Nuclear Sale and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- STEPS:
- FLAG

## Tools

pwntools, strings, file, wireshark

## Phases

### analysis: STEPS:

1. In this challenge we're given a pcap file. 2. At first i tried to ran strings to the file rather open it on wireshark. 3. Then found 3 things that could be our interest. ENCRYPTED INFORMATION 2 Ciphertext encrypted with unknown key 4. Since i'm not a fond in crypto, kinda confused what to do, then i found a message that indicate a XOR operations (?) 5. Since all encrypted text are XORed with the same key, hence we can apply this: RESULT 6. Got the flag!

```py
from pwn import * 

enc_info = '6b65813f4fe991efe2042f79988a3b2f2559d358e55f2fa373e53b1965b5bb2b175cf039'
cipher_1 = 'fd034c32294bfa6ab44a28892e75c4f24d8e71b41cfb9a81a634b90e6238443a813a3d34'
cipher_2 = 'de328f76159108f7653a5883decb8dec06b0fd9bc8d0dd7dade1f04836b8a07da20bfe70'

enc_bytes = unhex(enc_info)
cipher_1_bytes = unhex(cipher_1)
cipher_2_bytes = unhex(cipher_2)

#print(enc_bytes)
#print(cipher_1_bytes)
#print(cipher_2_bytes)

result = []
# [+] Decrypting starts here
for i, j in enumerate(enc_bytes):
    result.append(j ^ cipher_1_bytes[i] ^ cipher_2_bytes[i])

log.success(result)
flag = ""
for i in result:
    flag += chr(i)

log.success(flag)
```

### flag_recovery: FLAG

Perform the documented FLAG step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `jon-brandy/hackthebox`
- Path: `Categories/Cryptography/Nuclear Sale/README.md`
- Commit: `cb653705b9b2151d2446632c9c22f19e97d2ae29`
- URL: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Cryptography/Nuclear%20Sale/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
