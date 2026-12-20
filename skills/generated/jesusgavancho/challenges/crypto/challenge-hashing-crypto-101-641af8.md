---
id: challenge-hashing-crypto-101-641af8
name: Hashing Crypto 101
description: Before we start, we need to get some jargon out of the way. Read these, and take in as much as you can. We'll expand on some of them later in the room. Plaintext - Data before encryption or hashing, often text but not always as it could be a photograph or other file instead. Encoding - This is NOT a form of encryption, just a form of data representation like base64 or hexadecimal. Immediately reversible. Hash - A hash is the output of a hash function. Hashing can also be used as a verb, "to hash", meaning to produce the hash value of some data. Brute force - Attacking cryptography by trying ev
category: crypto
triggers: [hashing crypto 101, hash_cracking, unknown, hashing, crypto]
tools: [file, hashcat, john]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-cc587bd782be
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Hashing Crypto 101

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-cc587bd782be.json` (`TECH-95EDFB78A8E11E09`)
**Source validation:** `imported`

## When to use

- Hashing Crypto 101
- hash_cracking
- Unknown

## Steps

### 1. Recognising password hashes

Automated hash recognition tools such as https://pypi.org/project/hashID/ exist, but they are unreliable for many formats. For hashes that have a prefix, the tools are reliable. Use a healthy combination of context and tools. If you found the hash in a web application database, it's more likely to be md5 than NTLM. Automated hash recognition tools often get these hash types mixed up, which highlights the importance of learning yourself. Unix style password hashes are very easy to recognise, as t Documented artifact: Prefix Algorithm $1$ md5crypt, used in Cisco stuff and older Linux/Unix systems $2$, $2a$, $2b$, $2x$, $2y$ Bcrypt (Popular for web applications) $6$ sha512crypt (Default for most Linux/Unix systems)

### 2. Password Cracking

We've already mentioned rainbow tables as a method to crack hashes that don't have a salt, but what if there's a salt involved? You can't "decrypt" password hashes. They're not encrypted. You have to crack the hashes by hashing a large number of different inputs (often rockyou, these are the possible passwords), potentially adding the salt if there is one and comparing it to the target hash. Once it matches, you know what the password was. Tools like Hashcat and John the Ripper are normally used

**Expected:** then ... like ... *85208520* Crack this hash: 9eb7ee7f551d2f0ac684981bd1f1e2fa4a37590199636753efe614d4db30e8e1 ... or https://hashes.com/en/decrypt/hash `9eb7ee7f551d2f0ac684981bd1f1e2fa4a37590199636753efe614d4db30e8e1:halloween:SHA256PLAIN` *halloween* ... [[Upload Vulnerabilities]]

### 3. Password Cracking (command 2)

We've already mentioned rainbow tables as a method to crack hashes that don't have a salt, but what if there's a salt involved? You can't "decrypt" password hashes. They're not encrypted. You have to crack the hashes by hashing a large number of different inputs (often rockyou, these are the possible passwords), potentially adding the salt if there is one and comparing it to the target hash. Once it matches, you know what the password was. Tools like Hashcat and John the Ripper are normally used Documented artifact: *spaceman* Bored of this yet? Crack this hash: b6b0d451bbf6fed658659a9e7e5598fe *funforyou* (crackstation) ### Hashing for integrity checking Integrity Checking Hashing can be used to check that files haven't been changed. If you put the same data in, you always get the same data out. If even a single bit changes, the hash will change a lot. This means you can use it to check that files haven't been modified or to make sure that they have downloaded correctly. You can also 

**Expected:** then ... like ... *85208520* Crack this hash: 9eb7ee7f551d2f0ac684981bd1f1e2fa4a37590199636753efe614d4db30e8e1 ... or https://hashes.com/en/decrypt/hash `9eb7ee7f551d2f0ac684981bd1f1e2fa4a37590199636753efe614d4db30e8e1:halloween:SHA256PLAIN` *halloween* ... [[Upload Vulnerabilities]]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
