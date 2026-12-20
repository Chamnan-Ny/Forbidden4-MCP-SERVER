# StegoRSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D303B38A7E460F87`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: Cryptography/stego_rsa.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Cryptography/stego_rsa.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `image_steganography`
**Platform:** Unknown
**Difficulty:** 

## Description

A message has been encrypted using RSA. The public key is gone… but someone might have been careless with the private key. Can you recover it and decrypt the message? Two files are provided: image.jpg flag.enc

## Concept

The challenge hints that the RSA private key may be hidden inside the image. The first step is to inspect the image for embedded data. Running binwalk: This showed only the JPEG structure, meaning the hidden data was likely embedded using a steganography tool.

## Objective

Reproduce the documented solution for StegoRSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Extract Hidden Data
- Decrypt the Encrypted Message

## Tools

file, binwalk, steghide, openssl

## Phases

### analysis: Initial Analysis

The challenge hints that the RSA private key may be hidden inside the image. The first step is to inspect the image for embedded data. Running binwalk: This showed only the JPEG structure, meaning the hidden data was likely embedded using a steganography tool.

```bash
binwalk image.jpg
```

**Expected:** showed only the JPEG structure, meaning the hidden data was likely embedded using a steganography tool.

### exfiltration: Extract Hidden Data

A common tool for CTF steganography challenges is steghide. Extract hidden files from the image: This extracts a hidden file containing the RSA private key:

```bash
steghide extract -sf image.jpg
```

**Expected:** private.pem

### exploitation: Decrypt the Encrypted Message

The challenge also provides an encrypted file: Since we now have the private key, we can decrypt the ciphertext using OpenSSL. This command decrypts the RSA-encrypted message using the recovered private key.

```bash
openssl pkeyutl -decrypt -inkey private.pem -in flag.enc
```

**Expected:** flag.enc

## Lessons Learned

- Steganography is often used to hide cryptographic material
- Images can contain hidden files that are not visible normally
- steghide is a common tool used in CTF stego challenges
- If a private RSA key leaks, encrypted messages can be decrypted easily

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `Cryptography/stego_rsa.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Cryptography/stego_rsa.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
