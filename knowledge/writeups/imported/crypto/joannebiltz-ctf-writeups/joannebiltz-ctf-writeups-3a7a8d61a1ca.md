# Secret Code, 186 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCF29573B85D11C2`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_buckeye_ctf/crypto_secret_code/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_buckeye_ctf/crypto_secret_code/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2023 Buckeye CTF
**Difficulty:** 

## Description

From the description we can assume that snub_wrestle is the xor key. What we have to do is to xor the encrypted flag with this key. After some confusion and trial and error it turned out that the colons needed to be removed, so the first byte would be 0x11 rather than 0x01. After this the remaining part is straight forward. Converting snub_wrestle to hex = 73 6E 75 62 5F 77 72 65 73 74 6C 65 We need to xor each character of the original flag string with each character of the secret key snub_wrestle so we need a for loop.

## Concept

From the description we can assume that snub_wrestle is the xor key. What we have to do is to xor the encrypted flag with this key. After some confusion and trial and error it turned out that the colons needed to be removed, so the first byte would be 0x11 rather than 0x01. After this the remaining part is straight forward. Converting snub_wrestle to hex = 73 6E 75 62 5F 77 72 65 73 74 6C 65 We need to xor each character of the original flag string with each character of the secret key snub_wrestle so we need a for loop.

## Objective

Reproduce the documented solution for Secret Code, 186 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

From the description we can assume that snub_wrestle is the xor key. What we have to do is to xor the encrypted flag with this key. After some confusion and trial and error it turned out that the colons needed to be removed, so the first byte would be 0x11 rather than 0x01. After this the remaining part is straight forward. Converting snub_wrestle to hex = 73 6E 75 62 5F 77 72 65 73 74 6C 65 We need to xor each character of the original flag string with each character of the secret key snub_wres

Documented artifact:
encrypted_message_hex = "110d01042413420b540033091c5e1e3d2a272d161d010e3a043c10110b1b1b0b1409"

xor_key = "snub_wrestle"

encrypted_message = [int(encrypted_message_hex[i:i+2], 16) for i in range(0, len(encrypted_message_hex), 2)]

key = [ord(char) for char in xor_key]

decrypted_message = []

for i in range(len(encrypted_message)):
    decrypted_char = encrypted_message[i] ^ key[i % len(key)]
    decrypted_message.append(decrypted_char)

decrypted_message = ''.join([chr(char) for char in decrypted_message])

print("decode", decrypted_message)

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_buckeye_ctf/crypto_secret_code/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_buckeye_ctf/crypto_secret_code/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
