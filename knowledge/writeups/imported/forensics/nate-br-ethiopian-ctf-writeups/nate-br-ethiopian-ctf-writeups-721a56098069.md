# The Rogue ATM Switch — ISO 8583 Covert Payload

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F6E1DA692EE8B89F`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/CBE Cyber Month CTF/network/The Rogue ATM Switch — ISO 8583 Covert Payload.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/CBE%20Cyber%20Month%20CTF/network/The%20Rogue%20ATM%20Switch%20—%20ISO%208583%20Covert%20Payload.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** BunaByte
**Difficulty:** 

## Description

An ATM terminal (TERM4092, {target_ip}) sent anomalous traffic to the financial switch ({target_ip}:5000). A covert payload was injected through the ISO 8583 gateway and protected with the terminal's session security. Capture: financial_switch_dump.pcap (42 packets)

## Concept

An ATM terminal (TERM4092, {target_ip}) sent anomalous traffic to the financial switch ({target_ip}:5000). A covert payload was injected through the ISO 8583 gateway and protected with the terminal's session security. Capture: financial_switch_dump.pcap (42 packets)

## Objective

Reproduce the documented solution for The Rogue ATM Switch — ISO 8583 Covert Payload and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Sign-on key material (frames 1–2)
- 2. Covert field 48 (frame 32)
- 3. CBC IV
- 4. Decrypt

## Tools

openssl

## Phases

### analysis: 1. Sign-on key material (frames 1–2)

The 0800/0810 sign-on exchange carries field 53 twice: Session key: Parsing quirk: in this capture field 53 is encoded with a 3-digit 016 length prefix rather than as a fixed 16-byte field. Strip it before using the key material.

Documented artifact:
key = k1 XOR k2 = d8ef8d14e3814651934bacc4c14465de

### analysis: 2. Covert field 48 (frame 32)

Frame 32 is a 0210 response. Its field 48 (LLLVAR, length 051) holds a proprietary TLV: Tag DF20 Length 0x30 = 48 bytes Value = AES-128-CBC ciphertext (3 blocks, PKCS#7 padded)

**Expected:** f2ada3804c2fa3468619487d038d6809
3af311ef35859821096bcb99b3d74794
3e67de7f3f475339380e00c9271ec68f

### analysis: 3. CBC IV

The IV is not transmitted separately; it is derived from transaction fields:

Documented artifact:
IV = F37 RRN (883920194810) + last4(F11 STAN = 000109)
   = "8839201948100109"          (16 ASCII bytes)

### exploitation: 4. Decrypt

The plaintext is 39 bytes of flag + nine 0x09 PKCS#7 padding bytes = 48.

Documented artifact:
plaintext = AES-128-CBC(key, IV).decrypt(ciphertext)
          = "[REDACTED]"

### exploitation: Decryption

The ciphertext and key derived from the ISO 8583 frame and track-2 data decrypt cleanly via standard OpenSSL CLI to yield the plaintext.

```bash
echo -n "f2ada3804c2fa3468619487d038d68093af311ef35859821096bcb99b3d747943e67de7f3f475339380e00c9271ec68f" | xxd -r -p | \
  openssl enc -d -aes-128-cbc -K d8ef8d14e3814651934bacc4c14465de -iv $(echo -n "8839201948100109" | xxd -p)
```

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/CBE Cyber Month CTF/network/The Rogue ATM Switch — ISO 8583 Covert Payload.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/CBE%20Cyber%20Month%20CTF/network/The%20Rogue%20ATM%20Switch%20—%20ISO%208583%20Covert%20Payload.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
