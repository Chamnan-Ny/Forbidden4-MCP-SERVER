---
id: challenge-des-291ed5
name: des
description: At first, we create a text file which contains a simple word "hello".
category: pwn
triggers: [des, general, unknown]
tools: [file, openssl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-158b587d37b4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# des

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-158b587d37b4.json` (`TECH-2F923DBF75FF7982`)
**Source validation:** `imported`

## When to use

- des
- general
- Unknown

## Steps

### 1. 1. Prepare Plain Text File

At first, we create a text file which contains a simple word "hello".

```bash
echo hello > hello.txt
```

### 2. 2. Encrypt the Plain Text File

Using openssl, we can encrypt the file using DES algorithm. We're asked the password so enter the new one. After encryption, we can send the encrypted file to someone else. And someone can decrypt it with the DES algorithm.

```bash
openssl des -e -in hello.txt -out encrypted.enc
```

### 3. 3. Decrypt the Encrypted File

In the decryption process, we can also use the almost same command but specify -d (decrypt) option instead of -e (encrypt). We'll be asked the password which is set when encryption so enter the same password. After decryption, confirm that the content of the decrypted.txt is the same as that of the original plain hello.txt.

```bash
openssl des -d -in encrypted.enc -out decrypted.txt
```

### 4. 3. Decrypt the Encrypted File (command 2)

In the decryption process, we can also use the almost same command but specify -d (decrypt) option instead of -e (encrypt). We'll be asked the password which is set when encryption so enter the same password. After decryption, confirm that the content of the decrypted.txt is the same as that of the original plain hello.txt.

```bash
cat decrypted.txt
# hello
```

### 5. Triple DES

Triple DES (3DES) applies the DES cipher algorithm three times to each data block. This encryption/description process with openssl is almost the same as that of DES so I'll write it briefly here

```bash
# Encryption
openssl des -e -in hello.txt -out encrypted.enc

# Decryption
openssl des -d -in encrypted.enc -out decrypted.txt
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
