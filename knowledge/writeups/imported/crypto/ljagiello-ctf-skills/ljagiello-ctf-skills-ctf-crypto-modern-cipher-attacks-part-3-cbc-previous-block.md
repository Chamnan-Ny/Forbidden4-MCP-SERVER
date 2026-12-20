# CTF Crypto - Modern Cipher Attacks (Part 3) - CBC Previous-Block Byte Flipping for Cookie Privilege Escalation (picoCTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2DE30CD8804F840A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#cbc-previous-block-byte-flipping-for-cookie-privilege-escalation-picoctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Secured Logon): Server stores {"username": "...", "admin": 0, ...} encrypted with AES-CBC + base64, returned as a cookie. No MAC. To escalate from admin: 0 to admin: 1, locate the byte offset of '0' inside some plaintext block P_{n+1}, then XOR the corresponding byte in the *previous* ciphertext block C_n with ord('0') ^ ord('1'). The attacker block C_n decrypts to garbage (which may break the preceding JSON field), but the targeted byte in P_{n+1} flips cleanly because P_{n+1} = AES_dec(C_{n+1}) XOR C_n.

## Concept

Apply the documented CBC Previous-Block Byte Flipping for Cookie Privilege Escalation (picoCTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented CBC Previous-Block Byte Flipping for Cookie Privilege Escalation (picoCTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Secured Logon): Server stores {"username": "...", "admin": 0, ...} encrypted with AES-CBC + base64, returned as a cookie. No MAC. To escalate from admin: 0 to admin: 1, locate the
- CBC Previous-Block Byte Flipping for Cookie Privilege Escalation (picoCTF 2018)

## Tools

python

## Phases

### analysis: Recognize CBC Previous-Block Byte Flipping for Cookie Privilege Escalation (picoCTF 2018)

(Secured Logon): Server stores {"username": "...", "admin": 0, ...} encrypted with AES-CBC + base64, returned as a cookie. No MAC. To escalate from admin: 0 to admin: 1, locate the byte offset of '0' inside some plaintext block P_{n+1}, then XOR the corresponding byte in the *previous* ciphertext block C_n with ord('0') ^ ord('1'). The attacker block C_n decrypts to garbage (which may break the preceding JSON field), but the targeted byte in P_{n+1} flips cleanly because P_{n+1} = AES_dec(C_{n+1}) XOR C_n.

### exploitation: CBC Previous-Block Byte Flipping for Cookie Privilege Escalation (picoCTF 2018)

Apply the documented cbc previous-block byte flipping for cookie privilege escalation (picoctf 2018) technique with challenge-specific parameters and inspect the result.

```python
from base64 import b64encode, b64decode

cookie = b64decode(stolen_cookie)              # IV || C1 || C2 || ... (or C0||... )
buf    = bytearray(cookie)

# Block layout for plaintext {'username': '', 'admin': 0, 'password': ''}:
#   block 1: "{'username': '',"      <- will decrypt to garbage after flip
#   block 2: " 'admin': 0, 'pa"      <- target byte 10 (the '0')
#   block 3: "ssword': ''}"

# To flip byte 10 of plaintext block 2, XOR byte 10 of ciphertext block 1.
# cookie is IV || C1 || C2 || ..., so C1 starts at index 16: 16 + 10 = 26
offset = 26
buf[offset] ^= ord('0') ^ ord('1')             # 0x30 ^ 0x31 = 0x01

forged_cookie = b64encode(bytes(buf)).decode()
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#cbc-previous-block-byte-flipping-for-cookie-privilege-escalation-picoctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
