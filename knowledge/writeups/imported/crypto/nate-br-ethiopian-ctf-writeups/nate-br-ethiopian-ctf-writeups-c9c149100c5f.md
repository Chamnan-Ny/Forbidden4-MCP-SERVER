# CBE CYBER MONTH CTF — Double-Dip (AES-128-CTR Nonce Reuse)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7091FD3067815B83`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/CBE Cyber Month CTF/crypto/Double-Dip — AES-CTR Nonce Reuse.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/CBE%20Cyber%20Month%20CTF/crypto/Double-Dip%20—%20AES-CTR%20Nonce%20Reuse.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** BunaByte
**Difficulty:** 

## Description

Nexus Bank's notification system encrypts SWIFT-style payment confirmations with AES-128-CTR. Two confirmations were captured: transfer_almaz.enc — transfer to Almaz transfer_abebe.enc — transfer to Abebe (contains the flag) bank_log.txt leaks Almaz's plaintext and notes: Notification module v2.1 — nonce rotation disabled (ticket #NB-4471)

## Concept

AES-CTR turns a block cipher into a stream cipher: each plaintext byte is XORed with a keystream byte. The keystream depends on the key, the nonce, and the counter. Because nonce rotation was disabled, both confirmations reuse the same keystream: This is a two-time pad. Knowing one plaintext recovers the keystream and thus the other plaintext:

## Objective

Reproduce the documented solution for CBE CYBER MONTH CTF — Double-Dip (AES-128-CTR Nonce Reuse) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Vulnerability
- Vulnerability (command 2)
- The second bug: trimmed fixed-width padding
- The second bug: trimmed fixed-width padding (command 2)

## Tools

python

## Phases

### analysis: Vulnerability

AES-CTR turns a block cipher into a stream cipher: each plaintext byte is XORed with a keystream byte. The keystream depends on the key, the nonce, and the counter. Because nonce rotation was disabled, both confirmations reuse the same keystream: This is a two-time pad. Knowing one plaintext recovers the keystream and thus the other plaintext:

Documented artifact:
C1 = P1 XOR KS
C2 = P2 XOR KS

### analysis: Vulnerability (command 2)

AES-CTR turns a block cipher into a stream cipher: each plaintext byte is XORed with a keystream byte. The keystream depends on the key, the nonce, and the counter. Because nonce rotation was disabled, both confirmations reuse the same keystream: This is a two-time pad. Knowing one plaintext recovers the keystream and thus the other plaintext:

Documented artifact:
KS = C1 XOR P1
P2 = C2 XOR KS

### analysis: The second bug: trimmed fixed-width padding

The log line is only 55 bytes: but each ciphertext is 79 bytes. The confirmation is a fixed-width record, and the log viewer trimmed the trailing spaces. Padding the leaked line with 24 spaces restores the true 79-byte plaintext: That yields the complete keystream for all 79 bytes, so Abebe's confirmation decrypts in full — no guessing.

Documented artifact:
SWIFT: FROM=NEXUSBANK TO=ALMAZ AMT=10000.00 REF=TXN0042

### analysis: The second bug: trimmed fixed-width padding (command 2)

The log line is only 55 bytes: but each ciphertext is 79 bytes. The confirmation is a fixed-width record, and the log viewer trimmed the trailing spaces. Padding the leaked line with 24 spaces restores the true 79-byte plaintext: That yields the complete keystream for all 79 bytes, so Abebe's confirmation decrypts in full — no guessing.

```python
p_almaz = leaked.ljust(len(c_almaz), b" ")
```

### exploitation: Recovery

Recovered confirmation:

```python
C1 = bytes.fromhex(open("transfer_almaz.enc").read().strip())
C2 = bytes.fromhex(open("transfer_abebe.enc").read().strip())
P1 = b"SWIFT: FROM=NEXUSBANK TO=ALMAZ AMT=10000.00 REF=TXN0042"
P1 = P1.ljust(len(C1), b" ")

ks = bytes(a ^ b for a, b in zip(C1, P1))
P2 = bytes(a ^ b for a, b in zip(C2, ks))
```

### exploitation: Recovery (command 2)

Recovered confirmation:

Documented artifact:
SWIFT: FROM=NEXUSBANK TO=ABEBE AMT=99999.99 REF=[REDACTED]

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/CBE Cyber Month CTF/crypto/Double-Dip — AES-CTR Nonce Reuse.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/CBE%20Cyber%20Month%20CTF/crypto/Double-Dip%20—%20AES-CTR%20Nonce%20Reuse.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
