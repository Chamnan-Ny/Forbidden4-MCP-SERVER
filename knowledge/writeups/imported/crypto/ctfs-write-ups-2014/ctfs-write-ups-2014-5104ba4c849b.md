# Sharif University Quals CTF 2014: Huge Key

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0EA71CA157557A34`
> Repository: ctfs/write-ups-2014
> Original path: su-ctf-quals-2014/huge_key/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/huge_key/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Su CTF Quals 2014
**Difficulty:** 

## Description

We are given two files, a ciphertxt.bin and a php file encipher.php: encipher.php It uses a key and a random generated IV to encrypt the contents of the unknown file flag.txt with the MCRYPT_RIJNDAEL_128 cipher, also known as the AES cipher. The author of this php file tries to load a 128 bit key by XORing the bytes of key with the contents of an unknown file hugekey.bin, however (s)he only sets the first two bytes of key. Therefore we can bruteforce the cleartext by decrypting ciphertext.bin with the AES cipher using all 65536 possible combinations of this key. The following code decrypts ciphertext.bin and prints all cleartexts matching the substring flag: rijndael.py Executing it reveals

## Concept

We are given two files, a ciphertxt.bin and a php file encipher.php: encipher.php It uses a key and a random generated IV to encrypt the contents of the unknown file flag.txt with the MCRYPT_RIJNDAEL_128 cipher, also known as the AES cipher. The author of this php file tries to load a 128 bit key by XORing the bytes of key with the contents of an unknown file hugekey.bin, however (s)he only sets the first two bytes of key. Therefore we can bruteforce the cleartext by decrypting ciphertext.bin with the AES cipher using all 65536 possible combinations of this key. The following code decrypts ciphertext.bin and prints all cleartexts matching the substring flag: rijndael.py Executing it reveals

## Objective

Reproduce the documented solution for Sharif University Quals CTF 2014: Huge Key and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, file

## Phases

### analysis: Write-up

We are given two files, a ciphertxt.bin and a php file encipher.php: encipher.php It uses a key and a random generated IV to encrypt the contents of the unknown file flag.txt with the MCRYPT_RIJNDAEL_128 cipher, also known as the AES cipher. The author of this php file tries to load a 128 bit key by XORing the bytes of key with the contents of an unknown file hugekey.bin, however (s)he only sets the first two bytes of key. Therefore we can bruteforce the cleartext by decrypting ciphertext.bin wi

```bash
python rijndael.py ciphertext.bin
the flag is <REDACTED_HASH>
```

**Expected:** reveals our flag: Looks like our flag is <REDACTED_HASH>.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `su-ctf-quals-2014/huge_key/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/huge_key/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
