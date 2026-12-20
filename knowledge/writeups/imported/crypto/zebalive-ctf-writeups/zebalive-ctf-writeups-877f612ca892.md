# S3cur3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7131C4EE9E7D9B5B`
> Repository: ZebaLive/ctf-writeups
> Original path: docs/2026/bsides-vilnius/crypto/s3cur3/writeup.md
> Source: https://github.com/ZebaLive/ctf-writeups/blob/dbf15d82f8ec91bab6a2e1198691d8cfe38a7516/docs/2026/bsides-vilnius/crypto/s3cur3/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The challenge hands you three things: an RSA public key (pub.pem), an RSA-encrypted blob (secret.enc), and a PCAP of a TLS 1.2 session to router.internal.bsides.local. The handshake uses TLS_RSA_WITH_AES_128_CBC_SHA, so whoever owns the server's RSA private key can decrypt the session outright. The "vibecoded" key generator gave itself away: it reused a prime between the throwaway pub.pem and the server certificate, so gcd(n_pub, n_cert) factors the server modulus instantly. Rebuild the private key, hand it to Wireshark, and the decrypted GET /admin response carries the flag.

## Concept

Reproduce the documented solution for S3cur3 and recover the flag.

## Objective

Reproduce the documented solution for S3cur3 and recover the flag.

## Prerequisites

- Python 3 with the cryptography library tshark / Wireshark (TLS RSA key decryption + HTTP object export)

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Recover the key and decrypt the session
- Recover the key and decrypt the session (command 2)
- Flag

## Tools

python, wireshark, tshark

## Phases

### exploitation: Recover the key and decrypt the session

The assert p * q == n passing was the giveaway moment — the shared prime really was there, so the private key reconstruction was exact. Once tshark had the key in its rsa_keys UAT, it transparently decrypted the RSA-keyed session and let me export the HTTP object, and the /admin response handed over the flag: The flag answers its own question: yes, sharing a prime is exactly that bad.

```bash
# 1. Extract the server certificate from the PCAP
tshark -r traffic.pcapng -Y 'tls.handshake.type == 11' \
    -T fields -e tls.handshake.certificate 2>/dev/null | head -1 > /tmp/cert.hex

python3  ~/.config/wireshark/rsa_keys
mkdir -p /tmp/httpobj
tshark -r traffic.pcapng --export-objects 'http,/tmp/httpobj' -Y 'tcp.port==4443' >/dev/null

# 3. Grab the flag from the admin response
grep -oE 'BSIDES\{[^}]+\}' /tmp/httpobj/admin
```

### exploitation: Recover the key and decrypt the session (command 2)

The assert p * q == n passing was the giveaway moment — the shared prime really was there, so the private key reconstruction was exact. Once tshark had the key in its rsa_keys UAT, it transparently decrypted the RSA-keyed session and let me export the HTTP object, and the /admin response handed over the flag: The flag answers its own question: yes, sharing a prime is exactly that bad.

Documented artifact:

### flag_recovery: Flag

← Back to BSides Vilnius 2026

Documented artifact:

## Source

- Repository: `ZebaLive/ctf-writeups`
- Path: `docs/2026/bsides-vilnius/crypto/s3cur3/writeup.md`
- Commit: `dbf15d82f8ec91bab6a2e1198691d8cfe38a7516`
- URL: https://github.com/ZebaLive/ctf-writeups/blob/dbf15d82f8ec91bab6a2e1198691d8cfe38a7516/docs/2026/bsides-vilnius/crypto/s3cur3/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
